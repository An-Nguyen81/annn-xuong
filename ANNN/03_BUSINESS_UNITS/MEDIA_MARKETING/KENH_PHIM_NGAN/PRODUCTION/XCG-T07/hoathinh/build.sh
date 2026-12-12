#!/bin/bash
set -e
echo "=== Building XCG-T07: Bạn mới trong game ==="
python voice.py
python mix.py
python edl.py
python trailer.py
ffmpeg -y -i out/master.mp4 -i out/master.srt -c:v copy -c:a copy XOM_CANH_GIAC_T07_FINAL.mp4
echo "=== XCG-T07 Build Complete ==="
