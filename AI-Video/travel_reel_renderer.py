#!/usr/bin/env python3
"""travel_reel_renderer.py - salimntrip(살림앤트립) real-photo fast-cut reel renderer.

Replaces the old T2V (fake AI video) branch. Output: 1080x1920 / 30fps MP4.

Look
  * 1.5~2.0 s per cut, Ken Burns zoom/pan (1.0 -> 1.1), 5-frame crossfade
  * landscape photo -> blurred background (66% brightness) + centre band (52% of height)
  * on-screen text = exactly 3 elements + 1 caption (bold gothic)
        (1) fixed yellow title   y=15%  (#FFE44D, black stroke)
        (2) place name / number  y=30%
        (3) key number/condition y=40%  (single pill chip)
        caption (1-2 short lines) y=62%  (clear of the Instagram bottom UI)
  * parking / stroller / hours / links / photo credit are NEVER drawn;
    they go to 업로드정보.txt (caption + first comment) only.
  * Korean TTS per cut + BGM at -19 dB, final loudness -14 LUFS.

Usage
  python travel_reel_renderer.py --spec specs/20261130_salimntrip_magok_winter.json \
        --photos <dir with 01..06 jpgs> --out <out dir> [--bgm bgm.mp3] [--tts edge|none|<cmd>]
"""
from __future__ import annotations

import argparse
import asyncio
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FPS = 1080, 1920, 30
XFADE = 5                      # crossfade frames
BG_BRIGHTNESS = 0.66
BAND_H = round(H * 0.52)       # 998 px centre band
BAND_Y = (H - BAND_H) // 2
Y_TITLE, Y_PLACE, Y_CHIP, Y_CAPTION = 0.15, 0.30, 0.40, 0.62
YELLOW = (255, 228, 77)
ZOOM_END = 1.10
LUFS = -14
BGM_DB = -19

FONT_CANDIDATES = [  # bold gothic, Windows first (the production box), then Linux fallbacks
    r"C:\Windows\Fonts\malgunbd.ttf",
    r"C:\Windows\Fonts\NanumGothicExtraBold.ttf",
    r"C:\Windows\Fonts\NanumGothicBold.ttf",
    "/usr/share/fonts/truetype/nanum/NanumGothicExtraBold.ttf",
    "/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
]


def find_font(override: str | None = None) -> str:
    for p in ([override] if override else []) + FONT_CANDIDATES:
        if p and os.path.exists(p):
            return p
    raise SystemExit("한글 굵은 고딕 폰트를 찾지 못했습니다. --font 로 지정하세요.")


# ----------------------------------------------------------------------------- text
def _fit_font(draw, text, path, size, max_w, stroke):
    while size > 24:
        f = ImageFont.truetype(path, size)
        if draw.textlength(text, font=f) + 2 * stroke <= max_w:
            return f
        size -= 2
    return ImageFont.truetype(path, size)


def draw_centered(draw, text, cy, font_path, size, fill, stroke, max_w=W - 120, stroke_fill=(0, 0, 0)):
    f = _fit_font(draw, text, font_path, size, max_w, stroke)
    draw.text((W / 2, cy), text, font=f, fill=fill, anchor="mm", stroke_width=stroke, stroke_fill=stroke_fill)
    return f


def draw_chip(draw, text, cy, font_path):
    f = _fit_font(draw, text, font_path, 60, W - 200, 0)
    tw = draw.textlength(text, font=f)
    pad_x, h = 46, 104
    x0, x1 = (W - tw) / 2 - pad_x, (W + tw) / 2 + pad_x
    draw.rounded_rectangle((x0 - 4, cy - h / 2 - 4, x1 + 4, cy + h / 2 + 4), radius=h / 2 + 4, fill=(0, 0, 0))
    draw.rounded_rectangle((x0, cy - h / 2, x1, cy + h / 2), radius=h / 2, fill=(255, 255, 255))
    draw.text((W / 2, cy), text, font=f, fill=(20, 20, 20), anchor="mm")


def build_overlay(title, cut, font_path) -> Image.Image:
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    draw_centered(d, title, H * Y_TITLE, font_path, 84, YELLOW, 8)                      # (1) fixed title
    if cut.get("place"):
        draw_centered(d, cut["place"], H * Y_PLACE, font_path, 76, (255, 255, 255), 7)  # (2) place / number
    if cut.get("chip"):
        draw_chip(d, cut["chip"], H * Y_CHIP, font_path)                                # (3) one pill chip
    lines = [l for l in cut.get("caption", "").split("\n") if l.strip()][:2]            # caption, 1-2 lines
    for i, line in enumerate(lines):
        y = H * Y_CAPTION + (i - (len(lines) - 1) / 2) * 84
        draw_centered(d, line, y, font_path, 64, (255, 255, 255), 6)
    return ov


