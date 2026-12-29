# Phim ngan GaNa: khung dung 9:16 -> clip that, Wan 2.2 I2V 14B ban 4 buoc (LightX2V, Apache-2.0), nen GGUF, chay ComfyUI khong giao dien
import glob, json, os, shutil, subprocess, sys, time, urllib.request
KHO = "https://github.com/An-Nguyen81/annn-xuong/releases/download/@TAG@"
CHON = [x for x in "@CHON@".split(",") if x]
W, H, FPS = 480, 832, 16
LAM = "/kaggle/working" if os.path.isdir("/kaggle/working") else "/content"
GOC = "/tmp/ComfyUI"; RA = f"{LAM}/clip"; os.makedirs(RA, exist_ok=True)
HF = "https://huggingface.co"
NEN = "jayn7/WAN2.2-I2V_A14B-DISTILL-LIGHTX2V-4STEP-GGUF/resolve/main"
CAO, THAP = ("wan2.2_i2v_A14b_%s_noise_lightx2v_4step_720p_260412-Q4_K_S.gguf" % x for x in ("high", "low"))
TEP = [(f"{HF}/{NEN}/high_noise_260412/{CAO}", f"unet/{CAO}"), (f"{HF}/{NEN}/low_noise_260412/{THAP}", f"unet/{THAP}"),
       (f"{HF}/city96/umt5-xxl-encoder-gguf/resolve/main/umt5-xxl-encoder-Q8_0.gguf", "clip/umt5-xxl-encoder-Q8_0.gguf"),
       (f"{HF}/QuantStack/Wan2.2-I2V-A14B-GGUF/resolve/main/VAE/Wan2.1_VAE.safetensors", "vae/Wan2.1_VAE.safetensors")]
DUOI = ", 3D Pixar style animated film, keep the exact same characters, faces, hair and clothes as the first frame, lively expressive cartoon acting, natural physics"

def lenh(*a): subprocess.run(a, check=True)

def dung_may():
    print(subprocess.run("nvidia-smi -L; free -g | head -2; df -h /tmp | tail -1", shell=True, capture_output=True, text=True).stdout, flush=True)
    for kho, cho in (("comfyanonymous/ComfyUI", GOC), ("city96/ComfyUI-GGUF", f"{GOC}/custom_nodes/ComfyUI-GGUF")):
        if not os.path.isdir(f"{cho}/.git"): lenh("git", "clone", "-q", "--depth", "1", f"https://github.com/{kho}", cho)
    loc = [d for d in open(f"{GOC}/requirements.txt") if d.split("=")[0].split(">")[0].strip() not in ("torch", "torchvision", "torchaudio")]
    open("/tmp/req.txt", "w").writelines(loc)
    lenh(sys.executable, "-m", "pip", "install", "-q", "-r", "/tmp/req.txt", "gguf", "imageio[ffmpeg]")
    lenh(sys.executable, "-m", "pip", "install", "-q", "-U", "protobuf")  # sentencepiece moi doi protobuf moi hon ban co san tren Colab
    viec = [(u, f"{GOC}/models/{d}", subprocess.Popen(["curl", "-sfL", "--retry", "3", "-C", "-", "-o", f"{GOC}/models/{d}.tam", u])) for u, d in TEP if not os.path.exists(f"{GOC}/models/{d}")]
    for u, d, p in viec:
        if p.wait(): raise RuntimeError(f"tai hong {u}")
        os.replace(d + ".tam", d)
        print("TAI", os.path.basename(d), round(os.path.getsize(d) / 1e9, 1), "GB", flush=True)

