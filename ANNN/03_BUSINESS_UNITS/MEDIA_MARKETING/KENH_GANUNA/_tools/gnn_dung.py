#!/usr/bin/env python3
"""GaNuNa – máy dựng phim hoạt hình cắt dán 3D (miễn phí, chạy 24/7 trên GitHub Actions).
Đọc kịch bản máy (JSON) → dựng từng khung bằng PIL (nhân vật tách nền, rig đầu/thân, chớp mắt, miệng, biểu cảm vẽ chồng,
máy quay zoom/lia/rung, hiệu ứng bụi/lấp lánh/xu/nước mắt…) → âm thanh tổng hợp (tiếng động + nhạc theo tâm trạng)
→ MP4 16:9 (YouTube) + các bản 9:16 ~90s (Reels/TikTok/IG/X/Shorts).
Dùng: python gnn_dung.py <tap.json> <thu_muc_ra> [--nhap]   (--nhap: 12 fps, 854x480 để xem nhanh)
"""
import json, math, os, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
KENH = os.path.dirname(HERE)
spec_path, RA = sys.argv[1], sys.argv[2]
NHAP = '--nhap' in sys.argv
os.makedirs(RA, exist_ok=True)
SPEC = json.load(open(spec_path, encoding='utf-8'))
W, H = (854, 480) if NHAP else (1920, 1080)
FPS = 12 if NHAP else 24
FONT = os.path.join(KENH, '..', 'KENH_PHIM_NGAN', 'PRODUCTION', 'XCG-T03', 'hoathinh', 'fonts', 'baloo2.ttf')
if not os.path.exists(FONT):
    FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
A = lambda p: os.path.join(KENH, 'ASSETS', p)


def font(s):
    return ImageFont.truetype(FONT, int(s))

# ------------------------------------------------------------------ tài nguyên
_cache = {}


def cutout(path, key=None):
    """Ảnh nhân vật/đạo cụ → RGBA tách nền, cắt sát (cache vào ASSETS/cut/)."""
    key = key or os.path.splitext(os.path.basename(path))[0]
    if key in _cache:
        return _cache[key]
    cdir = A('cut'); os.makedirs(cdir, exist_ok=True)
    cp = os.path.join(cdir, key + '.png')
    if not os.path.exists(cp):
        from rembg import remove, new_session
        global _ses
        try:
            _ses
        except NameError:
            _ses = new_session('isnet-general-use')
        im = Image.open(path).convert('RGB'); im.thumbnail((1400, 1400))
        crop = SPEC.get('crop', {}).get(key)
        if crop:
            w, h = im.size; im = im.crop((int(crop[0] * w), int(crop[1] * h), int(crop[2] * w), int(crop[3] * h)))
        o = remove(im, session=_ses)
        a = np.array(o); a[..., 3] = np.where(a[..., 3] < 30, 0, a[..., 3]); o = Image.fromarray(a)
        o = o.crop(o.getbbox()); o.save(cp)
    im = Image.open(cp).convert('RGBA')
    _cache[key] = im
    return im


def nen(name):
    k = 'bg_' + name
    if k not in _cache:
        p = None
        for ext in ('.jpg', '.png'):
            for d in ('nen', 'goc'):
                q = A(f'{d}/{name}{ext}')
                if os.path.exists(q):
                    p = q
        im = Image.open(p).convert('RGB')
        r = max(W * 1.6 / im.width, H * 1.6 / im.height, 1.0)
        _cache[k] = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    return _cache[k]

# ------------------------------------------------------------------ toán nhỏ


def ease(x, kind='io'):
    x = max(0., min(1., x))
    if kind == 'lin': return x
    if kind == 'out': return 1 - (1 - x) ** 3
    if kind == 'in': return x ** 3
    if kind == 'back': c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
    return x * x * (3 - 2 * x)


def val(v, p, kind='io'):
    """v: số hoặc [a,b] hoặc [[t,v],...] (t 0..1)."""
    if isinstance(v, (int, float)): return v
    if isinstance(v, list) and v and isinstance(v[0], list):
        for (t0, a), (t1, b) in zip(v, v[1:]):
            if p <= t1: return a + (b - a) * ease((p - t0) / max(1e-6, t1 - t0), kind)
        return v[-1][1]
    if isinstance(v, list) and len(v) == 2: return v[0] + (v[1] - v[0]) * ease(p, kind)
    return v

