#!/bin/sh
# XÓM CẢNH GIÁC – Tập 1 "Chú là bạn của mẹ" — dựng lại toàn bộ phim bằng một lệnh: sh build.sh
# Cần: thư viện Lemo-Opuscar (LIB), Node, ffmpeg 7+, Python venv của thư viện (numpy, scipy, soundfile, soxr, edge-tts, faster-whisper).
set -e
LIB="/c/Users/An Nguyen/lemo-opuscar"
PY="$LIB/.venv/Scripts/python.exe"; [ -x "$PY" ] || PY="$LIB/.venv/bin/python"
P="$(cd "$(dirname "$0")" && pwd)"
export LIB PYTHONIOENCODING=utf-8 PYTHONUTF8=1

# 1. Giọng → voice/; kiểm tra bằng faster-whisper
#    TTS_ENGINE=vieneu: VieNeu-TTS v3 (KENH_PHIM_NGAN/_tools/tts_vieneu.py); lỗi thì tự quay về edge-tts.
#    Mặc định (không đặt biến): edge-tts tiếng Việt (HoaiMy / NamMinh, rate/pitch theo nhân vật) như cũ.
TOOLS="$P/../../../_tools"
if [ "${TTS_ENGINE:-edge}" = "vieneu" ] && "$PY" "$TOOLS/tts_vieneu.py" "$P/lines_vi.json" "$P/voice" --cast "$P/cast_vieneu.json"; then
  echo "Giọng: VieNeu-TTS"
else
  [ "${TTS_ENGINE:-edge}" = "vieneu" ] && echo "VieNeu lỗi → dùng edge-tts"
  "$PY" "$LIB/core/tts/tts_zh.py" "$P/lines_vi.json" "$P/voice"
fi
"$PY" "$P/tools/vi_check.py" "$P/lines_vi.json" "$P/voice" --model small || echo "vi_check: có câu cần nghe lại (xem voice/asr_report.txt)"
# 2. Xử lý giọng theo nhân vật + dữ liệu nhép miệng
"$PY" "$P/voice.py"
# 3. Nhạc gốc (tổng hợp)
"$PY" "$P/music/score.py"
# 4. Sự kiện âm thanh từ timeline phim → mix
(cd "$LIB" && node core/render/events.mjs "$P")
"$PY" "$P/mix.py"
# 5. Hình: 1920x1080, 24 fps (timeline gốc 371 s)
(cd "$LIB" && node core/render/video.mjs "$P" --fps 24 --workers 5 --out "$P/out/video_v3.mp4")
# 6. Bản đầy đủ 6:11 (nguồn cho trailer): ghép + chuẩn hoá −14 LUFS (grain 0: phong cách vector)
(cd "$LIB" && sh core/render/mux.sh "$P/out/video_v3.mp4" "$P/mix.wav" "$P/XOM_CANH_GIAC_T01_HOATHINH.mp4" 24 0)
# 6b. BẢN ĐĂNG (giữ chân): hook gay cấn mở đầu + rút các đoạn chậm → ../XOM_CANH_GIAC_T01_FINAL.mp4 + ../XOM_CANH_GIAC_T01_FINAL.srt
"$PY" "$P/edl.py" video_v3.mp4
(cd "$LIB" && sh core/render/mux.sh "$P/out/video_cut.mp4" "$P/mix_cut.wav" "$P/../XOM_CANH_GIAC_T01_FINAL.mp4" 24 0)
cp "$P/subtitles_vi_cut.srt" "$P/../XOM_CANH_GIAC_T01_FINAL.srt"
# 7. Trailer dọc ~56 s (1080x1920), mở bằng cảnh gay cấn
"$PY" "$P/trailer.py"
# 8. Gói phát hành: bản dọc 9:16 đủ thời lượng + thumbnail 16:9 + bìa 9:16 (cấu hình phat_hanh.json)
[ -f "$P/phat_hanh.json" ] && "$PY" "$TOOLS/phat_hanh.py" "$P"
echo "Xong: $P/../XOM_CANH_GIAC_T01_FINAL.mp4"