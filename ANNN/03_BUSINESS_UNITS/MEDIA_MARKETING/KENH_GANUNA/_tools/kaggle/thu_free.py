#!/usr/bin/env python3
"""CHAY THU model mien phi tren HF Space voi 1 anh Na-Ga (tai san thu, khong phai canh MV). HF bao 'can X giay, con Y' -> biet gia GPU cua tung model.
Dung: python3 thu_free.py <ltx|kandinsky|klein|qwen> ...   Ket qua: ra/*.mp4|png + ra/ket_qua.json"""
import json, os, re, shutil, sys, time
from PIL import Image
from gradio_client import Client, handle_file
G = "ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_GANUNA/ASSETS/goc/"
V = "The boy and the little girl laugh and wave happily at the camera, gentle movement, static camera, keep the exact same characters, faces, hair and clothes, smooth 3D Pixar style animation"
A = "The same boy and the same little girl, identical faces, hair and clothes, standing together in a sunny Vietnamese village yard beside a red drum, 3D Pixar style, no text"
def gal(p): return [{"image": handle_file(p), "caption": None}]
VIEC = {
 "ltx": ("Lightricks/LTX-2.5", "/run", lambda: dict(prompt=V, image_path=handle_file("in.png"), height=512, width=896, duration_s=5, seed=42, decoder="conv", auto_len=False, randomize_seed=False, do_enhance=False)),
 "kandinsky": ("kandinskylab/Kandinsky-6.0-Pro-distill-5s", "/generate", lambda: dict(prompt=V, use_beautifier=False, seed=42, image=handle_file("in.png"))),
 "klein": ("black-forest-labs/FLUX.2-klein-4B", "/generate", lambda: dict(prompt=A, input_images=gal("in.png"), mode_choice="Distilled (4 steps)", seed=42, randomize_seed=False, width=1024, height=576, num_inference_steps=4, guidance_scale=1.0, prompt_upsampling=False)),
 "qwen": ("linoyts/Qwen-Image-Edit-2511-Fast", "/infer", lambda: dict(images=gal("in.png"), prompt=A, seed=42, randomize_seed=False, height=576, width=1024)),
}
os.makedirs("ra", exist_ok=True); kq = []
im = Image.open(G + "page_cover_v1.png").convert("RGB"); W, H = 832, 480; r = max(W / im.width, H / im.height)
im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS); a, t = (im.width - W) // 2, (im.height - H) // 2
im.crop((a, t, a + W, t + H)).save("in.png"); shutil.copy("in.png", "ra/in.png")
def tep(v):
    if isinstance(v, str): return v if os.path.isfile(v) else None
    for x in (v.values() if isinstance(v, dict) else v if isinstance(v, (list, tuple)) else []):
        f = tep(x)
        if f: return f
for m in sys.argv[1:]:
    sp, api, kw = VIEC[m]; t0 = time.time(); d = {"model": m, "space": sp}
    try:
        c = Client(sp, token=os.environ["HF_TOKEN"].strip(), verbose=False); ep = c.view_api(return_format="dict", print_info=False)["named_endpoints"]; k = kw()
        if api not in ep: api = next((x for x in ("/generate", "/infer", "/run") if x in ep), None) or next(x for x in ep if any(p["parameter_name"] == "prompt" for p in ep[x]["parameters"]))
        co = {p["parameter_name"] for p in ep[api]["parameters"]}; print(m, api, sorted(co), flush=True)
        f = tep(c.predict(**{x: y for x, y in k.items() if x in co}, api_name=api)); o = f"ra/{m}{os.path.splitext(f)[1]}"; shutil.copy(f, o); d.update(ok=True, tep=o)
    except Exception as e:
        s = str(e); q = re.search(r"\((\d+)s requested vs\. (\d+)s left\)", s); d.update(ok=False, loi=s[:260], can=q and int(q[1]), con=q and int(q[2]))
    d["giay"] = round(time.time() - t0); kq.append(d); print(json.dumps(d, ensure_ascii=False), flush=True)
json.dump(kq, open("ra/ket_qua.json", "w"), indent=1)