# ------------------------------------------------------------------ nhân vật


class NV:
    def __init__(self, cid, c):
        self.id, self.c = cid, c
        self.img = cutout(A(c['img']), cid)
        self.rig = c.get('rig', {})
        im = self.img; w, h = im.size
        ny = int(self.rig.get('neck', 0) * h)
        self.head = self.body = None
        if ny:
            # đầu: phần trên cổ (mép dưới mờ để nối liền thân)
            m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m)
            d.rectangle((0, 0, w, ny), fill=255)
            m = m.filter(ImageFilter.GaussianBlur(6))
            hd = im.copy(); hd.putalpha(Image.fromarray(np.minimum(np.array(im.split()[3]), np.array(m))))
            self.head = hd.crop((0, 0, w, min(h, ny + 30)))
            self.body = im
        # màu da quanh mắt để vẽ mí
        self.skin = []
        a = np.array(im)
        for ex, ey, er in self.rig.get('eyes', []):
            x, y = int(ex * w), int((ey - er * 1.6) * h)
            y = max(0, min(h - 1, y)); x = max(0, min(w - 1, x))
            self.skin.append(tuple(int(v) for v in a[y, x, :3]))

    def ve(self, fr, st, t):
        """st: x (0..1 khung), y chân (0..1), s (chiều cao theo khung), flip, rot, sx, sy, nod, face{...}"""
        im = self.img
        hfr = st['s'] * H
        r = hfr / im.height
        sx, sy = r * st.get('sx', 1), r * st.get('sy', 1)
        w, h = max(1, int(im.width * sx)), max(1, int(im.height * sy))
        base = im.resize((w, h), Image.BILINEAR)
        # gật/nghiêng đầu
        nod = st.get('nod', 0)
        if self.head is not None and abs(nod) > .2:
            ny = int(self.rig['neck'] * h)
            hd = self.head.resize((w, int(self.head.height * sy)), Image.BILINEAR)
            base2 = base.copy()
            # xoá đầu cũ (giữ phần dưới cổ)
            cl = Image.new('RGBA', (w, ny), (0, 0, 0, 0)); base2.paste(cl, (0, 0))
            hdr = hd.rotate(nod, resample=Image.BICUBIC, center=(w * self.rig.get('neck_x', .5), ny))
            base2.alpha_composite(hdr, (0, 0))
            base = base2
        self.mat(base, st.get('face', {}), t, w, h)
        if st.get('flip'): base = base.transpose(Image.FLIP_LEFT_RIGHT)
        rot = st.get('rot', 0)
        if rot: base = base.rotate(rot, resample=Image.BICUBIC, expand=True)
        cx, by = st['x'] * W, st['y'] * H
        # bóng đổ
        if st.get('shadow', True):
            sw = int(w * .75); shd = Image.new('RGBA', (sw, 30), (0, 0, 0, 0))
            ImageDraw.Draw(shd).ellipse((0, 0, sw - 1, 29), fill=(0, 0, 0, int(80 * st.get('alpha', 1))))
            fr.alpha_composite(shd.filter(ImageFilter.GaussianBlur(6)), (int(cx - sw / 2), int(by - 15)))
        if st.get('alpha', 1) < 1:
            a = np.array(base); a[..., 3] = (a[..., 3] * st['alpha']).astype(np.uint8); base = Image.fromarray(a)
        fr.alpha_composite(base, (int(cx - base.width / 2), int(by - base.height)))
        return (cx, by - base.height, base.width, base.height)

    def mat(self, im, face, t, w, h):
        d = ImageDraw.Draw(im)
        eyes = self.rig.get('eyes', [])
        # chớp mắt mỗi ~3s, hoặc nhắm khi face.closed
        blink = ((t + hash(self.id) % 7 * .37) % 3.1) < .12 or face.get('closed')
        if eyes and blink:
            for (ex, ey, er), col in zip(eyes, self.skin):
                x, y, r = ex * w, ey * h, er * h
                d.ellipse((x - r * 1.3, y - r * 1.1, x + r * 1.3, y + r * 1.1), fill=col + (255,))
                d.arc((x - r * 1.1, y - r * .4, x + r * 1.1, y + r * .9), 200, 340, fill=(40, 25, 20, 255), width=max(2, int(r * .25)))
        m = self.rig.get('mouth')
        if m and face.get('mouth'):
            mx, my, mw = m[0] * w, m[1] * h, m[2] * w
            k = face['mouth']
            o = (.35 + .35 * abs(math.sin(t * 14))) if k == 'talk' else {'o': .9, 'shout': 1.2, 'smile': .3}.get(k, .6)
            d.ellipse((mx - mw / 2, my - mw * o * .35, mx + mw / 2, my + mw * o * .55), fill=(110, 30, 40, 255))
            d.ellipse((mx - mw / 4, my + mw * o * .1, mx + mw / 4, my + mw * o * .5), fill=(230, 110, 120, 255))
        if face.get('blush') and eyes:
            for ex, ey, er in eyes:
                x, y, r = ex * w, (ey + er * 2.2) * h, er * h * 1.2
                bl = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(bl).ellipse((x - r * 1.4, y - r * .7, x + r * 1.4, y + r * .7), fill=(255, 90, 110, 110))
                im.alpha_composite(bl.filter(ImageFilter.GaussianBlur(r * .5)))

