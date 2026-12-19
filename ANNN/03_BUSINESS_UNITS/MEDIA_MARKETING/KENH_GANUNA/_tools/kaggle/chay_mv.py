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
torch.set_grad_enabled(False)  # 17/12 lan 3: encode_prompt goi ngoai pipe() KHONG co no_grad -> giu ca do thi autograd tren GPU = OOM that su
from PIL import Image
from diffusers import WanImageToVideoPipeline, AutoencoderKLWan
from diffusers.utils import export_to_video
K = "/kaggle/temp/x/ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_GANUNA"
cfg = json.load(open(f"{K}/_tools/kaggle/viec_mv.json", encoding="utf-8"))  # MV Tet: khung Flow -> Wan, khong ton credit Flow
VIEC = None  # day_mv.py thay dong nay bang danh sach canh san sang
if VIEC: cfg["shots"] = VIEC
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
    rel = json.load(urllib.request.urlopen("https://api.github.com/repos/An-Nguyen81/annn-xuong/releases/tags/mv-wan", timeout=20))
    da_co = {a["name"].rsplit(".", 1)[0] for a in rel.get("assets", [])}  # 17/12: clip Kaggle co tien to phu_
except Exception as e: print("khong doc duoc release", repr(e)[:120], flush=True)
# 17/12 lan 2: OOM van xay ra vi maybe_free_model_hooks KHONG dua text encoder (UMT5 ~11GB) khoi GPU
# -> ma hoa prompt cho TAT CA canh truoc, giu embedding tren CPU, roi go hook + day han text encoder ve CPU
import gc, accelerate
viec = [s for s in cfg["shots"] if s["id"] not in da_co]
for s in cfg["shots"]:
    if s["id"] in da_co: print("DA CO", s["id"], flush=True)
emb = {}
for s in viec:
  with torch.no_grad():
    pe, ne = pipe.encode_prompt(prompt=s["prompt"] + ", 3D Pixar style animated film, keep the exact same characters, faces, hair and clothes as the first frame, smooth expressive character animation, cinematic, " + ("Vietnamese fishing village" if s["id"].startswith("GNN") else "festive Vietnamese Tet"), negative_prompt=NEG,
                                do_classifier_free_guidance=g > 1.0, device="cuda", dtype=dt)
    emb[s["id"]] = (pe.detach().cpu(), ne.detach().cpu() if ne is not None else None)
    del pe, ne; torch.cuda.empty_cache()
pipe.remove_all_hooks()  # go chuoi offload cu (hook transformer tro toi text encoder)
# 17/12 lan 4: kernel chet im lang sau buoc nay (nghi het RAM may 29GB: text encoder 11GB + transformer 10GB tren CPU) -> bo han text encoder
te = pipe.text_encoder; te.to("cpu"); pipe.register_modules(text_encoder=None); del te; gc.collect(); torch.cuda.empty_cache()
pipe.enable_model_cpu_offload()  # dung lai chuoi offload KHONG co text encoder
try:
    import psutil; print("RAM dung", round(psutil.Process().memory_info().rss / 2**30, 1), "GB / tong", round(psutil.virtual_memory().total / 2**30, 1), "GB", flush=True)
except Exception: pass
print("VRAM sau khi bo text encoder", round(torch.cuda.memory_allocated() / 2**30, 2), "GB", flush=True)
t0 = time.time()
for s in viec:
    if time.time() - t0 > cfg.get("gioi_han_giay", 30000): break
    out = f"/kaggle/working/clip/{s['id']}.mp4"
    if "url" in s:
        p = f"/kaggle/temp/{s['id']}.jpg"; urllib.request.urlretrieve(s["url"], p); im = Image.open(p).convert("RGB")
    else: im = Image.open(f"{K}/{s['anh']}").convert("RGB")
    W, H = cfg.get("w", 832), cfg.get("h", 480)
    w0, h0 = im.size; r = max(W / w0, H / h0); im = im.resize((int(w0 * r) + 1, int(h0 * r) + 1))
    l, t = (im.width - W) // 2, (im.height - H) // 2; im = im.crop((l, t, l + W, t + H))
    t1 = time.time()
    pe, ne = emb[s["id"]]
    fr = pipe(image=im, prompt_embeds=pe.to("cuda"), negative_prompt_embeds=ne.to("cuda") if ne is not None else None,
              height=H, width=W, num_frames=cfg.get("frames", 81), num_inference_steps=buoc, guidance_scale=g,
              generator=torch.Generator("cpu").manual_seed(7)).frames[0]
    export_to_video(fr, out, fps=cfg.get("fps", 16)); print("XONG", s["id"], round(time.time() - t1), "s", flush=True)
    gc.collect(); torch.cuda.empty_cache()
print("TONG", round(time.time() - t0), "s")
