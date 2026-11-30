#!/usr/bin/env python3
"""family_reel_assembler.py - salimntrip 3D Pixar-style family I2V reel assembler.

Pipeline (the I2V generation itself is done by your existing I2V backend; this script
prints the per-cut prompts with `--prompts` and assembles the finished clips):

  specs/<name>.family.json  ->  cut01..cut06.mp4 (I2V clips, 2.5~3.5 s each)
                            +   info card (last cut, 2.5~3 s, drawn here)
                            +   short bold hook/caption line (y=62%, Instagram-UI safe)
                            +   Korean TTS (mom tone) + BGM -19 dB, -14 LUFS
                            ->  <name>.mp4 + 업로드정보.txt

Rules enforced: 15~25 s total, 6~7 cuts (incl. the card), 2.5~3.5 s per I2V cut, card 2.5~3 s.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import travel_reel_renderer as tr

W, H, FPS = tr.W, tr.H, tr.FPS
EMOJI_FONTS = [r"C:\Windows\Fonts\seguiemj.ttf", "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"]


def validate(spec: dict):
    cuts = spec["cuts"]
    total = sum(c["dur"] for c in cuts)
    assert 6 <= len(cuts) <= 7, f"컷 수 {len(cuts)}: 6~7개여야 함"
    assert 15 <= total <= 25, f"총 길이 {total}s: 15~25s 여야 함"
    for c in cuts[:-1]:
        assert 2.5 <= c["dur"] <= 3.5, f"I2V 컷 {c['dur']}s: 2.5~3.5s 여야 함"
    assert "card" in cuts[-1] and 2.5 <= cuts[-1]["dur"] <= 3.0, "마지막 컷은 2.5~3.0s 정보 카드"
    return total


def caption_png(text: str, font_path: str, out: Path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    tr.draw_centered(d, text, H * tr.Y_CAPTION, font_path, 80, (255, 255, 255), 8)
    im.save(out)


def _emoji(draw, xy, ch, size=64):
    for p in EMOJI_FONTS:
        if os.path.exists(p):
            try:
                f = ImageFont.truetype(p, 109 if "Noto" in p else size)
                if "Noto" in p:  # bitmap font: render at 109 then shrink
                    tmp = Image.new("RGBA", (136, 128), (0, 0, 0, 0))
                    ImageDraw.Draw(tmp).text((0, 0), ch, font=f, embedded_color=True)
                    tmp = tmp.resize((size + 8, size), Image.LANCZOS)
                    draw._image.alpha_composite(tmp, (int(xy[0]), int(xy[1])))
                else:
                    draw.text(xy, ch, font=f, embedded_color=True)
                return
            except Exception:
                pass
    draw.ellipse((xy[0] + 8, xy[1] + 8, xy[0] + size - 8, xy[1] + size - 8), fill=tr.YELLOW)  # fallback dot


def card_png(card: dict, font_path: str, out: Path):
    im = Image.new("RGBA", (W, H), (255, 247, 232, 255))
    d = ImageDraw.Draw(im)
    for y in range(H):  # soft warm gradient
        t = y / H
        d.line((0, y, W, y), fill=(255, int(244 - 18 * t), int(226 - 40 * t), 255))
    tr.draw_centered(d, card["title"], 250, font_path, 76, (60, 40, 30), 0, max_w=W - 100)
    rows = card["rows"]  # [{"icon": "📅", "label": "기간", "text": "..."}]
    y0, gap = 430, 230
    for i, r in enumerate(rows):
        y = y0 + i * gap
        d.rounded_rectangle((60, y, W - 60, y + 200), radius=36, fill=(255, 255, 255, 255), outline=(240, 214, 170), width=4)
        _emoji(d, (96, y + 62), r["icon"])
        lf = ImageFont.truetype(font_path, 40)
        d.text((190, y + 22), r["label"], font=lf, fill=(200, 110, 40))
        body = r["text"].split("\n")
        for j, line in enumerate(body[:2]):
            f = tr._fit_font(d, line, font_path, 44, W - 280, 0)
            d.text((190, y + 78 + j * 52), line, font=f, fill=(40, 30, 25))
    tr.draw_centered(d, card["footer"], H - 190, font_path, 58, (200, 90, 40), 0, max_w=W - 100)
    im.save(out)


def segment(src: Path | None, still: Path | None, overlay: Path | None, dur: float, out: Path):
    vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1"
    if src is not None:
        inp = ["-stream_loop", "-1", "-i", str(src)]
    else:
        inp = ["-loop", "1", "-framerate", str(FPS), "-i", str(still)]
    args = [*inp]
    if overlay:
        args += ["-i", str(overlay)]
        fc = f"[0:v]{vf}[b];[b][1:v]overlay=0:0,format=yuv420p[v]"
    else:
        fc = f"[0:v]{vf},format=yuv420p[v]"
    tr.ffmpeg(*args, "-filter_complex", fc, "-map", "[v]", "-t", f"{dur}", "-an", "-r", str(FPS),
              "-c:v", "libx264", "-crf", "18", "-preset", "medium", str(out))


def assemble(spec: dict, clips_dir: Path, out_dir: Path, a):
    total = validate(spec)
    font = tr.find_font(a.font)
    out_dir.mkdir(parents=True, exist_ok=True)
    final = out_dir / f"{spec['name']}.mp4"
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        segs, t, cuts_t = [], 0.0, []
        for i, c in enumerate(spec["cuts"]):
            seg = tmp / f"seg{i:02d}.mp4"
            if "card" in c:
                png = tmp / "card.png"
                card_png(c["card"], font, png)
                segment(None, png, None, c["dur"], seg)
            else:
                clip = clips_dir / c["clip"]
                if not clip.exists():
                    raise SystemExit(f"I2V 클립 없음: {clip}  (--prompts 로 컷별 프롬프트 확인)")
                ov = None
                if c.get("caption"):
                    ov = tmp / f"cap{i:02d}.png"
                    caption_png(c["caption"], font, ov)
                segment(clip, None, ov, c["dur"], seg)
            segs.append(seg)
            cuts_t.append(t)
            t += c["dur"]
        lst = tmp / "list.txt"
        lst.write_text("".join(f"file '{s.as_posix()}'\n" for s in segs), encoding="utf-8")
        video = tmp / "video.mp4"
        tr.ffmpeg("-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(video))
        audio = tr.build_audio(spec, cuts_t, total, tmp, a)
        if audio:
            tr.ffmpeg("-i", str(video), "-i", str(audio), "-c:v", "copy", "-c:a", "copy", "-shortest", str(final))
        else:
            print("[warn] TTS/BGM 없이 무음 출력", file=sys.stderr)
            shutil.copy(video, final)
    u = spec["upload"]
    (out_dir / "업로드정보.txt").write_text(
        "[캡션]\n" + u["caption"].strip() + "\n\n[첫 댓글]\n" + u.get("first_comment", "").strip() + "\n", encoding="utf-8")
    print(f"[ok] {final} ({total:.1f}s, {len(spec['cuts'])} cuts)")


def print_prompts(spec: dict):
    ref = spec["refs"]
    print("공통 스타일:", spec["style"])
    for i, c in enumerate(spec["cuts"], 1):
        if "i2v" in c:
            print(f"\n[cut{i:02d}] ref={ref[c['i2v']['ref']]}  dur={c['dur']}s -> {c['clip']}\n  {c['i2v']['prompt']}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", required=True)
    ap.add_argument("--clips", help="dir with the finished I2V clips")
    ap.add_argument("--out")
    ap.add_argument("--prompts", action="store_true", help="print per-cut I2V prompts and exit")
    ap.add_argument("--bgm", default=os.environ.get("AIVIDEO_BGM"))
    ap.add_argument("--tts", default="edge")
    ap.add_argument("--voice", default="ko-KR-SunHiNeural")
    ap.add_argument("--font")
    a = ap.parse_args()
    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    validate(spec)
    if a.prompts:
        return print_prompts(spec)
    assemble(spec, Path(a.clips), Path(a.out), a)


if __name__ == "__main__":
    main()