# ------------------------------------------------------------------ hiệu ứng vẽ


def fx_ve(fr, fx, t, p, anchors):
    d = ImageDraw.Draw(fr)
    k = fx['type']
    ax = anchors.get(fx.get('on'))
    if ax:
        bx, by, bw, bh = ax; x0 = bx + fx.get('dx', 0) * bw; y0 = by + fx.get('dy', .15) * bh
    else:
        x0, y0 = fx.get('x', .5) * W, fx.get('y', .5) * H
    random.seed(int(t * 24) * 7 + len(k))
    if k == 'dust':
        for i in range(30):
            r = random.uniform(.01, .035) * H * (1 - p); px = x0 + random.uniform(-.25, .25) * W * (.4 + p); py = y0 - random.uniform(0, .1) * H
            d.ellipse((px - r, py - r, px + r, py + r), fill=(210, 180, 130, int(160 * (1 - p))))
    elif k == 'sparkle':
        for i in range(10):
            px, py = x0 + random.uniform(-.18, .18) * W, y0 + random.uniform(-.2, .1) * H; r = H * (.012 + .008 * math.sin(t * 9 + i))
            for a, b in ((0, 1), (1, 0)):
                d.polygon([(px - r * 2 * a - r * .4 * b, py - r * .4 * a - r * 2 * b), (px + r * .4 * b + r * 2 * a, py), (px + r * 2 * a + r * .4 * b, py + r * .4 * a + r * 2 * b), (px - r * .4 * b, py)], fill=(255, 240, 150, 230))
    elif k == 'coins':
        for i in range(18):
            ang = random.uniform(-2.6, -.5); v = random.uniform(.3, .7) * H
            px = x0 + math.cos(ang) * v * p * 1.5; py = y0 + math.sin(ang) * v * p + 1.2 * H * p * p
            r = H * .014; d.ellipse((px - r, py - r * .7, px + r, py + r * .7), fill=(250, 200, 60, 255), outline=(170, 120, 20, 255), width=2)
    elif k == 'tears':
        for s in (-1, 1):
            for i in range(4):
                q = (p * 3 + i / 4) % 1
                px, py = x0 + s * (.04 * H + q * .05 * H), y0 + q * .12 * H
                d.ellipse((px - 5, py - 7, px + 5, py + 7), fill=(120, 190, 255, int(230 * (1 - q))))
    elif k == 'sweat':
        q = (p * 2) % 1; px, py = x0 + .05 * H, y0 - .02 * H + q * .06 * H
        d.ellipse((px - 6, py - 9, px + 6, py + 9), fill=(160, 215, 255, 230))
    elif k == 'anger':
        r = H * .03 * (1 + .15 * math.sin(t * 20))
        for a in range(4):
            an = a * math.pi / 2 + .78
            d.line((x0 + math.cos(an) * r * .3, y0 + math.sin(an) * r * .3, x0 + math.cos(an) * r, y0 + math.sin(an) * r), fill=(230, 30, 40, 255), width=max(3, int(H * .008)))
    elif k == 'hearts':
        for i in range(6):
            q = (p * 2 + i / 6) % 1; px, py = x0 + math.sin(i * 2.1 + t * 2) * .08 * W, y0 - q * .25 * H; r = H * .018
            d.ellipse((px - r, py - r, px, py), fill=(255, 90, 130, int(255 * (1 - q)))); d.ellipse((px, py - r, px + r, py), fill=(255, 90, 130, int(255 * (1 - q))))
            d.polygon([(px - r, py - r * .4), (px + r, py - r * .4), (px, py + r)], fill=(255, 90, 130, int(255 * (1 - q))))
    elif k == 'speed':
        for i in range(14):
            y = random.uniform(.1, .9) * H; L = random.uniform(.1, .3) * W; x = random.uniform(0, W)
            d.line((x, y, x + L, y), fill=(255, 255, 255, 140), width=3)
    elif k == 'shock':
        for i, s in enumerate((-1, 0, 1)):
            d.line((x0 + s * .03 * H, y0 - .07 * H, x0 + s * .045 * H, y0 - .12 * H), fill=(30, 30, 30, 255), width=max(3, int(H * .006)))
    elif k == 'zzz':
        for i in range(3):
            q = (p * 1.5 + i / 3) % 1
            d.text((x0 + q * .06 * W, y0 - q * .15 * H), 'z', font=font(H * (.03 + .02 * q)), fill=(80, 80, 140, int(255 * (1 - q))))
    elif k == 'vignette':
        col = tuple(fx.get('color', [60, 0, 0]))
        v = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(v).rectangle((0, 0, W, H), outline=col + (150,), width=int(H * .12))
        fr.alpha_composite(v.filter(ImageFilter.GaussianBlur(H * .06)))
    elif k == 'flash':
        a = int(255 * max(0, 1 - p * 3)); fr.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, a)))
    elif k == 'text':
        chu(fr, fx['text'], fx.get('y', .12), fx.get('size', .075), p)
    elif k == 'bubble':  # bong bóng ý nghĩ có hình đạo cụ
        r = H * .12; bx, by = x0 + .08 * W, y0 - .12 * H
        d.ellipse((bx - r * 1.3, by - r, bx + r * 1.3, by + r), fill=(255, 255, 255, 235), outline=(60, 60, 60, 255), width=3)
        for i, rr in enumerate((.02, .013)):
            d.ellipse((x0 + .02 * W * (i + 1) - rr * H, y0 - .03 * H * (i + 1) - rr * H, x0 + .02 * W * (i + 1) + rr * H, y0 - .03 * H * (i + 1) + rr * H), fill=(255, 255, 255, 235), outline=(60, 60, 60, 255), width=2)
        pi = cutout(A(SPEC['props'][fx['prop']]), fx['prop']); pr = r * 1.5 / pi.height
        pim = pi.resize((int(pi.width * pr), int(pi.height * pr)))
        fr.alpha_composite(pim, (int(bx - pim.width / 2), int(by - pim.height / 2)))


