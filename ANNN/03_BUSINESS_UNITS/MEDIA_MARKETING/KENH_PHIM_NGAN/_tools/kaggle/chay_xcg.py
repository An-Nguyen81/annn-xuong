# Xom Canh Giac – dung 1 tap tren Kaggle CPU (mien phi, KHONG dung GPU cua GaNuNa).
# Workflow kaggle-xcg.yml thay __TAP__ bang thu muc tap, vd ANNN/.../PRODUCTION/XCG-T02/hoathinh
import os, subprocess, shutil, glob, sys
TAP = "__TAP__"
OUT = "/kaggle/working/out"; os.makedirs(OUT, exist_ok=True)
def sh(c, ok_fail=False):
    print("$", c, flush=True)
    r = subprocess.run(c, shell=True, executable="/bin/bash")
    if r.returncode and not ok_fail: sys.exit(f"LOI: {c} (rc={r.returncode})")
    return r.returncode
# 1. Cong cu he thong: ffmpeg, espeak-ng, font, node 22
sh("apt-get update -qq && apt-get install -y -qq ffmpeg espeak-ng fonts-noto-core fonts-noto-color-emoji >/dev/null", ok_fail=True)
if not shutil.which("ffmpeg"):
    sh("cd /tmp && curl -sSL -o ff.tar.xz https://johnvansickle.com/ffmpeg/releases/ffmpeg-release-amd64-static.tar.xz && tar -xf ff.tar.xz && cp ffmpeg-*-static/ffmpeg ffmpeg-*-static/ffprobe /usr/local/bin/")
sh("cd /tmp && curl -sSL https://nodejs.org/dist/v22.12.0/node-v22.12.0-linux-x64.tar.xz | tar -xJ && cp -r node-v22.12.0-linux-x64/{bin,lib,include,share} /usr/local/")
sh("ffmpeg -version | head -1; node -v")
# 2. Ma phim (repo cong khai) + thu vien Lemo
sh("git clone -q --depth 1 https://github.com/An-Nguyen81/annn-xuong /tmp/x")
LIB = "/tmp/lemo"
sh(f"git clone -q --depth 1 https://github.com/lemomo-ai/lemo-opuscar {LIB}")
sh(f"cd {LIB} && sh plugin/skills/lemo-opuscar/scripts/setup.sh deps voice music")
sh(f"{LIB}/.venv/bin/pip install -q vieneu numpy soundfile soxr", ok_fail=True)
# Chromium cua Playwright can thu vien he thong (17/12: lan dau Kaggle loi exitCode=127 khi mo trinh duyet)
sh(f"cd {LIB} && npx -y playwright install --with-deps chromium", ok_fail=True)
sh("apt-get install -y -qq libnss3 libatk1.0-0 libatk-bridge2.0-0 libcups2 libdrm2 libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libasound2 libpango-1.0-0 libcairo2 >/dev/null", ok_fail=True)
# 3. Dung
d = f"/tmp/x/{TAP}"; p = os.path.dirname(d)
env = f'export PATH="{LIB}/.venv/bin:/usr/local/bin:$PATH" LEMO_OPUSCAR_HOME={LIB} TTS_ENGINE=vieneu PYTHONUTF8=1'
sh(f"cd {d} && sed -i 's|^LIB=.*|LIB=\"{LIB}\"|' build.sh && sed -i 's|--workers [0-9]*|--workers 4|' build.sh")
rc = sh(f"cd {d} && {env} && set -o pipefail && sh build.sh 2>&1 | tee {OUT}/build.log", ok_fail=True)
# 4. Gom ket qua (chi giu file can – khong luu rac)
for pat in ("*.mp4", "*.srt", "*_THUMB_16x9.jpg", "*_COVER_9x16.jpg"):
    for f in glob.glob(f"{p}/{pat}"): shutil.copy(f, OUT)
for f in glob.glob(f"{d}/**/*railer*.mp4", recursive=True): shutil.copy(f, OUT)
fin = [f for f in glob.glob(f"{OUT}/*FINAL*.mp4") if "railer" not in f.lower() and os.path.getsize(f) > 1_000_000]
print("KET QUA:", os.listdir(OUT), flush=True)
if rc or not fin: sys.exit("LOI: khong co phim FINAL that")
print("XONG", fin[0])
