#!/bin/sh
# XÓM CẢNH GIÁC – Tập 1 "Chú là bạn của mẹ" — dựng lại toàn bộ phim bằng một lệnh: sh build.sh
# Cần: thư viện Lemo-Opuscar (LIB), Node, ffmpeg 7+, Python venv của thư viện (numpy, scipy, soundfile, soxr, edge-tts, faster-whisper).
set -e
LIB="/c/Users/An Nguyen/lemo-opuscar"
PY="$LIB/.venv/Scripts/python.exe"; [ -x "$PY" ] || PY="$LIB/.venv/bin/python"
P="$(cd "$(dirname "$0")" && pwd)"
export LIB PYTHONIOENCODING=utf-8 PYTHONUTF8=1

# 1. Giọng: edge-tts tiếng Việt (HoaiMy / NamMinh, rate/pitch theo nhân vật) → voice/; kiểm tra bằng faster-whisper
"$PY" "$LIB/core/tts/tts_zh.py" "$P/lines_vi.json" "$P/voice"
"$PY" "$P/tools/vi_check.py" "$P/lines_vi.json" "$P/voice" --model small || echo "vi_check: có câu cần nghe lại (xem voice/asr_report.txt)"
# 2. Xử lý giọng theo nhân vật + dữ liệu nhép miệng
"$PY" "$P/voice.py"
# 3. Nhạc gốc (tổng hợp)
"$PY" "$P/music/score.py"
# 4. Sự kiện âm thanh từ timeline phim → mix
(cd "$LIB" && node core/render/events.mjs "$P")
"$PY" "$P/mix.py"
# 5. Hình: 1920x1080, 24 fps
(cd "$LIB" && node core/render/video.mjs "$P" --fps 24 --workers 5 --out "$P/out/video.mp4")
# 6. Ghép + chuẩn hoá −14 LUFS (grain 0: phong cách vector)
(cd "$LIB" && sh core/render/mux.sh "$P/out/video.mp4" "$P/mix.wav" "$P/XOM_CANH_GIAC_T01_HOATHINH.mp4" 24 0)
cp "$P/XOM_CANH_GIAC_T01_HOATHINH.mp4" "$P/../XOM_CANH_GIAC_T01_HOATHINH.mp4"
# 7. Trailer dọc 60 s (1080x1920)
"$PY" "$P/trailer.py"
echo "Xong: $P/XOM_CANH_GIAC_T01_HOATHINH.mp4"
