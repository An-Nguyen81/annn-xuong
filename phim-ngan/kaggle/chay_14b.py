# Phim ngan GaNa: khung dung 9:16 -> clip that, Wan 2.2 I2V 14B ban 4 buoc (LightX2V, Apache-2.0), nen GGUF, chay ComfyUI khong giao dien
import glob, json, os, shutil, subprocess, sys, time, urllib.request
KHO = "https://github.com/An-Nguyen81/annn-xuong/releases/download/@TAG@"
ME = 1  # Colab cat phien bat ngo: xong canh nao ra clip canh do
CHON = [x for x in "@CHON@".split(",") if x]
W, H, FPS = 480, 832, 16  # canh ngang thi ghi "w", "h" trong canh.json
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

NUT = """import os, torch
class Luu:
    CATEGORY="gana"; RETURN_TYPES=(); FUNCTION="lam"; OUTPUT_NODE=True
    @classmethod
    def INPUT_TYPES(c): return {"required": {"ten": ("STRING", {})}, "optional": {"pos": ("CONDITIONING",), "neg": ("CONDITIONING",), "lat": ("LATENT",)}}
    def lam(self, ten, pos=None, neg=None, lat=None):
        torch.save((pos, neg, lat), ten + ".tam"); os.replace(ten + ".tam", ten); return {}
class Mo:
    CATEGORY="gana"; RETURN_TYPES=("CONDITIONING","CONDITIONING","LATENT"); FUNCTION="lam"
    @classmethod
    def INPUT_TYPES(c): return {"required": {"ten": ("STRING", {})}}
    def lam(self, ten): return torch.load(ten, map_location="cpu", weights_only=False)
NODE_CLASS_MAPPINGS = {"GanaLuu": Luu, "GanaMo": Mo}
"""
TAM = "/tmp/chang"

def chang(so, s):
    """Do thi cua tung chang; moi chang chi nap mot model lon vi RAM Colab co 12 GB."""
    n = lambda loai, **v: {"class_type": loai, "inputs": v}; f = lambda k: f"{TAM}/{s['id']}.{k}"
    khung = max(33, int(s.get("giay", 2) * FPS) // 4 * 4 + 1)
    if so == 0:
        return {"chu": n("CLIPLoaderGGUF", clip_name="umt5-xxl-encoder-Q8_0.gguf", type="wan"), "vae": n("VAELoader", vae_name="Wan2.1_VAE.safetensors"),
                "pos": n("CLIPTextEncode", clip=["chu", 0], text=s["prompt"] + DUOI), "neg": n("CLIPTextEncode", clip=["chu", 0], text=""),
                "anh": n("LoadImage", image=f"{s['id']}.png"),
                "i2v": n("WanImageToVideo", positive=["pos", 0], negative=["neg", 0], vae=["vae", 0], start_image=["anh", 0], width=s.get("w", W), height=s.get("h", H), length=khung, batch_size=1),
                "luu": n("GanaLuu", ten=f(0), pos=["i2v", 0], neg=["i2v", 1], lat=["i2v", 2])}
    if so in (1, 2):
        dau = so == 1
        return {"c": n("GanaMo", ten=f(0)), "l": n("GanaMo", ten=f(so - 1)), "m": n("UnetLoaderGGUF", unet_name=CAO if dau else THAP), "ms": n("ModelSamplingSD3", model=["m", 0], shift=5.0),
                "k": n("KSamplerAdvanced", model=["ms", 0], add_noise="enable" if dau else "disable", noise_seed=s.get("hat", 7), steps=4, cfg=1.0, sampler_name="euler", scheduler="simple",
                       positive=["c", 0], negative=["c", 1], latent_image=["l", 2], start_at_step=0 if dau else 2, end_at_step=2 if dau else 4, return_with_leftover_noise="enable" if dau else "disable"),
                "luu": n("GanaLuu", ten=f(so), lat=["k", 0])}
    return {"l": n("GanaMo", ten=f(2)), "vae": n("VAELoader", vae_name="Wan2.1_VAE.safetensors"),
            "giai": n("VAEDecodeTiled", samples=["l", 2], vae=["vae", 0], tile_size=256, overlap=64, temporal_size=64, temporal_overlap=8),
            "luu": n("SaveImage", images=["giai", 0], filename_prefix=s["id"])}

def kho_hinh(s): return s.get("w", W), s.get("h", H)

def da_co(s):
    """Lan khac da tai clip canh nay len thi bo qua."""
    if not s.get("da_co"): return False
    try: return urllib.request.urlopen(urllib.request.Request(s["da_co"], method="HEAD"), timeout=30).status == 200
    except OSError: return False

def lay_khung(s):
    from PIL import Image
    W, H = kho_hinh(s)
    urllib.request.urlretrieve(f"{KHO}/{s['khung']}", "/tmp/anh")
    im = Image.open("/tmp/anh").convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r) + 1, round(im.height * r) + 1), Image.LANCZOS); a, b = (im.width - W) // 2, (im.height - H) // 2
    os.makedirs(f"{GOC}/input", exist_ok=True); im.crop((a, b, a + W, b + H)).save(f"{GOC}/input/{s['id']}.png")