def chu(fr, text, y, size, p=1., col=(255, 225, 60)):
    d = ImageDraw.Draw(fr); f = font(H * size)
    tw = d.textlength(text, font=f); x = (W - tw) / 2
    sc = 1 + .15 * max(0, 1 - p * 5)
    d.text((x, y * H), text, font=f, fill=col + (255,), stroke_width=int(H * .008), stroke_fill=(40, 20, 10, 255))

# ------------------------------------------------------------------ dựng khung


CAST = {k: NV(k, v) for k, v in SPEC['cast'].items()}


def khung(shot, t):
    p = t / shot['dur']
    cam = shot.get('cam', {})
    z = val(cam.get('zoom', 1), p); panx = val(cam.get('panx', 0), p); pany = val(cam.get('pany', 0), p)
    sh = cam.get('shake', 0)
    if isinstance(sh, list):
        sh = sh[2] if sh[0] <= t < sh[1] else 0
    sx = sh * math.sin(t * 57) * H * .015; sy = sh * math.cos(t * 43) * H * .01
    bg = nen(shot['bg']); bw, bh = bg.size
    vw, vh = bw / 1.6 / z, bh / 1.6 / z
    cx = bw / 2 + panx * bw * .18 + sx * bw / W; cy = bh / 2 + pany * bh * .18 + sy * bh / H
    box = (cx - vw / 2, cy - vh / 2, cx + vw / 2, cy + vh / 2)
    fr = bg.resize((W, H), Image.BILINEAR, box=box).convert('RGBA')
    if shot.get('tone'):
        fr = Image.blend(fr, Image.new('RGBA', (W, H), tuple(shot['tone']) + (255,)), .18)
    anchors = {}
    # đạo cụ + nhân vật theo thứ tự lớp (y nhỏ vẽ trước)
    items = []
    for a in shot.get('actors', []):
        if a.get('from', 0) <= t <= a.get('to', 999):
            items.append(('nv', a))
    for a in shot.get('props', []):
        if a.get('from', 0) <= t <= a.get('to', 999):
            items.append(('pr', a))
    items.sort(key=lambda it: it[1].get('z', val(it[1].get('y', .95), 0)))
    for kind, a in items:
        a0, a1 = a.get('from', 0), min(a.get('to', shot['dur']), shot['dur'])
        q = (t - a0) / max(1e-6, a1 - a0)
        ek = a.get('ease', 'io')
        st = {'x': val(a.get('x', .5), q, ek), 'y': val(a.get('y', .95), q, ek), 's': val(a.get('s', .6), q, ek),
              'flip': a.get('flip', False), 'rot': val(a.get('rot', 0), q), 'alpha': val(a.get('alpha', 1), q), 'face': a.get('face', {}),
              'shadow': a.get('shadow', True)}
        act = a.get('act', 'idle'); sp = a.get('speed', 1)
        # chuyển động theo hành động
        st['x'] = (st['x'] - .5 - panx * .35) * z + .5
        st['y'] = (st['y'] - .5 - pany * .35) * z + .5 + sy / H
        st['s'] *= z
        if act == 'idle':
            st['sy'] = 1 + .012 * math.sin(t * 3 * sp + hash(a.get('id')) % 5); st['nod'] = 2 * math.sin(t * 1.3 + 1)
        elif act in ('walk', 'run'):
            f = 8 if act == 'walk' else 15; amp = .012 if act == 'walk' else .03
            st['y'] -= abs(math.sin(t * f * sp)) * amp; st['rot'] += (3 if act == 'run' else 1.5) * math.sin(t * f * sp) * (-1 if st['flip'] else 1)
            st['sy'] = 1 - .03 * abs(math.cos(t * f * sp))
        elif act == 'jump':
            j = abs(math.sin(t * 6 * sp)); st['y'] -= j * .1; st['sy'] = 1 + .08 * (j - .5); st['sx'] = 1 - .05 * (j - .5)
        elif act == 'shake':
            st['x'] += .004 * math.sin(t * 70); st['sy'] = 1 + .01 * math.sin(t * 50)
        elif act == 'bounce':
            st['y'] -= abs(math.sin(t * 9 * sp)) * .025; st['nod'] = 6 * math.sin(t * 9 * sp)
        elif act == 'laugh':
            st['sy'] = 1 + .03 * math.sin(t * 22); st['nod'] = 5 * math.sin(t * 11); st['y'] -= abs(math.sin(t * 11)) * .01
        elif act == 'cry':
            st['sy'] = 1 + .015 * math.sin(t * 18); st['nod'] = -6 + 3 * math.sin(t * 9)
        elif act == 'land':
            k = max(0, 1 - q * 4); st['sx'] = 1 + .14 * k; st['sy'] = 1 - .14 * k
        elif act == 'menace':
            st['sx'] = 1 + .02 * math.sin(t * 4); st['sy'] = 1 + .03 * math.sin(t * 4); st['nod'] = 0
        elif act == 'fall':
            st['rot'] += val([0, a.get('fall_rot', 80)], min(1, q * 3), 'out')
        elif act == 'spin':
            st['rot'] += t * 720
        if 'nod' in a:
            st['nod'] = val(a['nod'], q)
        if kind == 'nv':
            anchors[a['id']] = CAST[a['id']].ve(fr, st, t)
        else:
            im = cutout(A(SPEC['props'][a['id']]), a['id'])
            r = st['s'] * H / im.height; pim = im.resize((max(1, int(im.width * r * st.get('sx', 1))), max(1, int(im.height * r * st.get('sy', 1)))), Image.BILINEAR)
            if st['flip']: pim = pim.transpose(Image.FLIP_LEFT_RIGHT)
            if st['rot']: pim = pim.rotate(st['rot'], resample=Image.BICUBIC, expand=True)
            if st['alpha'] < 1:
                aa = np.array(pim); aa[..., 3] = (aa[..., 3] * st['alpha']).astype(np.uint8); pim = Image.fromarray(aa)
            x, y = st['x'] * W - pim.width / 2, st['y'] * H - pim.height
            fr.alpha_composite(pim, (int(x), int(y))); anchors[a['id']] = (st['x'] * W, y, pim.width, pim.height)
    for fx in shot.get('fx', []):
        if fx.get('from', 0) <= t <= fx.get('to', shot['dur']):
            q = (t - fx.get('from', 0)) / max(1e-6, fx.get('to', shot['dur']) - fx.get('from', 0))
            fx_ve(fr, fx, t, q, anchors)
    # chuyển cảnh: mờ dần đầu/cuối
    fin, fout = shot.get('fade_in', 0), shot.get('fade_out', 0)
    a = 0
    if fin and t < fin: a = 1 - t / fin
    if fout and t > shot['dur'] - fout: a = (t - (shot['dur'] - fout)) / fout
    if a > 0: fr.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255 * a))))
    return fr.convert('RGB')

