"""Máy nghe lại bản phối, in lời nghe được theo giây."""
import subprocess, sys, numpy as np
from faster_whisper import WhisperModel
x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
for s in WhisperModel("medium", device="cpu", compute_type="int8").transcribe(x, language="vi", condition_on_previous_text=False, word_timestamps=True)[0]: print("NGHE", round(s.start, 1), round(s.end, 1), s.text.strip())