def goi(duong, du_lieu=None):
    y = urllib.request.Request("http://127.0.0.1:8188" + duong, json.dumps(du_lieu).encode() if du_lieu else None, {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(y, timeout=60))

def mo_comfy():
    p = subprocess.Popen([sys.executable, "main.py", "--disable-auto-launch"], cwd=GOC, stdout=open(f"{LAM}/comfy.txt", "w"), stderr=subprocess.STDOUT)
    for _ in range(90):
        time.sleep(2)
        if p.poll() is not None: break
        try: goi("/system_stats"); return p
        except OSError: pass
    raise RuntimeError("ComfyUI khong len: " + open(f"{LAM}/comfy.txt").read()[-1500:])

def so_do(anh, loi_nhac, khung, hat):
    n = lambda loai, **v: {"class_type": loai, "inputs": v}
    lay = lambda model, them, tu, den, nguon, du: n("KSamplerAdvanced", model=[model, 0], add_noise=them, noise_seed=hat, steps=4, cfg=1.0, sampler_name="euler", scheduler="simple",
                                                     positive=["i2v", 0], negative=["i2v", 1], latent_image=nguon, start_at_step=tu, end_at_step=den, return_with_leftover_noise=du)
    return {"cao": n("UnetLoaderGGUF", unet_name=CAO), "thap": n("UnetLoaderGGUF", unet_name=THAP),
            "mc": n("ModelSamplingSD3", model=["cao", 0], shift=5.0), "mt": n("ModelSamplingSD3", model=["thap", 0], shift=5.0),
            "chu": n("CLIPLoaderGGUF", clip_name="umt5-xxl-encoder-Q8_0.gguf", type="wan"), "vae": n("VAELoader", vae_name="Wan2.1_VAE.safetensors"),
            "pos": n("CLIPTextEncode", clip=["chu", 0], text=loi_nhac), "neg": n("CLIPTextEncode", clip=["chu", 0], text=""),
            "anh": n("LoadImage", image=anh),
            "i2v": n("WanImageToVideo", positive=["pos", 0], negative=["neg", 0], vae=["vae", 0], start_image=["anh", 0], width=W, height=H, length=khung, batch_size=1),
            "k1": lay("mc", "enable", 0, 2, ["i2v", 2], "enable"), "k2": lay("mt", "disable", 2, 4, ["k1", 0], "disable"),
            "giai": n("VAEDecodeTiled", samples=["k2", 0], vae=["vae", 0], tile_size=256, overlap=64, temporal_size=64, temporal_overlap=8),
            "luu": n("SaveImage", images=["giai", 0], filename_prefix="f")}

def lam(s):
    from PIL import Image
    p = f"{GOC}/input/{s['id']}.png"; urllib.request.urlretrieve(f"{KHO}/{s['khung']}", "/tmp/anh")
    im = Image.open("/tmp/anh").convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r) + 1, round(im.height * r) + 1), Image.LANCZOS); a, b = (im.width - W) // 2, (im.height - H) // 2
    im.crop((a, b, a + W, b + H)).save(p)
    shutil.rmtree(f"{GOC}/output", ignore_errors=True); os.makedirs(f"{GOC}/output")
    khung = max(33, int(s.get("giay", 2) * FPS) // 4 * 4 + 1); t = time.time()
    ma = goi("/prompt", {"prompt": so_do(f"{s['id']}.png", s["prompt"] + DUOI, khung, s.get("hat", 7))})["prompt_id"]
    while True:
        time.sleep(3); h = goi(f"/history/{ma}").get(ma)
        if h and h["status"]["status_str"] == "error": raise RuntimeError(json.dumps(h["status"])[-900:])
        if h and h["status"]["completed"]: break
        if time.time() - t > 3600: raise TimeoutError("qua 60 phut mot canh")
    lenh("ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-pattern_type", "glob", "-i", f"{GOC}/output/f_*.png", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", f"{RA}/{s['id']}.mp4")
    print("XONG", s["id"], khung, "khung", round(time.time() - t), "s", flush=True)

def chinh():
    dau = time.time(); dung_may(); may = mo_comfy(); print("MAY SAN SANG", round(time.time() - dau), "s", flush=True)
    viec = json.load(urllib.request.urlopen(f"{KHO}/canh.json", timeout=60))
    if CHON: viec = sorted((v for v in viec if v["id"] in CHON), key=lambda v: CHON.index(v["id"]))
    for s in viec:
        if os.path.exists(f"{RA}/{s['id']}.mp4"): print("CO ROI", s["id"], flush=True); continue
        if time.time() - dau > 36000: print("HET GIO, dung truoc", s["id"], flush=True); break
        try: lam(s)
        except Exception as e: print("LOI", s["id"], repr(e)[:900], flush=True)
        if may.poll() is not None:
            print("ComfyUI tat, mo lai", open(f"{LAM}/comfy.txt").read()[-800:], flush=True); may = mo_comfy()
    may.terminate(); print("TONG", round(time.time() - dau), "s", flush=True)

chinh()