# ------------------------------------------------------------------ âm thanh


SR = 44100


def env(n, a=.005, r=6.):
    t = np.arange(n) / SR; e = np.exp(-t * r); k = int(a * SR); e[:k] *= np.linspace(0, 1, k) if k else 1; return e


def osc(f, d, kind='sin'):
    n = int(d * SR); t = np.arange(n) / SR
    if callable(f): ph = 2 * np.pi * np.cumsum(f(t)) / SR
    else: ph = 2 * np.pi * f * t
    if kind == 'sin': return np.sin(ph)
    if kind == 'tri': return 2 / np.pi * np.arcsin(np.sin(ph))
    if kind == 'sq': return np.sign(np.sin(ph)) * .5
    return np.sin(ph)


def noise(d, lp=None):
    x = np.random.randn(int(d * SR))
    if lp:
        k = int(SR / lp); x = np.convolve(x, np.ones(k) / k, mode='same')
    return x


def dat(x, off, n):
    o = np.zeros(n); off = int(off * SR); k = max(0, min(len(x), n - off)); o[off:off + k] = x[:k]; return o


SFX = {
    'boing': lambda: osc(lambda t: 220 + 500 * np.abs(np.sin(t * 30)) * np.exp(-t * 4), .45, 'tri') * env(int(.45 * SR), r=5),
    'thud': lambda: osc(lambda t: 90 * np.exp(-t * 8) + 40, .35) * env(int(.35 * SR), r=10) * 1.4 + noise(.35, 400) * env(int(.35 * SR), r=18) * .6,
    'whoosh': lambda: noise(.6, 1500) * np.sin(np.linspace(0, np.pi, int(.6 * SR))) * .9,
    'ting': lambda: (osc(1568, 1.0) + .6 * osc(2349, 1.0) + .3 * osc(3136, 1.0)) * env(int(1.0 * SR), r=4) * .4,
    'bell': lambda: sum(osc(f, .9) * env(int(.9 * SR), r=5) for f in (1318, 1760, 2637)) * .25,
    'bark': lambda: np.concatenate([osc(lambda t: 520 - 300 * t, .14, 'sq') * env(int(.14 * SR), r=12) * .7, np.zeros(int(.08 * SR)), osc(lambda t: 500 - 300 * t, .14, 'sq') * env(int(.14 * SR), r=12) * .7]),
    'coins': lambda: sum(dat(osc(random.uniform(2500, 4200), .25) * env(int(.25 * SR), r=14), i * .05, int(1.2 * SR)) for i in range(14)) * .25,
    'crash': lambda: noise(.7) * env(int(.7 * SR), r=6) * .7 + osc(150, .7) * env(int(.7 * SR), r=9) * .5,
    'slurp': lambda: noise(.6, 900) * (0.5 + .5 * np.sin(np.linspace(0, 30, int(.6 * SR)))) * .5,
    'gulp': lambda: osc(lambda t: 300 - 200 * t, .25) * env(int(.25 * SR), r=10) * .8,
    'pop': lambda: osc(lambda t: 600 * np.exp(-t * 20) + 200, .12) * env(int(.12 * SR), r=30),
    'drum': lambda: osc(lambda t: 70 * np.exp(-t * 6) + 45, .5) * env(int(.5 * SR), r=6) * 1.5,
    'splat': lambda: noise(.4, 600) * env(int(.4 * SR), r=9) * .9 + osc(120, .4) * env(int(.4 * SR), r=12) * .5,
    'wave': lambda: noise(2.5, 300) * np.sin(np.linspace(0, np.pi, int(2.5 * SR))) * .6,
    'pinch': lambda: np.concatenate([osc(2400, .05, 'sq') * env(int(.05 * SR), r=60), np.zeros(int(.06 * SR)), osc(2600, .05, 'sq') * env(int(.05 * SR), r=60)]) * .6,
    'sad': lambda: osc(lambda t: 400 - 150 * t, 1.2, 'tri') * env(int(1.2 * SR), r=1.5) * .4,
    'tada': lambda: sum(dat(osc(f, .6, 'tri') * env(int(.6 * SR), r=3), i * .12, int(1.2 * SR)) for i, f in enumerate((523, 659, 784, 1047))) * .35,
}