def cho(may, ma, t):
    while True:
        time.sleep(2)
        if may.poll() is not None: raise RuntimeError(f"ComfyUI tat, ma {may.returncode} (-9 la het RAM)")
        h = goi(f"/history/{ma}").get(ma)
        if h and h["status"]["status_str"] == "error": raise RuntimeError(json.dumps(h["status"])[-900:])
        if h and h["status"]["completed"]: return
        if time.time() - t > 3600: raise TimeoutError("qua 60 phut mot chang")

def ghep(s):
    lenh("ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-pattern_type", "glob", "-i", f"{GOC}/output/{s['id']}_*.png", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", f"{RA}/{s['id']}.mp4")

def chay_chang(so, viec):
    con = [s for s in viec if (so == 0 or os.path.exists(f"{TAM}/{s['id']}.{so - 1}")) and not os.path.exists(f"{TAM}/{s['id']}.{so}")]
    if not con: return
    may = mo_comfy()
    for s in con:
        t = time.time()
        try:
            if so == 0: lay_khung(s)
            cho(may, goi("/prompt", {"prompt": chang(so, s)})["prompt_id"], t)
            if so == 3: ghep(s)
            print("XONG" if so == 3 else f"chang {so}", s["id"], round(time.time() - t), "s", flush=True)
        except Exception as e:
            print("LOI", so, s["id"], repr(e)[:900], flush=True)
            if may.poll() is not None: may = mo_comfy()
    may.terminate(); may.wait()

def goi_me(co):
    import zipfile
    with zipfile.ZipFile(f"{LAM}/me_{co[0]}.tam", "w") as z:
        for i in co: z.write(f"{RA}/{i}.mp4", f"{i}.mp4")
    os.replace(f"{LAM}/me_{co[0]}.tam", f"{LAM}/me_{co[0]}.zip"); print("GOI", co, flush=True)

def chinh():
    dau = time.time(); dung_may(); print("MAY SAN SANG", round(time.time() - dau), "s", flush=True)
    d = f"{GOC}/custom_nodes/gana_nut"; os.makedirs(d, exist_ok=True); open(f"{d}/__init__.py", "w").write(NUT); os.makedirs(TAM, exist_ok=True)
    viec = json.load(urllib.request.urlopen(f"{KHO}/canh.json", timeout=60))
    if CHON: viec = sorted((v for v in viec if v["id"] in CHON), key=lambda v: CHON.index(v["id"]))
    viec = [v for v in viec if not os.path.exists(f"{RA}/{v['id']}.mp4")]
    while viec:  # tung me nho de mat may cung con clip
        me = []
        while viec and len(me) < ME:
            s = viec.pop(0)
            if da_co(s): print("BO QUA", s["id"], flush=True)
            else: me.append(s)
        for so in range(4): chay_chang(so, me)
        co = [s["id"] for s in me if os.path.exists(f"{RA}/{s['id']}.mp4")]
        if co: goi_me(co)
    print("TONG", round(time.time() - dau), "s", flush=True)

chinh()
