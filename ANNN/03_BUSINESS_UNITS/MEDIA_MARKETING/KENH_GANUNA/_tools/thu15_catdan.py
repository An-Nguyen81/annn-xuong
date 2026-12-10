"""Canh thu 15s kieu hoat hinh cat dan 3D cho GaNuNa: Bu khoe kem -> Na voi -> Ga xuat hien doa -> Ga hien voi em -> Bu chay, Muc duoi."""
import math, random, subprocess, os
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageEnhance

W, H, FPS, DUR = 1280, 720, 24, 15.0
os.makedirs('f', exist_ok=True)
bg0 = Image.open('boi_canh_lang_v1.png').convert('RGB')
bw, bh = bg0.size
# vung duong dat + ruong o goc trai duoi, lam nen tam nhan vat
bg0 = bg0.crop((0, int(bh * .38), int(bw * .62), bh)).filter(ImageFilter.GaussianBlur(3))
bg0 = ImageEnhance.Color(bg0).enhance(1.1)

def sp(n, h):
    im = Image.open(n).convert('RGBA'); bb = im.getbbox(); im = im.crop(bb)
    r = h / im.height; return im.resize((int(im.width * r), int(h)), Image.LANCZOS)
NA = sp('na_cut.png', 330); GA = sp('ga_v1_cut.png', 470); BU = sp('phu_bu_v1_cut.png', 560); MUC = sp('phu_muc_v1_cut.png', 260)

def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def lerp(a, b, x): return a + (b - a) * x

dust = []
def paste(fr, im, cx, by, sx=1., sy=1., flip=False, rot=0.):
    w, h = int(im.width * sx), int(im.height * sy)
    t = im.resize((max(1, w), max(1, h)), Image.BILINEAR)
    if flip: t = t.transpose(Image.FLIP_LEFT_RIGHT)
    if rot: t = t.rotate(rot, resample=Image.BICUBIC, expand=True)
    # bong do
    sh = Image.new('RGBA', (int(w * .8), 26), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((0, 0, sh.width - 1, 25), fill=(0, 0, 0, 70))
    fr.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)), (int(cx - sh.width / 2), int(by - 13)))
    fr.alpha_composite(t, (int(cx - t.width / 2), int(by - t.height)))