NOTE = lambda n: 440 * 2 ** ((n - 69) / 12)
MOODS = {  # (bpm, kiểu, hợp âm theo nhịp, âm sắc)
    'vui': (112, [[60, 64, 67], [65, 69, 72], [67, 71, 74], [60, 64, 67]], 'tri'),
    'trum': (80, [[45, 52, 57], [45, 52, 57], [44, 51, 56], [43, 50, 55]], 'sq'),
    'duoi': (150, [[62, 65, 69], [60, 64, 67], [58, 62, 65], [60, 64, 67]], 'tri'),
    'buon': (70, [[57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 55, 59]], 'sin'),
    'am': (84, [[60, 64, 67, 71], [57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 65]], 'sin'),
    'hook': (128, [[62, 66, 69], [64, 67, 71], [62, 66, 69], [57, 61, 64]], 'tri'),
}


def nhac(mood, d):
    bpm, chords, kind = MOODS[mood]; beat = 60 / bpm; n = int(d * SR); out = np.zeros(n + SR)
    b = 0
    while b * beat < d:
        ch = chords[(b // 4) % len(chords)]; t0 = int(b * beat * SR)
        # bass
        bs = osc(NOTE(ch[0] - 12), beat * .9, 'sin') * env(int(beat * .9 * SR), r=3) * .35
        out[t0:t0 + len(bs)] += bs[:len(out) - t0]
        # arpeggio
        for k in range(2):
            nt = ch[(b * 2 + k) % len(ch)] + (12 if mood in ('vui', 'duoi', 'hook') else 0)
            s = osc(NOTE(nt), beat * .5, kind) * env(int(beat * .5 * SR), r=8 if mood != 'buon' else 3) * (.16 if kind != 'sq' else .08)
            o = t0 + int(k * beat / 2 * SR); out[o:o + len(s)] += s[:len(out) - o]
        if mood in ('trum', 'duoi', 'hook') and b % 2 == 0:
            k = SFX['drum']() * (.5 if mood != 'trum' else .8); out[t0:t0 + len(k)] += k[:len(out) - t0]
        b += 1
    return out[:n]

# ------------------------------------------------------------------ dựng toàn bộ


def dung_doan(shots, ten, hook=False):
    """Dựng 1 chuỗi shot → mp4 (video + âm thanh)."""
    fdir = os.path.join(RA, 'kh_' + ten); os.makedirs(fdir, exist_ok=True)
    k = 0; total = sum(s['dur'] for s in shots); aud = np.zeros(int(total * SR) + SR); mus = np.zeros_like(aud); t0 = 0
    for s in shots:
        n = int(round(s['dur'] * FPS))
        for i in range(n):
            khung(s, i / FPS).save(os.path.join(fdir, f'{k:06d}.jpg'), quality=96); k += 1
        for name, tt in s.get('sfx', []):
            x = SFX[name]() * .8; o = int((t0 + tt) * SR); aud[o:o + len(x)] += x[:len(aud) - o]
        if s.get('music'):
            m = nhac(s['music'], s['dur']); o = int(t0 * SR); mus[o:o + len(m)] += m[:len(mus) - o]
        t0 += s['dur']
    # nhạc nhỏ hơn tiếng động; chuẩn hoá
    mix = aud + mus * .55
    mix = mix / max(1e-6, np.abs(mix).max()) * .85
    wp = os.path.join(RA, ten + '.wav')
    with wave.open(wp, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix[:int(total * SR)] * 32767).astype(np.int16).tobytes())
    out = os.path.join(RA, ten + '.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(fdir, '%06d.jpg'), '-i', wp, '-c:v', 'libx264', '-preset', 'medium', '-crf', '17',
                    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-af', 'loudnorm=I=-14:TP=-1.5', '-shortest', out], check=True)
    subprocess.run(['rm', '-rf', fdir])
    return out


shots = SPEC['shots']
# HOOK: lấy các khoảnh khắc đỉnh (shot index, t bắt đầu, dài) – dựng lại đúng đoạn đó
hook_shots = []
for idx, ts, d in SPEC.get('hook', []):
    s = dict(shots[idx]); s = json.loads(json.dumps(s))
    s['dur'] = d; s['_t0'] = ts
    s['sfx'] = [x for x in s.get('sfx', []) if ts <= x[1] < ts + d]; s['sfx'] = [[a, b - ts] for a, b in s['sfx']]
    s['music'] = 'hook'; s['fade_in'] = 0; s['fade_out'] = 0
    hook_shots.append(s)
# dịch thời gian cho hook (khung bắt đầu từ ts)
_khung = khung


def khung(shot, t):  # noqa: F811
    return _khung(shot, t + shot.get('_t0', 0))


if hook_shots:
    hook_shots[-1].setdefault('fx', []).append({'type': 'text', 'text': SPEC.get('hook_text', ''), 'y': .08, 'size': .07})
    hook_shots.append({'dur': 1.6, 'bg': SPEC.get('logo_bg', shots[0]['bg']), 'music': None, 'sfx': [['tada', 0]], 'fade_out': .3,
                       'fx': [{'type': 'text', 'text': 'GaNuNa', 'y': .38, 'size': .16}], 'tone': [255, 200, 120]})
phan = SPEC.get('only')
for i, x in enumerate(sys.argv):
    if x == '--phan': phan = [int(sys.argv[i + 1])]
import re
BO_EMOJI = lambda x: re.sub(r'[^\w\s.,!?…–\-/()%]', '', x).strip()
ket = []
if not phan or 0 in phan:
    ket.append(dung_doan(hook_shots + shots, 'tap_16x9'))
    print('XONG tap', ket[-1])
# Bản 90s 9:16: mỗi phần = khoảng shot, có hook 3s
for i, pt in enumerate(SPEC.get('parts', []), 1):
    if phan and i not in phan: continue
    a, b = pt['shots']
    seg = [json.loads(json.dumps(s)) for s in shots[a:b + 1]]
    hs, ht, hd = pt['hook']; h = json.loads(json.dumps(shots[hs])); h['dur'] = hd; h['_t0'] = ht
    h['sfx'] = [[x, y - ht] for x, y in h.get('sfx', []) if ht <= y < ht + hd]
    v = dung_doan([h] + seg, f'phan{i}_16x9')
    out = os.path.join(RA, f'phan{i}_9x16.mp4')
    cap = BO_EMOJI(pt.get('caption', SPEC.get('caption_916', '')))
    tag = BO_EMOJI(f"Phần {i}/{len(SPEC['parts'])} – {SPEC['title']}")
    vf = (f"scale=1080:-2,pad=1080:1920:0:(1920-ih)/2:black,"
          f"drawtext=fontfile='{FONT}':text='{cap}':fontcolor=white:fontsize=64:borderw=4:bordercolor=black:x=(w-tw)/2:y=330,"
          f"drawtext=fontfile='{FONT}':text='{tag}':fontcolor=0xFFE03C:fontsize=46:borderw=3:bordercolor=black:x=(w-tw)/2:y=1500,"
          f"drawtext=fontfile='{FONT}':text='GaNuNa':fontcolor=white:fontsize=56:borderw=3:bordercolor=black:x=(w-tw)/2:y=1620")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', v, '-vf', vf, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'copy', out], check=True)
    os.remove(v); ket.append(out); print('XONG', out)
json.dump(ket, open(os.path.join(RA, 'ket_qua.json'), 'w'))
