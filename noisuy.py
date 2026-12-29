"""Nội suy từng cảnh lên 48 hình/giây (bỏ khung lặp trước), 4 việc song song; chạy lại thì bỏ qua cảnh đã xong. python -X utf8 noisuy.py"""
import subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from canh import DOAN, FPS, G, K
def lam(d):
    ra = G / f"tam/{d['i']:02d}_{d['f']}_{d['n1'] - d['n0']}.mp4"; n = d["n1"] - d["n0"]
    if ra.exists(): return
    t = time.time(); nhap = ra.with_suffix(".dang.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-threads", "2", "-ss", str(d["tu"]), "-i", str(K / f"{d['f']}.mp4"), "-vf", f"mpdecimate=hi=200:lo=100:frac=0.1:max=2,setpts=(PTS-STARTPTS)/{d['v']:.5f},minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:me=epzs:vsbmc=1:scd=none,tpad=stop_mode=clone:stop_duration=1", "-frames:v", str(n), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv420p", str(nhap)], check=True)
    nhap.replace(ra); print(ra.name, round(time.time() - t), "s", flush=True)
with ThreadPoolExecutor(4) as e: list(e.map(lam, DOAN[int(sys.argv[1])::int(sys.argv[2])]))
print("XONG HET", flush=True)
