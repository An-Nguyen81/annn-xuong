#!/bin/sh
set -e
LIB="/c/Users/An Nguyen/lemo-opuscar"; PY="$LIB/.venv/Scripts/python.exe"
P="/d/AI - Agent/n8n-Monica-Roadmap/ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_PHIM_NGAN/PRODUCTION/XCG-T01/hoathinh"
export PYTHONIOENCODING=utf-8 PYTHONUTF8=1
echo "== mux full (đã xong)"
echo "== edl"; "$PY" "$P/edl.py" video_v3.mp4
echo "== mux cut"; (cd "$LIB" && sh core/render/mux.sh "$P/out/video_cut.mp4" "$P/mix_cut.wav" "$P/../XOM_CANH_GIAC_T01_FINAL.mp4" 24 0)
cp "$P/subtitles_vi_cut.srt" "$P/../XOM_CANH_GIAC_T01_FINAL.srt"
echo "== trailer"; "$PY" "$P/trailer.py"
echo "ALL DONE"