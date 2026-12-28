"""ACE-Music V1 Flash tren Kaggle T4: tao 1 bai, seed 103. Ket qua + log o /kaggle/working."""
import json, os, subprocess, time
BAI = None
W = "/kaggle/working"; A = "/root/.local/bin/acemusic"; T0 = time.time()
os.environ.update(HF_HUB_DISABLE_TELEMETRY="1", PYTHONUNBUFFERED="1")


def sh(c, cho):
    print(f"\n[{time.time()-T0:.0f}s] $ {c}", flush=True)
    try:
        r = subprocess.run(c, shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace", timeout=cho)
        print(r.stdout[-3500:], flush=True)
        return r.returncode
    except subprocess.TimeoutExpired as e:
        print("QUA GIO", str(e.stdout or "")[-2000:], flush=True)
        return 124


sh("nvidia-smi -L; df -h / /kaggle/working; free -g | head -2; python3 -V", 60)
os.makedirs("/root/m", exist_ok=True)
open("/root/m/loi.txt", "w", encoding="utf-8").write(BAI["lyrics"])
open("/root/m/ta.txt", "w", encoding="utf-8").write(BAI["style"])
B = "https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/latest/download/install.sh"
if sh(f"curl -fsSL {B} -o /root/m/i.sh && sh /root/m/i.sh", 1500):
    sh(f"{A} download", 900)
sh(f"{A} hardware", 60)
RUN = f'{A} run "$(cat /root/m/ta.txt)" --lyrics-file /root/m/loi.txt --duration {BAI["duration"]} --seed 103 -o {W}/ACE-Music_3.flac --json'
KIEU = [("mac dinh (vLLM)", "", ""),
        ("transformers BF16", "--backend pytorch --lm-backend transformers --staged", "bf16"),
        ("nanovllm 4 bit", "--backend pytorch --lm-backend nanovllm --bits 4", "int4")]
for ten, co, tai in KIEU:
    print("=== KIEU", ten, flush=True)
    if tai:
        sh(f"{A} download --precision {tai}", 600)
    if sh(f"timeout 600 {A} service start {co}", 660) == 0 and sh(RUN, 900) == 0 and os.path.exists(f"{W}/ACE-Music_3.flac"):
        sh(f"ffmpeg -v error -y -i {W}/ACE-Music_3.flac -b:a 320k {W}/ACE-Music_3.mp3; ls -la {W}", 120)
        json.dump({"kieu": ten, "seed": 103, "giay": round(time.time() - T0)}, open(f"{W}/ket_qua.json", "w"))
        print("XONG", ten, flush=True)
        break
    sh("tail -n 60 /root/.config/acemusic/service.log", 30)
    sh(f"{A} service stop; sleep 5; nvidia-smi --query-gpu=memory.used --format=csv", 90)
else:
    raise SystemExit("KHONG KIEU NAO CHAY DUOC")
