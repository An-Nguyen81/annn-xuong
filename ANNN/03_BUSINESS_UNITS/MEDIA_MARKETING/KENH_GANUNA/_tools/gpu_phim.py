"""GaNuNa – dây chuyền PHIM THẬT bằng model mã nguồn mở trên GPU Modal (30 USD credit miễn phí/tháng).
Công thức chuẩn ngành 2026 (học từ Buzzy / AniMaker / Segmind "Indie Anime Maker"): bảng nhân vật → khung đầu mỗi shot
(Qwen-Image-Edit-2509, giữ đúng mặt Na/Ga từ ảnh tham chiếu) → clip 5s (Wan 2.2 I2V A14B + LoRA Lightning 4 bước) → ghép.
Chạy: modal run gpu_phim.py --kich-ban ../TAP/gnn001_shots.json --ra ra/   (cần MODAL_TOKEN_ID / MODAL_TOKEN_SECRET)
"""
import json, os, sys
import modal

app = modal.App("ganuna-phim")
img = (modal.Image.debian_slim(python_version="3.11")
       .apt_install("ffmpeg", "git")
       .pip_install("torch==2.7.1", "torchvision", "git+https://github.com/huggingface/diffusers", "transformers>=4.51", "accelerate",
                    "peft", "sentencepiece", "ftfy", "imageio[ffmpeg]", "pillow", "huggingface_hub[hf_transfer]")
       .env({"HF_HUB_ENABLE_HF_TRANSFER": "1"}))
vol = modal.Volume.from_name("ganuna-models", create_if_missing=True)
NEG = "blurry, deformed hands, extra fingers, distorted face, text, watermark, logo, flicker, low quality, static"


@app.cls(image=img, gpu="A100-80GB", volumes={"/m": vol}, timeout=3600, scaledown_window=120)
class May:
    @modal.enter()
    def nap(self):
        import torch
        from diffusers import QwenImageEditPlusPipeline, WanImageToVideoPipeline
        os.environ["HF_HOME"] = "/m/hf"
        self.edit = QwenImageEditPlusPipeline.from_pretrained("Qwen/Qwen-Image-Edit-2509", torch_dtype=torch.bfloat16).to("cuda")
        self.vid = WanImageToVideoPipeline.from_pretrained("Wan-AI/Wan2.2-I2V-A14B-Diffusers", torch_dtype=torch.bfloat16).to("cuda")
        try:  # tăng tốc 4 bước (lightx2v Lightning)
            self.vid.load_lora_weights("lightx2v/Wan2.2-Lightning", weight_name="Wan2.2-I2V-A14B-4steps-lora-rank64-Seko-V1/high_noise_model.safetensors", adapter_name="hi")
            self.vid.load_lora_weights("lightx2v/Wan2.2-Lightning", weight_name="Wan2.2-I2V-A14B-4steps-lora-rank64-Seko-V1/low_noise_model.safetensors", adapter_name="lo",
                                       load_into_transformer_2=True)
            self.vid.set_adapters(["hi", "lo"], adapter_weights=[1.0, 1.0]); self.buoc = 4; self.cfg = 1.0
        except Exception as e:
            print("Khong nap duoc Lightning, chay 30 buoc:", e); self.buoc = 30; self.cfg = 4.0
        vol.commit()

    @modal.method()
    def khung_dau(self, refs: list, prompt: str, w: int = 1280, h: int = 720, seed: int = 0) -> bytes:
        import io, torch
        from PIL import Image
        ims = [Image.open(io.BytesIO(b)).convert("RGB") for b in refs]
        out = self.edit(image=ims, prompt=prompt, negative_prompt=NEG, true_cfg_scale=4.0, num_inference_steps=40,
                        generator=torch.Generator("cuda").manual_seed(seed)).images[0]
        out = out.resize((w, h))
        b = io.BytesIO(); out.save(b, "PNG"); return b.getvalue()

    @modal.method()
    def clip(self, khung: bytes, prompt: str, giay: float = 5.0, seed: int = 0) -> bytes:
        import io, tempfile, torch
        from PIL import Image
        from diffusers.utils import export_to_video
        im = Image.open(io.BytesIO(khung)).convert("RGB").resize((1280, 720))
        n = int(16 * giay) // 4 * 4 + 1
        fr = self.vid(image=im, prompt=prompt, negative_prompt=NEG, height=720, width=1280, num_frames=n, guidance_scale=self.cfg,
                      num_inference_steps=self.buoc, generator=torch.Generator("cuda").manual_seed(seed)).frames[0]
        p = tempfile.mktemp(suffix=".mp4"); export_to_video(fr, p, fps=16)
        return open(p, "rb").read()


@app.local_entrypoint()
def main(kich_ban: str, ra: str = "ra", chi: str = ""):
    """kich_ban: JSON {'refs': {'na': path, 'ga': path, ...}, 'shots': [{'id','refs':[..],'khung':prompt,'chuyen_dong':prompt,'giay':5}]}"""
    os.makedirs(ra, exist_ok=True)
    kb = json.load(open(kich_ban, encoding="utf-8")); base = os.path.dirname(os.path.abspath(kich_ban))
    refs = {k: open(os.path.join(base, v), "rb").read() for k, v in kb["refs"].items()}
    m = May()
    shots = [s for s in kb["shots"] if not chi or s["id"] in chi.split(",")]
    # khung đầu song song rồi clip song song
    kh = list(m.khung_dau.starmap([([refs[r] for r in s["refs"]], s["khung"], 1280, 720, i) for i, s in enumerate(shots)]))
    for s, b in zip(shots, kh):
        open(os.path.join(ra, f"{s['id']}.png"), "wb").write(b)
    cl = list(m.clip.starmap([(b, s["chuyen_dong"], s.get("giay", 5), i) for i, (s, b) in enumerate(zip(shots, kh))]))
    for s, b in zip(shots, cl):
        open(os.path.join(ra, f"{s['id']}.mp4"), "wb").write(b)
    print("XONG", len(cl), "clip")