def khung(t):
    # may quay: zoom nen + rung khi Ga xuat hien
    z = 1.0 + .06 * t / DUR
    camx, camy, shake = 0, 0, 0
    if 4.2 < t < 6.0: shake = 10 * math.sin(t * 60) * (6.0 - t)
    zoom = 1.0
    if 9 <= t < 13: zoom = lerp(1.0, 1.35, ease((t - 9) / .6))
    if t >= 13: zoom = lerp(1.35, 1.0, ease((t - 13) / .5))
    bw2, bh2 = int(W * z * zoom), int(H * z * zoom)
    bg = bg0.resize((bw2, bh2), Image.BILINEAR)
    ox = (bw2 - W) // 2 + int(shake); oy = (bh2 - H) // 2 + int(shake * .5)
    fr = bg.crop((ox, oy, ox + W, oy + H)).convert('RGBA')
    S = zoom; gy = H - 40  # mat dat
    def X(x): return W / 2 + (x - W / 2) * S + shake
    # BU: 0-4 di vao khoe kem; 4-9 run; 13+ chay mat
    bu_x = lerp(1400, 930, ease(t / 2.0))
    bob = abs(math.sin(t * 7)) * 10 if t < 2 else 0
    bsx = bsy = 1
    if 4.5 < t < 13: bu_x += math.sin(t * 55) * 4; bsy = .97 + .03 * math.sin(t * 40)
    if t >= 13: bu_x = lerp(930, 1700, ease((t - 13) / 1.2)); bob = abs(math.sin(t * 16)) * 20
    if t < 13.0 or bu_x < 1650:
        paste(fr, BU, X(bu_x), gy - bob, S * bsx, S * bsy, flip=t >= 13)
    # NA: nhay voi kem 1.5-4; cuoi cuoi 9+
    na_x = 420; na_j = 0; nsx = nsy = 1
    if 1.5 < t < 4: na_j = abs(math.sin((t - 1.5) * 7)) * 60; nsy = 1 + .06 * math.sin((t - 1.5) * 14)
    if t >= 9: na_j = abs(math.sin(t * 9)) * 18
    paste(fr, NA, X(na_x), gy - 10 - na_j, S * nsx, S * nsy)
    # GA: 4-6 truot vao tu trai, squash; 6-9 dung chan truoc Na doa Bu; 9-13 quay sang em (lat) hien
    if t >= 4:
        gx = lerp(-300, 640, ease((t - 4) / .9))
        land = max(0, 1 - (t - 4.9) * 4) if t > 4.9 else 0
        gsx, gsy = 1 + .12 * land, 1 - .12 * land
        breath = .02 * math.sin(t * 6) if 6 < t < 9 else 0
        flip = 9 <= t < 13
        rot = 4 * math.sin(t * 5) if 9 <= t < 13 else 0
        paste(fr, GA, X(gx), gy, S * (gsx + breath), S * (gsy + breath), flip=flip, rot=rot)
        if 4.8 < t < 6.5:
            random.seed(int(t * 24))
            d = ImageDraw.Draw(fr)
            for k in range(25):
                r = random.uniform(8, 26) * (6.5 - t); px = X(640) + random.uniform(-260, 260); py = gy - random.uniform(0, 80)
                d.ellipse((px - r, py - r, px + r, py + r), fill=(200, 170, 120, 120))
    # MUC: duoi theo Bu 12.8+
    if t >= 12.6:
        mx = lerp(-200, 1600, ease((t - 12.6) / 2.2)); mb = abs(math.sin(t * 18)) * 25
        paste(fr, MUC, X(mx), gy - mb, S, S)
    # lap lanh khi Ga hien
    if 9.3 < t < 12.5:
        d = ImageDraw.Draw(fr); random.seed(int(t * 6))
        for k in range(8):
            px, py = X(640) + random.uniform(-220, 220), H * .35 + random.uniform(-120, 120); r = 10 + 6 * math.sin(t * 10 + k)
            d.polygon([(px, py - r * 2), (px + r * .5, py), (px, py + r * 2), (px - r * .5, py)], fill=(255, 245, 160, 230))
            d.polygon([(px - r * 2, py), (px, py + r * .5), (px + r * 2, py), (px, py - r * .5)], fill=(255, 245, 160, 230))
    # vien toi khi Ga doa
    if 6 < t < 9:
        v = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dv = ImageDraw.Draw(v)
        dv.rectangle((0, 0, W, H), outline=(60, 0, 0, 120), width=60)
        fr.alpha_composite(v.filter(ImageFilter.GaussianBlur(30)))
    return fr.convert('RGB')

for i in range(int(DUR * FPS)):
    khung(i / FPS).save(f'f/{i:04d}.jpg', quality=92)

# am thanh tong hop: nhac nen pluck + tieng dong
SR = 44100; N = int(SR * DUR); a = np.zeros(N)
def add(s, t0, g=1.):
    i = int(t0 * SR); a[i:i + len(s)] += g * s[:max(0, N - i)]
def tone(f, d, tp='sin'):
    t = np.arange(int(SR * d)) / SR; x = np.sin(2 * np.pi * f * t) if tp == 'sin' else np.sign(np.sin(2 * np.pi * f * t))
    return x * np.exp(-t * 6)
def sweep(f0, f1, d):
    t = np.arange(int(SR * d)) / SR; f = np.linspace(f0, f1, len(t)); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3)
notes = [262, 330, 392, 330, 294, 349, 440, 349]
for k in range(int(9 / .25)):  # nhac vui 0-6 va 9-15
    tt = k * .25
    if tt < 4.2: add(tone(notes[k % 8], .3) * .25, tt)
for k in range(int(6 / .25)):
    add(tone(notes[k % 8] * 1.5, .3) * .2, 9 + k * .25)
for tt in (1.6, 2.0, 2.4, 2.8, 3.2, 3.6): add(sweep(300, 900, .25) * .35, tt)  # boing Na nhay
add(np.random.randn(int(SR * .8)) * np.exp(-np.arange(int(SR * .8)) / SR * 4) * .5, 4.0)  # whoosh
for tt in (4.9, 5.6, 6.3, 7.0, 7.7, 8.4): add(tone(55, .4) * .9, tt)  # thinh thich nhac trum
for tt in (9.2, 9.6, 10.0): add(tone(1568, .4) * .25 + tone(2093, .4) * .2, tt)  # ting
for tt in (13.0, 13.4, 13.8, 14.2): add(sweep(500, 380, .18) * .5, tt)  # gau gau
a = a / max(1e-6, np.abs(a).max()) * .8
import wave
with wave.open('a.wav', 'w') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a * 32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', 'f/%04d.jpg', '-i', 'a.wav', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', 'GaNuNa_thu15s.mp4'], check=True)
print('xong')
