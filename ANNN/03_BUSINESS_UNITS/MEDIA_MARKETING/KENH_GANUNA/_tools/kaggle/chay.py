# GaNuNa - chay tren Kaggle GPU (mien phi, khong can the): Wan 2.2 TI2V-5B image->video
import os, json, subprocess, sys, time, glob
os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")  # 17/12: chong phan manh VRAM T4
import urllib.request
for u in ["https://pypi.org/simple/diffusers/", "https://github.com", "https://huggingface.co"]:
    try: urllib.request.urlopen(u, timeout=15); print("NET OK", u, flush=True)
    except Exception as e: print("NET FAIL", u, repr(e)[:120], flush=True)
subprocess.run(["nvidia-smi", "-L"])
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-U", "diffusers>=0.35", "transformers", "accelerate", "ftfy", "imageio[ffmpeg]"], check=True)
subprocess.run(["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--sparse", "https://github.com/An-Nguyen81/annn-xuong", "/kaggle/temp/x"], check=True)
subprocess.run(["git", "-C", "/kaggle/temp/x", "sparse-checkout", "set", "ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_GANUNA"], check=True)
import torch
from PIL import Image
from diffusers import WanImageToVideoPipeline, AutoencoderKLWan
from diffusers.utils import export_to_video
K = "/kaggle/temp/x/ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_GANUNA"
cfg = json.load(open(f"{K}/_tools/kaggle/viec.json", encoding="utf-8"))
dt = torch.float16  # T4/P100 khong co bf16
pipe, buoc, g = None, 30, 5.0
for mid, b, gg in [("FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers", 4, 1.0), ("Wan-AI/Wan2.2-TI2V-5B-Diffusers", 30, 5.0)]:
    try:
        vae = AutoencoderKLWan.from_pretrained(mid, subfolder="vae", torch_dtype=torch.float32)
        pipe = WanImageToVideoPipeline.from_pretrained(mid, vae=vae, torch_dtype=dt); buoc, g = b, gg; print("MODEL", mid, flush=True); break
    except Exception as e: print("bo qua", mid, repr(e)[:200], flush=True)
pipe.enable_model_cpu_offload(); pipe.vae.enable_tiling()
NEG = "blurry, deformed, extra fingers, distorted face, text, watermark, flicker, static, low quality, realistic photo"
os.makedirs("/kaggle/working/clip", exist_ok=True)
# 17/12: bo qua canh da co trong release ganuna-clip (khong lam lai, khong spam Telegram)
da_co = set()
try:
    rel = json.load(urllib.request.urlopen("https://api.github.com/repos/An-Nguyen81/annn-xuong/releases/tags/ganuna-clip", timeout=20))
    da_co = {a["name"].rsplit("_", 1)[0] for a in rel.get("assets", [])}
except Exception as e: print("khong doc duoc release", repr(e)[:120], flush=True)
t0 = time.time()
for s in cfg["shots"]:
    if time.time() - t0 > cfg.get("gioi_han_giay", 30000): break
    if s["id"] in da_co: print("DA CO", s["id"], flush=True); continue
    out = f"/kaggle/working/clip/{s['id']}.mp4"
    im = Image.open(f"{K}/{s['anh']}").convert("RGB")
    W, H = cfg.get("w", 832), cfg.get("h", 480)
    w0, h0 = im.size; r = max(W / w0, H / h0); im = im.resize((int(w0 * r) + 1, int(h0 * r) + 1))
    l, t = (im.width - W) // 2, (im.height - H) // 2; im = im.crop((l, t, l + W, t + H))
    t1 = time.time()
    # 17/12 sua OOM T4: ma hoa prompt truoc roi dua text encoder (UMT5 ~11GB) ve CPU, tranh VAE+text encoder cung nam tren GPU
    pe, ne = pipe.encode_prompt(prompt=s["prompt"] + ", 3D Pixar style animated film, smooth expressive character animation, cinematic", negative_prompt=NEG,
                                do_classifier_free_guidance=g > 1.0, device="cuda", dtype=dt)
    pipe.maybe_free_model_hooks(); torch.cuda.empty_cache()
    fr = pipe(image=im, prompt_embeds=pe, negative_prompt_embeds=ne,
              height=H, width=W, num_frames=cfg.get("frames", 81), num_inference_steps=buoc, guidance_scale=g,
              generator=torch.Generator("cpu").manual_seed(7)).frames[0]
    export_to_video(fr, out, fps=cfg.get("fps", 16)); print("XONG", s["id"], round(time.time() - t1), "s", flush=True)
print("TONG", round(time.time() - t0), "s")
