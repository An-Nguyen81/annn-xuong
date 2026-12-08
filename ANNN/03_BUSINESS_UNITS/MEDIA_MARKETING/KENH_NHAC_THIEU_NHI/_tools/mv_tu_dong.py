#!/usr/bin/env python3
"""MV tu dong cho kenh Ga Nu Na (Ga Nu Na Town) – KHONG can AI, chay mien phi tren GitHub Actions.

Dau vao: thu muc bai (song.md, song_en.json/song_vi.json, audio/*_EN_*.mp3 / *_VI_*.mp3,
phu-de-en.srt / phu-de-vi.srt, storyboard.md).
Dau ra (cung thu muc bai):
  <MA>_MV_EN.mp4, <MA>_MV_VI.mp4   video 16:9 1920x1080 (4 linh vat nhay theo nhip + karaoke)
  <MA>_SHORT_EN.mp4                 Shorts 9:16 1080x1920, ~45s doan chorus
  <MA>_THUMB_16x9.jpg, <MA>_COVER_9x16.jpg
  youtube.json (neu chua co)

Dung: python mv_tu_dong.py <thu_muc_bai> [--thu 12]   (--thu N: chi dung N giay dau de kiem tra)
"""
import json, math, os, random, re, subprocess, sys
from glob import glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FPS = 24
FONTS = ["/usr/share/fonts/truetype/noto/NotoSans-Black.ttf", "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
FONT_PATH = next((f for f in FONTS if os.path.exists(f)), None)


def font(sz):
    return ImageFont.truetype(FONT_PATH, int(sz)) if FONT_PATH else ImageFont.load_default()


def hexc(h, a=255):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def mix(c1, c2, t):
    return tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(len(c1)))

# ---------------------------------------------------------------- doc du lieu bai

def tg(s):
    h, m, rest = s.strip().split(':')
    sec, ms = rest.split(',')
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000


def doc_srt(p):
    if not os.path.exists(p):
        return []
    out = []
    for blk in re.split(r'\n\s*\n', open(p, encoding='utf-8').read().strip()):
        ln = [x for x in blk.strip().splitlines() if x.strip()]
        if len(ln) >= 3 and '-->' in ln[1]:
            a, b = ln[1].split('-->')
            out.append((tg(a), tg(b), ' '.join(ln[2:])))
    return out


def doc_canh(p, dur):
    canh = []
    if os.path.exists(p):
        txt = open(p, encoding='utf-8').read()
        for m in re.finditer(r'^## Cảnh\s*\d+\s*·\s*(\d+):(\d+)\s*[–-]\s*(\d+):(\d+)\s*·\s*(.+?)$(.*?)(?=^## |\Z)', txt, re.M | re.S):
            a = int(m[1]) * 60 + int(m[2]); b = int(m[3]) * 60 + int(m[4]); body = m[6].lower()
            nv = [k for k, w in (('tini', 'chick'), ('bobo', 'elephant'), ('may', 'sheep'), ('bip', 'robot')) if w in body]
            mau = (re.search(r'màu:\s*(.+)', body) or [None, ''])[1]
            canh.append(dict(a=a, b=b, ten=m[5].strip(), nv=nv, mau=mau))
    if not canh:
        canh = [dict(a=0, b=dur, ten='', nv=[], mau='')]
    canh[-1]['b'] = max(canh[-1]['b'], dur)
    return canh

# ---------------------------------------------------------------- ve linh vat (sprite, ve 2x roi thu nho -> min)

def _eye(d, x, y, r, mo):
    if mo:
        d.ellipse((x - r * .7, y - r, x + r * .7, y + r), fill=(25, 25, 35))
        d.ellipse((x - r * .1, y - r * .6, x + r * .35, y - r * .15), fill='white')
    else:
        d.arc((x - r * .8, y - r * .5, x + r * .8, y + r * .5), 200, 340, fill=(25, 25, 35), width=int(r * .35))


def _cheek(d, x, y, r):
    d.ellipse((x - r, y - r * .6, x + r, y + r * .6), fill=(255, 140, 170, 170))


