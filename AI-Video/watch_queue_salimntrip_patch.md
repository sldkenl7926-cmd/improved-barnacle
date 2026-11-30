# watch_queue.py 연결 (salimntrip → 실사진 빠른컷)

`C:\AI-Video\watch_queue.py` 원본은 이 세션에서 접근할 수 없어 패치를 직접 적용하지 못했습니다.
아래 블록을 큐 파일 분기 지점(채널 판별 직후, 기존 T2V 호출보다 **앞**)에 넣으세요.

```python
import travel_reel_renderer as tr

# --- 기존: if "salimntrip" in name: ...T2V 생성... (삭제/중단) ---
if tr.is_salimntrip_job(name):                 # 20261130_salimntrip_*.txt
    photos_dir = download_queue_folder(drive, queue_folder_id, f"salimntrip_photos_{slug}")  # 기존 드라이브 다운로드 함수 사용
    mp4 = tr.run_queue_job(local_txt_path, photos_dir, out_dir)   # out_dir/<stem>.mp4 + 업로드정보.txt
    upload_to_drive(out_dir, "AI-Video-Output/살림앤트립")           # mp4 + 업로드정보.txt
    continue                                   # T2V 분기로 내려가지 않음
```

- `slug` 는 큐 파일명 `20261130_salimntrip_<slug>.txt` 에서 추출 (`magok_winter` → 폴더 `salimntrip_photos_magok`; 큐 txt의 `사진폴더:` 줄을 파싱하는 편이 정확).
- 스펙(컷/자막/내레이션)은 `specs/<큐파일 stem>.json`. 새 큐는 같은 형식의 JSON 을 추가하면 됨.
- BGM: 환경변수 `AIVIDEO_BGM`(기존 BGM 파일 경로), TTS: 기본 edge-tts(`ko-KR-SunHiNeural`); 기존 TTS 를 쓰려면 `args.tts = 'python my_tts.py {text_file} {out}'`.
