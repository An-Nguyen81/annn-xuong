# Phim ngan GaNa tren Kaggle GPU (mien phi): khung dung 9:16 -> clip that, Wan 2.2 TI2V-5B (Apache-2.0)
import gc, json, os, subprocess, sys, time, urllib.request
os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")
KHO = "https://github.com/An-Nguyen81/annn-xuong/releases/download/@TAG@"
subprocess.run(["nvidia-smi", "-L"])
subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-U", "diffusers>=0.35", "transformers", "accelerate", "ftfy", "imageio[ffmpeg]"], check=True)
import torch
from PIL import Image
from diffusers import AutoencoderKLWan, WanImageToVideoPipeline
from diffusers.utils import export_to_video
torch.set_grad_enabled(False)
def tai(ten, ra): urllib.request.urlretrieve(f"{KHO}/{ten}", ra); return ra
viec = json.load(open(tai("canh.json", "/kaggle/temp_canh.json" if os.access("/kaggle", os.W_OK) else "/tmp/canh.json"), encoding="utf-8"))
RA = "/kaggle/working/clip"; os.makedirs(RA, exist_ok=True)
W, H, dt = 704, 1280, torch.float16
MID = "FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers"
vae = AutoencoderKLWan.from_pretrained(MID, subfolder="vae", torch_dtype=torch.float32)
pipe = WanImageToVideoPipeline.from_pretrained(MID, vae=vae, torch_dtype=dt, low_cpu_mem_usage=True); print("MODEL", MID, flush=True)
DUOI = ", 3D Pixar style animated film, keep the exact same characters, faces, hair and clothes as the first frame, lively expressive cartoon acting, natural physics"
pipe.text_encoder.to("cuda"); emb = {}
for s in viec:
    emb[s["id"]] = pipe.encode_prompt(prompt=s["prompt"] + DUOI, do_classifier_free_guidance=False, device="cuda", dtype=dt)[0].cpu()
te = pipe.text_encoder; pipe.register_modules(text_encoder=None); del te; gc.collect(); torch.cuda.empty_cache()
print("VRAM sau text encoder", round(torch.cuda.memory_allocated() / 2**30, 2), flush=True)
pipe.enable_model_cpu_offload(); pipe.vae.enable_tiling(); t0 = time.time()
for s in viec:
    if time.time() - t0 > 30000: break
    try:
        im = Image.open(tai(s["khung"], f"/tmp/{s['id']}")).convert("RGB"); r = max(W / im.width, H / im.height)
        im = im.resize((round(im.width * r) + 1, round(im.height * r) + 1), Image.LANCZOS); a, b = (im.width - W) // 2, (im.height - H) // 2
        t1 = time.time(); n = int(s.get("giay", 2) * 24) // 4 * 4 + 1
        fr = pipe(image=im.crop((a, b, a + W, b + H)), prompt_embeds=emb[s["id"]].to("cuda"), height=H, width=W, num_frames=n, num_inference_steps=s.get("buoc", 4), guidance_scale=1.0, generator=torch.Generator("cpu").manual_seed(s.get("hat", 7))).frames[0]
        export_to_video(fr, f"{RA}/{s['id']}.mp4", fps=24, quality=9); print("XONG", s["id"], n, "khung", round(time.time() - t1), "s", flush=True)
    except Exception as e: print("LOI", s["id"], repr(e)[:300], flush=True)
    gc.collect(); torch.cuda.empty_cache()
print("TONG", round(time.time() - t0), "s", flush=True)