# ----------------------------------------------------------------------------- image
def cover(img: Image.Image, w: int, h: int) -> Image.Image:
    s = max(w / img.width, h / img.height)
    im = img.resize((max(w, round(img.width * s)), max(h, round(img.height * s))), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((l, t, l + w, t + h))


def make_background(img: Image.Image) -> Image.Image:
    bg = cover(img, W, H).filter(ImageFilter.GaussianBlur(38))
    return Image.eval(bg, lambda v: int(v * BG_BRIGHTNESS))


class Slide:
    """One photo with its own Ken Burns motion and text overlay."""

    def __init__(self, photo: Path, cut: dict, title: str, font_path: str, idx: int):
        img = Image.open(photo).convert("RGB")
        self.bg = make_background(img)
        # source for the band: scaled so it covers the band with headroom for the 1.1x zoom + pan
        self.src = img
        self.band_ar = W / BAND_H
        self.overlay = build_overlay(title, cut, font_path)
        self.direction = idx % 4          # 0 zoom-in/pan right, 1 pan left, 2 pan up-ish, 3 pan down-ish
        self.zoom_in = (idx % 2 == 0)

    def frame(self, p: float) -> Image.Image:
        """p in [0, 1+] progress through the cut."""
        p = min(max(p, 0.0), 1.0)   # hold the last pose while the next cut crossfades in
        z = 1.0 + (ZOOM_END - 1.0) * (p if self.zoom_in else (1.0 - p))
        iw, ih = self.src.size
        # window with band aspect ratio, largest that fits the source, divided by zoom
        base_w = min(iw, ih * self.band_ar)
        base_h = base_w / self.band_ar
        cw, ch = base_w / z, base_h / z
        slack_x, slack_y = iw - cw, ih - ch
        # pan start -> end as fractions of the available slack (x, y)
        (x0, y0), (x1, y1) = {0: ((0.30, 0.5), (0.70, 0.5)), 1: ((0.70, 0.5), (0.30, 0.5)),
                              2: ((0.5, 0.65), (0.5, 0.35)), 3: ((0.5, 0.35), (0.5, 0.65))}[self.direction]
        l, t = slack_x * (x0 + (x1 - x0) * p), slack_y * (y0 + (y1 - y0) * p)
        band = self.src.resize((W, BAND_H), Image.BILINEAR, box=(l, t, l + cw, t + ch))
        fr = self.bg.copy()
        fr.paste(band, (0, BAND_Y))
        return fr

    def with_text(self, fr: Image.Image) -> Image.Image:
        fr = fr.convert("RGBA")
        fr.alpha_composite(self.overlay)
        return fr.convert("RGB")


# ----------------------------------------------------------------------------- audio
def ffmpeg(*args, quiet=True):
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error" if quiet else "info", *args]
    subprocess.run(cmd, check=True)


def audio_duration(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout.strip()
    return float(out)


def tts_clip(text: str, out: Path, engine: str, voice: str) -> bool:
    """Synthesize one Korean narration clip. Returns False if no TTS is available."""
    if engine == "none" or not text.strip():
        return False
    if engine == "edge":
        try:
            import edge_tts  # pip install edge-tts
        except ImportError:
            print("[tts] edge-tts 미설치 - 내레이션 생략", file=sys.stderr)
            return False
        asyncio.run(edge_tts.Communicate(text, voice).save(str(out)))
        return True
    # custom command, e.g.  --tts "python my_tts.py {text_file} {out}"
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as tf:
        tf.write(text)
    try:
        subprocess.run(engine.format(text_file=tf.name, out=str(out)), shell=True, check=True)
    finally:
        os.unlink(tf.name)
    return out.exists()


def build_audio(spec, cuts_t, total, tmp: Path, a) -> Path | None:
    """Voice (per-cut clips placed at each cut start) + BGM(-19 dB) -> loudnorm -14 LUFS."""
    clips = []
    for i, cut in enumerate(spec["cuts"]):
        text = cut.get("narration", "")
        clip = tmp / f"tts_{i:02d}.mp3"
        if tts_clip(text, clip, a.tts, a.voice):
            nxt = cuts_t[i + 1] if i + 1 < len(cuts_t) else total
            room = nxt - cuts_t[i]
            d = audio_duration(clip)
            if d > room + 0.6:
                print(f"[warn] cut {i+1} 내레이션 {d:.1f}s > 구간 {room:.1f}s - 문장을 줄이세요", file=sys.stderr)
            clips.append((clip, cuts_t[i]))
    bgm = a.bgm if a.bgm and os.path.exists(a.bgm) else None
    if not clips and not bgm:
        return None
    inputs, filt, mix = [], [], []
    n = 0
    for clip, t in clips:
        inputs += ["-i", str(clip)]
        filt.append(f"[{n}:a]aresample=44100,adelay={int(t*1000)}|{int(t*1000)}[v{n}]")
        mix.append(f"[v{n}]")
        n += 1
    if clips:
        filt.append("".join(mix) + f"amix=inputs={len(clips)}:normalize=0:dropout_transition=0[voice]")
    if bgm:
        inputs += ["-stream_loop", "-1", "-i", bgm]
        filt.append(f"[{n}:a]aresample=44100,atrim=0:{total},volume={BGM_DB}dB[bgm]")
    if clips and bgm:
        filt.append("[voice][bgm]amix=inputs=2:normalize=0:duration=longest[m]")
        last = "m"
    else:
        last = "voice" if clips else "bgm"
    filt.append(f"[{last}]atrim=0:{total},afade=t=out:st={total-0.8}:d=0.8,"
                f"loudnorm=I={LUFS}:TP=-1.5:LRA=11[out]")
    out = tmp / "audio.m4a"
    ffmpeg(*inputs, "-filter_complex", ";".join(filt), "-map", "[out]", "-c:a", "aac", "-b:a", "192k", str(out))
    return out


# ----------------------------------------------------------------------------- render
def render(spec: dict, photos_dir: Path, out_dir: Path, a) -> Path:
    font_path = find_font(a.font)
    total = float(spec.get("duration", 18))
    cuts = spec["cuts"]
    n = len(cuts)
    cut_f = round(total * FPS / n)
    assert 1.5 <= cut_f / FPS <= 2.0, f"컷 길이 {cut_f/FPS:.2f}s: 1.5~2.0s 규격 밖 (컷 수 {n}, 총 {total}s)"
    total_f = cut_f * n
    cuts_t = [i * cut_f / FPS for i in range(n)]

    slides = []
    for i, cut in enumerate(cuts):
        p = photos_dir / cut["photo"]
        if not p.exists():
            raise SystemExit(f"사진 없음: {p}")
        slides.append(Slide(p, cut, spec["title"], font_path, i))

    out_dir.mkdir(parents=True, exist_ok=True)
    stem = spec.get("name", "salimntrip_reel")
    final = out_dir / f"{stem}.mp4"
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        silent = tmp / "video.mp4"
        enc = subprocess.Popen(
            ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
             "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(silent)], stdin=subprocess.PIPE)
        for f in range(total_f):
            i, k = divmod(f, cut_f)
            fr = slides[i].frame(k / cut_f)
            txt = slides[i]
            # crossfade photos over the first XFADE frames; text swaps cleanly at the midpoint (no ghosting)
            if i > 0 and k < XFADE:
                prev = slides[i - 1].frame(1.0)
                fr = Image.blend(prev, fr, (k + 1) / (XFADE + 1))
                if k < XFADE // 2:
                    txt = slides[i - 1]
            fr = txt.with_text(fr)
            enc.stdin.write(np.asarray(fr).tobytes())
        enc.stdin.close()
        if enc.wait():
            raise SystemExit("ffmpeg 인코딩 실패")

        audio = build_audio(spec, cuts_t, total_f / FPS, tmp, a)
        if audio:
            ffmpeg("-i", str(silent), "-i", str(audio), "-c:v", "copy", "-c:a", "copy", "-shortest", str(final))
        else:
            print("[warn] 오디오(TTS/BGM) 없이 무음 영상으로 출력", file=sys.stderr)
            shutil.copy(silent, final)

    write_upload_info(spec, out_dir)
    print(f"[ok] {final}  ({total_f/FPS:.1f}s, {n} cuts x {cut_f/FPS:.2f}s)")
    return final


def write_upload_info(spec: dict, out_dir: Path):
    """Everything that must NOT be on screen: caption + first comment."""
    u = spec.get("upload", {})
    lines = ["[캡션]", u.get("caption", "").strip(), "", "[첫 댓글]", u.get("first_comment", "").strip(), "",
             "[사진 출처]", u.get("credit", "").strip(), ""]
    (out_dir / "업로드정보.txt").write_text("\n".join(lines), encoding="utf-8")


# ----------------------------------------------------------------------------- queue hook
def is_salimntrip_job(queue_filename: str) -> bool:
    """True for e.g. 20261130_salimntrip_magok_winter.txt (watch_queue.py calls this)."""
    return re.match(r"^\d{8}_salimntrip_.+\.txt$", Path(queue_filename).name, re.I) is not None


def run_queue_job(queue_txt: Path, photos_dir: Path, out_dir: Path, specs_dir: Path | None = None, args=None):
    """Entry point for watch_queue.py: spec = specs/<queue stem>.json next to this file."""
    specs_dir = specs_dir or Path(__file__).parent / "specs"
    spec_path = specs_dir / (Path(queue_txt).stem + ".json")
    if not spec_path.exists():
        raise SystemExit(f"스펙 JSON 없음: {spec_path} (큐 txt만으로는 컷/자막을 만들지 않습니다)")
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    a = args or argparse.Namespace(font=None, bgm=os.environ.get("AIVIDEO_BGM"), tts="edge", voice="ko-KR-SunHiNeural")
    return render(spec, Path(photos_dir), Path(out_dir), a)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--photos", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--bgm", default=os.environ.get("AIVIDEO_BGM"))
    ap.add_argument("--tts", default="edge", help="edge | none | custom cmd with {text_file} {out}")
    ap.add_argument("--voice", default="ko-KR-SunHiNeural")
    ap.add_argument("--font")
    a = ap.parse_args()
    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    render(spec, Path(a.photos), Path(a.out), a)


if __name__ == "__main__":
    main()
