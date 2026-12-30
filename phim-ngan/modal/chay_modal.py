"""Khung 9:16 -> clip that tren GPU Modal, dung lai may Wan 2.2 14B 4 buoc trong chay_14b.py.
modal run chay_modal.py --tag dem-30-12 --chon V02,V18,V07     Chi chay tay. Moi luot 1 may, toi da 30 phut (duoi 1,5 USD), khong tu chay lai."""
import time
from pathlib import Path

import modal

GPU, GIA_GIAY, TRAN_PHUT, TOI_DA = "L40S", .000553 + 4 * .0000131 + 32 * .00000222, 30, 20
app = modal.App("gana-clip")
kho = modal.Volume.from_name("gana-model", create_if_missing=True)
CHO = "/opt/ComfyUI"
may = (modal.Image.debian_slim(python_version="3.11").apt_install("git", "curl", "ffmpeg", "procps", "libgl1", "libglib2.0-0")
       .pip_install("torch", "torchvision", "torchaudio")
       .run_commands(f"git clone -q --depth 1 https://github.com/comfyanonymous/ComfyUI {CHO}", f"git clone -q --depth 1 https://github.com/city96/ComfyUI-GGUF {CHO}/custom_nodes/ComfyUI-GGUF",
                     f"pip install -q -r {CHO}/requirements.txt gguf 'imageio[ffmpeg]' protobuf",
                     f"cd {CHO}/models && for d in unet clip vae; do rm -rf $d; ln -s /m/$d $d; done; mkdir -p /content"))


@app.function(image=may, gpu=GPU, cpu=4, memory=32768, volumes={"/m": kho}, timeout=TRAN_PHUT * 60, max_containers=1, retries=0)
def lam(ma, tag, chon):
    """Tra tung clip ngay khi xong, may bi ngat giua chung van giu duoc clip da ra."""
    import os, subprocess, sys, threading
    for d in ("unet", "clip", "vae"): os.makedirs(f"/m/{d}", exist_ok=True)
    Path("/content/chay.py").write_text(ma.replace("/tmp/ComfyUI", CHO).replace("@TAG@", tag).replace("@CHON@", ",".join(chon)))
    p = subprocess.Popen([sys.executable, "-u", "/content/chay.py"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    threading.Thread(target=lambda: [print(d, end="", flush=True) for d in p.stdout], daemon=True).start()
    da, luu = set(), False
    while True:
        het = p.poll() is not None
        if not luu and (het or Path("/content/comfy.txt").exists()): kho.commit(); luu = True
        for z in Path("/content").glob("me_*.zip"):
            if z.name not in da: da.add(z.name); yield z.name, z.read_bytes()
        if het: break
        time.sleep(3)
    if p.returncode: raise RuntimeError(f"may dung, ma {p.returncode}")


@app.local_entrypoint()
def main(tag: str, chon: str, ra: str = "ra"):
    import io, zipfile
    ds = [x for x in chon.replace(" ", ",").split(",") if x]
    if not 0 < len(ds) <= TOI_DA: raise SystemExit(f"Moi luot tu 1 toi {TOI_DA} canh")
    Path(ra).mkdir(exist_ok=True); t = time.time(); n = 0
    for ten, b in lam.remote_gen((Path(__file__).parent / "chay_14b.py").read_text(encoding="utf-8"), tag, ds):
        with zipfile.ZipFile(io.BytesIO(b)) as z: z.extractall(ra); n += len(z.namelist())
        print("NHAN", ten, flush=True)
    g = time.time() - t; print(f"TONG {n}/{len(ds)} clip, {g:.0f} giay, uoc toi da {g * GIA_GIAY:.2f} USD, moi clip {g * GIA_GIAY / max(n, 1):.3f} USD")