def ve_nv(ten, mo=True):
    S = 600
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    vien = (60, 50, 70)
    if ten == 'tini':
        y = hexc('#FFD23A')
        d.ellipse((220, 500, 290, 545), fill=hexc('#FF9B2E')); d.ellipse((310, 500, 380, 545), fill=hexc('#FF9B2E'))
        d.ellipse((110, 130, 490, 520), fill=y, outline=vien, width=8)
        d.ellipse((240, 70, 300, 150), fill=y); d.ellipse((285, 85, 335, 150), fill=y)
        d.ellipse((70, 300, 160, 400), fill=y, outline=vien, width=6)  # canh trai
        d.ellipse((420, 300, 520, 400), fill=hexc('#E83B3B'), outline=vien, width=8)  # trong lac
        d.ellipse((445, 325, 495, 375), fill=hexc('#FFE08A'))
        for k in range(6):
            a = k * math.pi / 3; d.ellipse((470 + 48 * math.cos(a) - 9, 350 + 48 * math.sin(a) - 9, 470 + 48 * math.cos(a) + 9, 350 + 48 * math.sin(a) + 9), fill=hexc('#C0C0C0'))
        _eye(d, 245, 270, 30, mo); _eye(d, 355, 270, 30, mo)
        d.polygon([(275, 315), (325, 315), (300, 350)], fill=hexc('#FF9B2E'), outline=vien)
        _cheek(d, 200, 330, 32); _cheek(d, 400, 330, 32)
    elif ten == 'bobo':
        b = hexc('#6BB8FF')
        d.ellipse((30, 150, 230, 380), fill=b, outline=vien, width=8); d.ellipse((70, 200, 190, 340), fill=hexc('#FFB3CF'))
        d.ellipse((370, 150, 570, 380), fill=b, outline=vien, width=8); d.ellipse((410, 200, 530, 340), fill=hexc('#FFB3CF'))
        d.rounded_rectangle((180, 380, 420, 560), 60, fill=b, outline=vien, width=8)
        d.ellipse((140, 110, 460, 430), fill=b, outline=vien, width=8)
        d.rounded_rectangle((270, 340, 330, 470), 30, fill=b, outline=vien, width=8)
        d.polygon([(255, 460), (345, 460), (360, 510), (240, 510)], fill=hexc('#FFD23A'), outline=vien)  # kèn
        _eye(d, 245, 260, 28, mo); _eye(d, 355, 260, 28, mo)
        _cheek(d, 205, 330, 28); _cheek(d, 395, 330, 28)
    elif ten == 'may':
        w = hexc('#FFF6E6')
        for cx, cy in ((180, 300), (300, 230), (420, 300), (190, 420), (300, 460), (410, 420), (300, 340)):
            d.ellipse((cx - 110, cy - 100, cx + 110, cy + 100), fill=w, outline=vien, width=6)
        for cx, cy in ((180, 300), (300, 230), (420, 300), (190, 420), (300, 460), (410, 420)):
            d.ellipse((cx - 100, cy - 90, cx + 100, cy + 90), fill=w)
        d.ellipse((200, 230, 400, 430), fill=hexc('#FF9EC7'), outline=vien, width=8)
        d.ellipse((180, 250, 230, 300), fill=hexc('#FF9EC7')); d.ellipse((370, 250, 420, 300), fill=hexc('#FF9EC7'))
        d.ellipse((380, 420, 500, 540), fill=hexc('#FF6FA8'), outline=vien, width=6)  # ukulele
        d.rectangle((430, 360, 450, 440), fill=hexc('#B5651D'))
        _eye(d, 260, 320, 24, mo); _eye(d, 340, 320, 24, mo)
        d.arc((275, 350, 325, 390), 20, 160, fill=vien, width=6)
    else:  # bip
        m = hexc('#7CF5D2')
        d.line((300, 60, 300, 140), fill=vien, width=10); d.ellipse((270, 30, 330, 90), fill=hexc('#FF5A5A'), outline=vien, width=6)
        d.rounded_rectangle((130, 130, 470, 400), 50, fill=m, outline=vien, width=8)
        d.rounded_rectangle((170, 400, 430, 560), 40, fill=hexc('#C9D3DC'), outline=vien, width=8)
        for k, c in enumerate(('#FF5A5A', '#FFD23A', '#6BB8FF', '#7CF5D2', '#FF9EC7')):
            d.rectangle((190 + k * 46, 430, 225 + k * 46, 530), fill=hexc(c), outline=vien, width=3)
        d.rounded_rectangle((170, 190, 430, 340), 40, fill=(30, 45, 60))
        if mo:
            d.ellipse((215, 225, 275, 300), fill=hexc('#7CF5D2')); d.ellipse((325, 225, 385, 300), fill=hexc('#7CF5D2'))
        else:
            d.line((215, 265, 275, 265), fill=hexc('#7CF5D2'), width=10); d.line((325, 265, 385, 265), fill=hexc('#7CF5D2'), width=10)
        _cheek(d, 160, 330, 24); _cheek(d, 440, 330, 24)
    return im.resize((S // 2, S // 2), Image.LANCZOS)

# ---------------------------------------------------------------- nen tung canh

BANG_MAU = {
    'vàng': ('#FFE9A8', '#FFF7DD'), 'xanh': ('#9FD8FF', '#E3F4FF'), 'hồng': ('#FFC2DD', '#FFEFF6'),
    'tím': ('#D3C2FF', '#F2EDFF'), 'cam': ('#FFC99A', '#FFF0E0'), 'pastel': ('#B9E8FF', '#FFF0F8')}
VONG = [('#9FD8FF', '#E3F4FF'), ('#FFD6E8', '#FFF4F9'), ('#C8F5D9', '#F0FFF5'), ('#FFE9A8', '#FFF9E6'), ('#D3C2FF', '#F4EFFF')]


def ve_nen(W, H, canh, i, mua):
    c1, c2 = next((v for k, v in BANG_MAU.items() if k in canh['mau']), VONG[i % len(VONG)])
    top, bot = hexc(c1), hexc(c2)
    if mua:
        top = mix(top, (150, 170, 200, 255), .25)
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        d.line((0, y, W, y), fill=mix(top, bot, y / H))
    rnd = random.Random(i)
    for k in range(3):  # doi
        cx = rnd.randint(0, W); r = rnd.randint(int(W * .3), int(W * .55))
        d.ellipse((cx - r, H * .62 - r * .25, cx + r, H * .62 + r * .9), fill=hexc(['#8ED98B', '#7CCB7A', '#A6E39B'][k]))
    d.rectangle((0, H * .78, W, H), fill=hexc('#7CCB7A'))
    for k in range(3 if mua else 0):  # vung nuoc
        cx = W * (.2 + .3 * k); d.ellipse((cx - W * .1, H * .83, cx + W * .1, H * .9), fill=hexc('#7FC3F0'))
        d.ellipse((cx - W * .07, H * .845, cx + W * .02, H * .86), fill=hexc('#CDEBFF'))
    if not mua:
        d.ellipse((W * .82, H * .06, W * .82 + H * .16, H * .22), fill=hexc('#FFD94A'))
    for k in range(6):  # hoa nho
        x = rnd.randint(0, W); y = int(H * (.8 + rnd.random() * .15)); r = H * .012
        d.ellipse((x - r, y - r, x + r, y + r), fill=hexc(rnd.choice(['#FF9EC7', '#FFD23A', '#FFFFFF'])))
    return im


def may_sprite(w):
    im = Image.new('RGBA', (int(w), int(w * .5)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for cx, cy, r in ((.3, .6, .25), (.55, .45, .3), (.75, .62, .22)):
        d.ellipse((w * (cx - r), w * .5 * cy - w * r * .8, w * (cx + r), w * .5 * cy + w * r * .8), fill=(255, 255, 255, 230))
    return im

# ---------------------------------------------------------------- chu (karaoke)

def chu_vien(d, xy, txt, f, mau, vien=(40, 40, 60), w=4):
    d.text(xy, txt, font=f, fill=mau, stroke_width=w, stroke_fill=vien)


def ve_karaoke(im, ln, t, W, H, s):
    """ln = (t0, t1, text, words[{w,t0,t1}]) -> to mau tung chu dung luc chu do duoc hat."""
    if not ln:
        return
    f = font(46 * s)
    d0 = ImageDraw.Draw(im)
    words = ln[3] or [{'w': w, 't0': ln[0] + (ln[1] - ln[0]) * i / max(1, len(ln[2].split())), 't1': 0} for i, w in enumerate(ln[2].split())]
    rows, cur = [], []
    for w in words:
        thu = ' '.join(x['w'] for x in cur + [w])
        if d0.textlength(thu, font=f) > W * .86 and cur:
            rows.append(cur); cur = [w]
        else:
            cur.append(w)
    rows.append(cur)
    lh = 60 * s; bh = lh * len(rows) + 30 * s
    y0 = H - bh - 24 * s
    band = Image.new('RGBA', (W, int(bh)), (0, 0, 0, 0))
    ImageDraw.Draw(band).rounded_rectangle((W * .05, 0, W * .95, bh), int(28 * s), fill=(255, 255, 255, 190))
    im.alpha_composite(band, (0, int(y0)))
    d = ImageDraw.Draw(im)
    sp_w = d.textlength(' ', font=f)
    for k, r in enumerate(rows):
        tw = d.textlength(' '.join(x['w'] for x in r), font=f); x = (W - tw) / 2; y = y0 + 15 * s + k * lh
        for w in r:
            da = t >= w['t0']
            chu_vien(d, (x, y), w['w'], f, hexc('#FF7A00') if da else (255, 255, 255), vien=(255, 255, 255) if da else (40, 40, 60), w=int(4 * s))
            x += d.textlength(w['w'], font=f) + sp_w


def doc_loi(bai, lang, srt):
    """Uu tien loi da canh theo nhac that (canh_<lang>.json tu can_loi.py), khong co thi dung SRT."""
    p = os.path.join(bai, f'canh_{lang}.json')
    if os.path.exists(p):
        j = json.load(open(p, encoding='utf-8'))
        return [(l['t0'], max(l['t1'] + .4, l['t0'] + 1), l['text'], l['words']) for l in j['lines']]
    return [(a, b, txt, []) for a, b, txt in doc_srt(srt)]


SO = {'một': 1, 'one': 1, 'hai': 2, 'two': 2, 'ba': 3, 'three': 3, 'bốn': 4, 'four': 4, 'năm': 5, 'five': 5,
      'sáu': 6, 'six': 6, 'bảy': 7, 'seven': 7, 'tám': 8, 'eight': 8, 'chín': 9, 'nine': 9, 'mười': 10, 'ten': 10}
TEN_NV = {'tini': r'\bga na\b', 'bobo': r'\bbobo\b', 'may': r'\bMây\b|\bMay\b(?! I)', 'bip': r'b[ií]p|robo'}


def y_dong(text):
    """Doc 1 dong loi -> nhan vat duoc nhac, con so, dao cu."""
    tl = text.lower()
    nv = [k for k, rx in TEN_NV.items() if re.search(rx, text if k == 'may' else tl)]
    so = next((v for w, v in SO.items() if re.search(r'(^|\W)' + w + r'(\W|$)', tl)), None)
    if so is None:
        m = re.search(r'\b(\d{1,2})\b', tl); so = int(m.group(1)) if m else None
    dc = {k for k, rx in (('cauvong', r'cầu vồng|rainbow'), ('nang', r'nắng|mặt trời|\bsun'), ('o', r'\bô\b|\bdù\b|umbrella'),
                          ('votay', r'vỗ tay|clap'), ('nhay', r'nhảy|jump|hop|bounce'), ('ngu', r'ngủ|sleep|good ?night'),
                          ('sao', r'ngôi sao|\bstar'), ('tim', r'yêu|thương|love|hug|ôm')) if re.search(rx, tl)}
    return nv, so, dc


# ---------------------------------------------------------------- dung video

def dung(bai, lang, audio, srt, out, W, H, t0=0.0, t1=None, ten_bai='', dang_ky='', thu=None):
    song = json.load(open(os.path.join(bai, f'song_{lang}.json'), encoding='utf-8')) if os.path.exists(os.path.join(bai, f'song_{lang}.json')) else {}
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', audio]).decode())
    t1 = min(t1 or dur, dur)
    if thu:
        t1 = min(t1, t0 + thu)
    bpm = float(song.get('bpm') or 110)
    mua = bool(re.search(r'mưa|rain|puddle', json.dumps(song, ensure_ascii=False), re.I))
    canh = doc_canh(os.path.join(bai, 'storyboard.md'), dur)
    subs = doc_loi(bai, lang, srt)
    s = min(W, H) / 720
    doc = H > W
    nen = {}
    sp = {k: (ve_nv(k, True), ve_nv(k, False)) for k in ('tini', 'bobo', 'may', 'bip')}
    cloud = may_sprite(W * .22)
    rnd = random.Random(7)
    giot = [(rnd.random() * W, rnd.random() * H, .6 + rnd.random() * .8) for _ in range(110 if mua else 0)]
    notes = [(rnd.random() * W, rnd.random(), rnd.choice(['♪', '♫'])) for _ in range(10)]
    fbig = font(84 * s); fsm = font(30 * s); fnote = font(54 * s)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-ss', str(t0), '-t', str(t1 - t0), '-i', audio,
           '-vf', f'scale={1920 if not doc else 1080}:{1080 if not doc else 1920}:flags=lanczos',
           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
           '-c:a', 'aac', '-b:a', '192k', '-af', f'afade=t=out:st={max(0, t1 - t0 - 1.5)}:d=1.5', '-shortest', '-movflags', '+faststart', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int((t1 - t0) * FPS)
    beat = 60 / bpm
    for fi in range(n):
        t = t0 + fi / FPS
        ci = next((k for k, c in enumerate(canh) if c['a'] <= t < c['b']), len(canh) - 1)
        if ci not in nen:
            nen = {ci: ve_nen(W, H, canh[ci], ci, mua)}
        fr = nen[ci].copy(); d = ImageDraw.Draw(fr)
        # may troi
        for k in range(3):
            x = (W * (k * .4) + t * W * .02 * (1 + k * .3)) % (W + cloud.width) - cloud.width
            fr.alpha_composite(cloud, (int(x), int(H * (.05 + .08 * k))))
        # not nhac bay
        for x, ph, ch in notes:
            yy = H * (1 - ((t * .08 + ph) % 1)); d.text((x, yy), ch, font=fnote, fill=(255, 255, 255, 200))
        # nhan vat
        sub = next((x for x in subs if x[0] <= t < x[1]), None)
        nv_dong, so, dc = y_dong(sub[2]) if sub else ([], None, set())
        sec = (canh[ci]['ten'] or '').lower()
        nv = canh[ci]['nv'] or ['tini', 'bobo', 'may', 'bip']
        if 'chorus' in sec or 'điệp' in sec:
            nv = ['tini', 'bobo', 'may', 'bip']
        if nv_dong:  # dong loi nhac ten ai -> nguoi do len giua, to hon
            nv = nv_dong + [x for x in ['tini', 'bobo', 'may', 'bip'] if x not in nv_dong][:max(0, 3 - len(nv_dong))]
        if t < 5 and 'tini' not in nv:
            nv = ['tini'] + nv
        nv = nv[:4]
        # dao cu theo loi
        if 'cauvong' in dc or 'nang' in dc:
            cx0, cy0, R = W * .5, H * .62, W * .42
            for k, c in enumerate(('#FF5A5A', '#FF9B2E', '#FFD23A', '#7CCB7A', '#6BB8FF', '#9B7BFF')):
                r = R - k * 14 * s
                d.arc((cx0 - r, cy0 - r, cx0 + r, cy0 + r), 180, 360, fill=hexc(c, 200), width=int(14 * s))
        if 'nang' in dc:
            sr = H * .09; d.ellipse((W * .84 - sr, H * .14 - sr, W * .84 + sr, H * .14 + sr), fill=hexc('#FFD94A'))
        if 'ngu' in dc:
            fr.alpha_composite(Image.new('RGBA', (W, H), (20, 30, 80, 90))); d = ImageDraw.Draw(fr)
        if so:  # con so lon nhun nhay + dung so ngoi sao
            fs = font(200 * s * (1 + .08 * abs(math.sin(t * 6))))
            chu_vien(d, (W * .5, H * (.22 if not doc else .3)), str(so), fs, hexc('#FF5A8A'), vien=(255, 255, 255), w=int(10 * s))
            for k in range(min(so, 10)):
                xx = W * (.5 + (k - (min(so, 10) - 1) / 2) * .07); yy = H * (.42 if not doc else .45)
                d.regular_polygon((xx, yy, 18 * s), 5, rotation=t * 90, fill=hexc('#FFD23A'))
        if dc & {'votay', 'sao', 'tim'} or 'chorus' in sec:
            rr = random.Random(int(t * 4))
            for k in range(14):
                xx, yy = rr.random() * W, rr.random() * H * .6
                if 'tim' in dc:
                    d.text((xx, yy), '♥', font=fnote, fill=hexc('#FF5A8A', 220))
                else:
                    d.regular_polygon((xx, yy, 10 * s), 4, rotation=45, fill=hexc(rr.choice(['#FFD23A', '#FF9EC7', '#7CF5D2', '#FFFFFF']), 230))
        if doc and len(nv) > 2:
            size = W * .44
            nhay_cao = 1.8 if 'nhay' in dc else 1
            cho = [(W * (.27 if k % 2 == 0 else .73), H * (.56 if k < 2 else .8)) for k in range(len(nv))]
        else:
            size = (min(H * .42, W * .8 / len(nv)) if doc else H * .46) * (1.25 if len(nv) == 1 else 1)
            nhay_cao = 1.8 if 'nhay' in dc else 1
            cho = [(W * (k + 1) / (len(nv) + 1), H * (.72 if doc else .86) - (60 * s if not doc else 0)) for k in range(len(nv))]
        bong = Image.new('RGBA', (W, H), (0, 0, 0, 0)); db = ImageDraw.Draw(bong)
        ve = []
        for k, ten in enumerate(nv):
            ph = (t / beat + k * .5)
            nhay = abs(math.sin(math.pi * ph))
            sy = 1 + .08 * (nhay - .5); sx = 1 - .06 * (nhay - .5)
            mo = not (int(t * 10 + k * 7) % 37 == 0)
            img = sp[ten][0 if mo else 1]
            to = 1.25 if (nv_dong and ten in nv_dong) else 1  # nhan vat dang duoc hat to hon
            w = int(size * sx * to); h = int(size * sy * to)
            img = img.resize((w, h), Image.BILINEAR)
            if (int(t / (beat * 8)) + k) % 2:
                img = img.transpose(Image.FLIP_LEFT_RIGHT)
            cx = cho[k][0] + math.sin(t * 1.3 + k) * W * .015
            base = cho[k][1]
            y = base - h - nhay * H * (.04 if doc else .06) * nhay_cao
            db.ellipse((cx - w * .28, base - 10 * s, cx + w * .28, base + 10 * s), fill=(0, 0, 0, 45))
            ve.append((img, cx, y, w, base, nhay))
        fr.alpha_composite(bong); d = ImageDraw.Draw(fr)
        for img, cx, y, w, base, nhay in ve:
            fr.alpha_composite(img, (int(cx - w / 2), int(y)))
            if 'o' in dc:
                d.pieslice((cx - w * .45, y - w * .35, cx + w * .45, y + w * .25), 180, 360, fill=hexc('#FF5A5A'), outline=(40, 30, 40), width=int(4 * s))
                d.line((cx, y - w * .05, cx, y + w * .3), fill=(40, 30, 40), width=int(5 * s))
            if mua and nhay < .15:
                for j in range(5):
                    a = math.pi * (j + 1) / 6; r = 30 * s
                    d.ellipse((cx + math.cos(a) * r * 2 - 6 * s, base - math.sin(a) * r - 6 * s, cx + math.cos(a) * r * 2 + 6 * s, base - math.sin(a) * r + 6 * s), fill=hexc('#BFE6FF'))
        # mua
        for x, y, v in giot:
            yy = (y + t * H * v) % H; xx = (x - t * 40) % W
            d.line((xx, yy, xx - 6 * s, yy + 22 * s), fill=(220, 235, 255, 170), width=max(2, int(2 * s)))
        # MAY QUAY (kieu Cocomelon): moi cau hat doi khung toan -> trung -> can nguoi dang hat, chuyen muot 0.5s
        if sub and ve:
            k = subs.index(sub)
            shot = ('rong', 'trung', 'can')[k % 3] if 'chorus' not in sec else ('rong', 'trung')[k % 2]
            z1 = {'rong': 1.0, 'trung': 1.22, 'can': 1.5}[shot]
            j = next((q for q, tn in enumerate(nv) if nv_dong and tn == nv_dong[0]), k % len(ve))
            img_, cx_, y_, w_, base_, _ = ve[min(j, len(ve) - 1)]
            tx, ty = (W / 2, H / 2) if shot == 'rong' else (cx_, (y_ + base_) / 2)
            e = min(1, (t - sub[0]) / .5); e = e * e * (3 - 2 * e)
            pz = getattr(dung, '_cam', (1.0, W / 2, H / 2))
            z = pz[0] + (z1 - pz[0]) * e; ccx = pz[1] + (tx - pz[1]) * e; ccy = pz[2] + (ty - pz[2]) * e
            if e >= 1:
                dung._cam = (z1, tx, ty)
            if z > 1.01:
                cw, ch = W / z, H / z
                x0 = min(max(0, ccx - cw / 2), W - cw); y0 = min(max(0, ccy - ch / 2), H - ch)
                fr = fr.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BILINEAR)
                d = ImageDraw.Draw(fr)
        # logo kenh
        chu_vien(d, (24 * s, 18 * s), 'Ga Nu Na', fsm, hexc('#FFD23A'), w=int(3 * s))
        # tieu de dau bai
        if t - t0 < 4 and ten_bai:
            b = 1 + .06 * math.sin(t * 6)
            ft = font(84 * s * b * (.75 if doc else 1))
            rows = wrap(d, ten_bai, ft, W * .9)
            for k, r in enumerate(rows):
                tw = d.textlength(r, font=ft)
                chu_vien(d, ((W - tw) / 2, H * (.12 if doc else .18) + k * 115 * s), r, ft, hexc('#FFD23A'), w=int(6 * s))
        # loi moi dang ky cuoi
        if t1 - t < 6 and dang_ky:
            ft = font(70 * s)
            for k, r in enumerate(wrap(d, dang_ky, ft, W * .9)):
                tw = d.textlength(r, font=ft)
                chu_vien(d, ((W - tw) / 2, H * .2 + k * 90 * s), r, ft, hexc('#FF5A8A'), vien=(255, 255, 255), w=int(6 * s))
        # karaoke
        if sub:
            ve_karaoke(fr, sub, t, W, H, s)
        p.stdin.write(fr.convert('RGB').tobytes())
    p.stdin.close(); p.wait()
    if p.returncode:
        raise SystemExit(f'ffmpeg loi {out}')


def wrap(d, txt, f, maxw):
    rows, cur = [], ''
    for w in txt.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) > maxw and cur:
            rows.append(cur); cur = w
        else:
            cur = t
    return rows + [cur]


def anh_bia(bai, ma, tieu_de):
    for W, H, ten in ((1280, 720, f'{ma}_THUMB_16x9.jpg'), (1080, 1920, f'{ma}_COVER_9x16.jpg')):
        im = ve_nen(W, H, dict(mau='xanh'), 0, True); d = ImageDraw.Draw(im)
        s = min(W, H) / 720
        nv = ['tini', 'bobo', 'may', 'bip']
        for k, t in enumerate(nv):
            sz = int(H * (.36 if W > H else .2) * (1.35 if t == 'tini' else 1))
            img = ve_nv(t).resize((sz, sz), Image.LANCZOS)
            order = [1, 0, 2, 3][k]
            cx = W * (order + 1) / 5
            im.alpha_composite(img, (int(cx - sz / 2), int(H * (.9 if W > H else .75) - sz)))
        f = font(110 * s if W > H else 120 * s)
        for k, r in enumerate(wrap(d, tieu_de.upper(), f, W * .92)[:3]):
            tw = d.textlength(r, font=f)
            chu_vien(d, ((W - tw) / 2, H * (.06 if W > H else .1) + k * 125 * s), r, f, hexc('#FFD23A'), w=int(8 * s))
        chu_vien(d, (24 * s, H - 70 * s), 'Ga Nu Na', font(44 * s), (255, 255, 255), w=int(4 * s))
        im.convert('RGB').save(os.path.join(bai, ten), quality=92)


def main():
    bai = sys.argv[1].rstrip('/')
    thu = int(sys.argv[sys.argv.index('--thu') + 1]) if '--thu' in sys.argv else None
    ma = os.path.basename(bai)
    h1 = open(os.path.join(bai, 'song.md'), encoding='utf-8').readline().lstrip('# ').strip()
    phan = h1.split('–', 1)[-1].strip()
    en, vi = (phan.split('/', 1) + [phan])[:2]
    en, vi = en.strip(), vi.strip()
    ra = []
    for lang, ten in (('en', en), ('vi', vi)):
        a = sorted(glob(os.path.join(bai, 'audio', f'*_{lang.upper()}_*.mp3')))
        if not a:
            continue
        ghi_srt(bai, lang)
        out = os.path.join(bai, f'{ma}_MV_{lang.upper()}.mp4')
        dk = 'Subscribe to Ga Nu Na! 🔔' if lang == 'en' else 'Đăng ký kênh Ga Nu Na nhé!'
        dung(bai, lang, a[0], os.path.join(bai, f'phu-de-{lang}.srt'), out, 1280, 720, ten_bai=ten, dang_ky=dk.replace(' 🔔', ''), thu=thu)
        ra.append(out); print('OK', out, flush=True)
        if True:  # moi ngon ngu 1 Shorts (EN + VI) -> nhieu cua vao kenh hon
            canh = doc_canh(os.path.join(bai, 'storyboard.md'), 9999)
            c = next((c for c in canh if 'chorus' in c['ten'].lower()), canh[0])
            so = os.path.join(bai, f'{ma}_SHORT_{lang.upper()}.mp4')
            dung(bai, lang, a[0], os.path.join(bai, f'phu-de-{lang}.srt'), so, 720, 1280, t0=c['a'], t1=c['a'] + 45,
                 ten_bai=ten, dang_ky=dk.replace(' 🔔', ''), thu=min(thu, 8) if thu else None)
            ra.append(so); print('OK', so, flush=True)
    anh_bia(bai, ma, en)
    yj = os.path.join(bai, 'youtube.json')
    if not os.path.exists(yj):
        json.dump(tao_youtube_json(bai, ma, en, vi, ra), open(yj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('Xong:', ra)


def ghi_srt(bai, lang):
    p = os.path.join(bai, f'canh_{lang}.json')
    if not os.path.exists(p):
        return
    def ts(x):
        ms = int(round(x * 1000)); return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'
    L = json.load(open(p, encoding='utf-8'))['lines']
    with open(os.path.join(bai, f'phu-de-{lang}.srt'), 'w', encoding='utf-8') as f:
        for i, l in enumerate(L, 1):
            f.write(f"{i}\n{ts(l['t0'])} --> {ts(max(l['t1'] + .4, l['t0'] + 1))}\n{l['text']}\n\n")


def tao_youtube_json(bai, ma, en, vi, files):
    from datetime import datetime, timedelta, timezone
    ngay = datetime.now(timezone.utc).date() + timedelta(days=1)
    tags_en = ['kids songs', 'nursery rhymes', 'children songs', 'songs for kids', 'toddler songs', 'preschool songs', 'learning songs',
               'sing along', 'kids music', 'baby songs', 'Ga Nu Na', 'Ga Nu Na Town', 'cartoon for kids', 'dance song for kids', 'counting song']
    tags_vi = ['nhạc thiếu nhi', 'bài hát thiếu nhi', 'ca nhạc thiếu nhi', 'nhạc cho bé', 'bé học hát', 'hoạt hình ca nhạc', 'Ga Nu Na', 'Ga Nu Na Town',
               'thiếu nhi vui nhộn', 'bé nhảy múa', 'nhạc thiếu nhi mới', 'kids songs', 'nursery rhymes', 'nhạc mầm non', 'bé học đếm']
    out = []
    for f in files:
        b = os.path.basename(f); lang = 'vi' if '_VI' in b else 'en'; short = 'SHORT' in b
        t = (en if lang == 'en' else vi)
        title = (f'{t} #Shorts | Ga Nu Na' if short else f'{t} | Kids Songs & Nursery Rhymes | Ga Nu Na') if lang == 'en' else \
                (f'{t} #Shorts | Ga Nu Na' if short else f'{t} | Nhạc Thiếu Nhi Vui Nhộn | Ga Nu Na')
        desc = (f"{t} – sing and dance along with Ga Na, BoBo, Mây and Robo Bip from Ga Nu Na Town! 🎵\n\n"
                "Subscribe to Ga Nu Na for new kids songs every week 🔔\n\nMade with AI-assisted animation. Original song.\n\n#kidssongs #nurseryrhymes #GaNuNa") if lang == 'en' else \
               (f"{t} – cùng hát và nhảy với Ga Na, BoBo, Mây và Rô-bô Bíp ở Ga Nu Na Town! 🎵\n\n"
                "Đăng ký kênh Ga Nu Na để xem bài mới mỗi tuần 🔔\n\nMade with AI-assisted animation. Bài hát gốc.\n\n#nhacthieunhi #kidssongs #GaNuNa")
        gio = '04:00:00Z' if short else '10:30:00Z'  # 11:00 / 17:30 gio VN
        out.append(dict(file=b, title=title[:100], description=desc, tags=(tags_en if lang == 'en' else tags_vi), categoryId='10',
                        madeForKids=True, lang=lang, thumbnail=f'{ma}_THUMB_16x9.jpg', publishAt=f'{ngay}T{gio}'))
    return out


if __name__ == '__main__':
    main()
