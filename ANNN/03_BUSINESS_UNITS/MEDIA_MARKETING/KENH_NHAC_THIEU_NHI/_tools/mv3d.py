#!/usr/bin/env python3
"""MV 3D Ga Nu Na (Blender Cycles CPU, mien phi, chia nhieu may GitHub Actions render song song).
Dung: python mv3d.py <thu_muc_bai> <lang> <frame_dau> <frame_cuoi> <thu_muc_ra> [--doc]
Doc: canh_<lang>.json (loi canh theo giong that: tung chu co moc giay), env_<lang>.json (do lon giong hat tung khung -> nhep mieng),
     song_<lang>.json (bpm), storyboard.md (ten doan).
Hoat hoa (hoc Cocomelon/Pinkfong): mat to chop mat, nhun theo phach (squash & stretch), nguoi duoc hat ten len giua & to hon,
nhep mieng theo giong, vay tay/nhay theo loi, diep khuc ca nhom cung nhay, may quay ngang tam mat tre: toan -> trung -> can.
Chu karaoke ve de len tung khung (to mau dung chu dang hat).
"""
import json, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
import nv3d

bai, lang, f0, f1, ra = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
DOC = '--doc' in sys.argv
FPS = 24
os.makedirs(ra, exist_ok=True)
def doc_json(p):
    t = open(p, encoding='utf-8').read()
    try:
        return json.loads(t)
    except Exception:
        return json.loads(re.sub(r'\\(?!["\\/bfnrtu])', r'\\\\', t), strict=False)


song = doc_json(f'{bai}/song_{lang}.json')
bpm = float(song.get('bpm') or 100)
canh = json.load(open(f'{bai}/canh_{lang}.json', encoding='utf-8'))
lines = [(l['t0'], max(l['t1'] + .35, l['t0'] + 1), l['text'], l['words']) for l in canh['lines']]
env = json.load(open(f'{bai}/env_{lang}.json')) if os.path.exists(f'{bai}/env_{lang}.json') else []
sb = open(f'{bai}/storyboard.md', encoding='utf-8').read() if os.path.exists(f'{bai}/storyboard.md') else ''
sec = [(int(m[1]) * 60 + int(m[2]), int(m[3]) * 60 + int(m[4]), m[5].lower())
       for m in re.finditer(r'^## Cảnh\s*\d+\s*·\s*(\d+):(\d+)\s*[–-]\s*(\d+):(\d+)\s*·\s*(.+?)$', sb, re.M)]
mua = bool(re.search(r'mưa|rain|puddle', song.get('lyrics', ''), re.I))
TEN = {'tini': r'\bga na\b', 'bobo': r'\bbobo\b', 'may': r'\bMây\b|\bMay\b(?! I)', 'bip': r'b[ií]p|robo'}

# ---------------- dung canh (giong het o moi may -> cac doan noi lien mach)
bpy.ops.wm.read_factory_settings(use_empty=True)
CANH_TEN = os.environ.get('CANH') or nv3d.chon_canh(song.get('lyrics', '') + ' ' + sb)
if CANH_TEN == 'san':
    nv3d.canh_san(mua=mua)
else:
    w = bpy.data.worlds.new('W'); bpy.context.scene.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (*nv3d.hex2('#FFF6EE'), 1)
    nv3d.CANH[CANH_TEN]()
print('BOI CANH:', CANH_TEN)
X = {'tini': -2.7, 'bobo': -.9, 'may': .9, 'bip': 2.7}
NVS = {k: nv3d.NV[k]((X[k], .2 if k != 'tini' else 0, 0), 1.0 if k == 'tini' else .95) for k in X}
DV = {k: nv3d.do_vat(NVS[k][1], k) for k in NVS}
for k in DV:
    for v in DV[k].values():
        nv3d.hien(v, False)
HD = {'danh_rang': r'răng|bàn chải|chải|brush|teeth|tooth|scrub',
      'rua': r'rửa|xà phòng|bọt|tắm|wash|soap|bubble|bath|splash|rinse|súc',
      'an': r'\băn\b|nhai|măm|yum|\beat|munch|chew|spoon|cơm',
      'ngu': r'ngủ|mơ|ngáp|sleep|dream|yawn|night night|nhắm mắt',
      'vay': r'chào|hello|\bhi\b|bye|tạm biệt|good morning|wave'}


def hanh_dong(tl):
    return next((k for k, rx in HD.items() if re.search(rx, tl, re.I)), None)


cam, dich = nv3d.den_va_may((0, -9, 2.0), (0, 0, 1.3), 38)
if CANH_TEN != 'san':  # trong nha: giam sang cho khoi chay trang
    bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = .25 if CANH_TEN == 'phong_ngu' else .45
    for o in bpy.data.objects:
        if o.type == 'LIGHT':
            o.data.energy *= (.35 if CANH_TEN == 'phong_ngu' else .55)
nv3d.cai_render(1280, 720, int(os.environ.get('MAU', 12)))
sc = bpy.context.scene


def dong_luc(t):
    for i, l in enumerate(lines):
        if l[0] <= t < l[1]:
            return i, l
    return None, None


def doan_luc(t):
    return next((s for s in sec if s[0] <= t < s[1]), (0, 0, ''))[2]


def ai_hat(l):
    if not l:
        return []
    tl = l[2].lower()
    return [k for k, rx in TEN.items() if re.search(rx, l[2] if k == 'may' else tl)]


def am(t):
    i = int(t * FPS)
    return env[i] if 0 <= i < len(env) else 0.0


def ease(x):
    x = max(0, min(1, x)); return x * x * (3 - 2 * x)


cam_cu = [(0, -9, 2.0), (0, 0, 1.3)]


def dat_khung(t):
    i, l = dong_luc(t)
    ds = doan_luc(t)
    chorus = 'chorus' in ds or 'điệp' in ds
    hat = ai_hat(l) or (['tini', 'bobo', 'may', 'bip'] if chorus else ['tini'])
    tl = (l[2].lower() if l else '')
    nhay = bool(re.search(r'nhảy|jump|hop|bounce|dance|múa', tl))
    votay = bool(re.search(r'vỗ tay|clap', tl))
    hd = hanh_dong(tl) if l else None
    beat = t * bpm / 60
    for k, (g, p) in NVS.items():
        ph = beat + {'tini': 0, 'bobo': .25, 'may': .5, 'bip': .75}[k] * (0 if chorus else 1)
        n = abs(math.sin(math.pi * ph))
        lead = k in hat
        lam = hd if (lead or chorus) else None
        cao = 0 if lam == 'ngu' else (.45 if nhay or chorus else .18)
        s0 = (1.0 if k == 'tini' else .95) * (1.12 if lead and not chorus else 1)
        g.scale = (s0, s0, s0)
        g.location = (X[k] * (.92 if lead and len(hat) == 1 else 1), (-.6 if lead and len(hat) == 1 else .2 if k != 'tini' else 0), cao * n)
        g.rotation_euler = (0, 0, .12 * math.sin(2 * math.pi * t * .3 + X[k]) + (-.25 * X[k] / 2.7 if lead else 0))
        sq = 1 - n
        p['than'].scale = (1 + .07 * sq, 1 + .07 * sq, 1 - .09 * sq)
        p['dau'].rotation_euler = (0, .14 * math.sin(math.pi * ph), .08 * math.sin(2 * math.pi * t * .5 + X[k]))
        # mieng: dang hat -> theo do lon giong; khong hat -> cuoi khep
        mo = .28 + (1.5 * am(t) if lead and l else 0)
        p['mieng'].scale = (1, 1, mo)
        # chop mat ~ moi 3.3s (lech nhau)
        c = (t + X[k] * .7) % 3.3
        for mt in p['mat']:
            mt.scale = (1, 1, .1 if (c < .12 or lam == 'ngu') else 1)
        nv3d.hien(DV[k]['ban_chai'], lam == 'danh_rang')
        nv3d.hien(DV[k]['bong'], lam == 'rua')
        nv3d.hien(DV[k]['thia'], lam == 'an')
        # tay: hanh dong theo loi (danh rang / rua / an / ngu / vay) truoc, roi moi den vo tay / nhay
        p['tay_p'].scale = (1, 1, 1.8 if lam in ('danh_rang', 'an') else 1)  # tay keo dai dua do vat len mieng (kieu hoat hinh)
        if lam == 'danh_rang':
            p['tay_p'].rotation_euler = (-1.9, 0, .35 * math.sin(2 * math.pi * t * 4))
            p['tay_t'].rotation_euler = (0, .2, 0)
        elif lam == 'rua':
            o = .35 * math.sin(2 * math.pi * t * 3)
            p['tay_p'].rotation_euler = (-1.3, 0, o); p['tay_t'].rotation_euler = (-1.3, 0, -o)
        elif lam == 'an':
            p['tay_p'].rotation_euler = (-1.5 - .4 * abs(math.sin(math.pi * beat)), 0, 0); p['tay_t'].rotation_euler = (0, .2, 0)
        elif lam == 'ngu':
            p['tay_p'].rotation_euler = (-.3, 0, 0); p['tay_t'].rotation_euler = (-.3, 0, 0)
            p['dau'].rotation_euler = (0, .35, 0)
        elif lam == 'vay':
            p['tay_p'].rotation_euler = (0, -2.6 + .4 * math.sin(2 * math.pi * t * 2.5), 0); p['tay_t'].rotation_euler = (0, .3, 0)
        elif votay:
            a = .9 + .5 * abs(math.sin(math.pi * beat * 2))
            p['tay_t'].rotation_euler = (0, -a, 0); p['tay_p'].rotation_euler = (0, a, 0)
        elif chorus or nhay:
            a = 1.6 * abs(math.sin(math.pi * ph))
            p['tay_t'].rotation_euler = (0, a, 0); p['tay_p'].rotation_euler = (0, -a, 0)
        else:
            a = .35 * math.sin(2 * math.pi * ph / 2)
            p['tay_t'].rotation_euler = (0, a + (.4 if lead else 0), 0); p['tay_p'].rotation_euler = (0, -a - (.4 if lead else 0), 0)
        for kc, ch in (('chan_t', 1), ('chan_p', -1)):
            p[kc].rotation_euler = (.25 * ch * math.sin(math.pi * ph) if (chorus or nhay) else 0, 0, 0)
    # may quay: moi cau doi khung, chuyen muot .6s
    if l is not None:
        shot = ('rong', 'trung', 'can')[i % 3] if not chorus else ('rong', 'trung')[i % 2]
        k = hat[0]
        g = NVS[k][0]
        if shot == 'rong':
            dst = [(0, -9, 2.0), (0, 0, 1.3)]
        elif shot == 'trung':
            dst = [(g.location.x * .5, -6.2, 1.8), (g.location.x * .6, 0, 1.4)]
        else:
            dst = [(g.location.x, g.location.y - 4.2, 1.7), (g.location.x, g.location.y, 1.55)]
        e = ease((t - l[0]) / .6)
    else:
        dst, e = [(0, -9, 2.0), (0, 0, 1.3)], ease(.05)
    for j in range(2):
        cam_cu[j] = tuple(cam_cu[j][q] + (dst[j][q] - cam_cu[j][q]) * e for q in range(3))
    cam.location = cam_cu[0]; dich.location = cam_cu[1]
    return l


# ---------------- karaoke + tieu de (PIL) de len khung
from PIL import Image
import importlib.util
spec = importlib.util.spec_from_file_location('mvtd', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mv_tu_dong.py'))
mvtd = importlib.util.module_from_spec(spec); spec.loader.exec_module(mvtd)
h1 = open(f'{bai}/song.md', encoding='utf-8').readline().lstrip('# ').split('–', 1)[-1]
ten_bai = (h1.split('/', 1) + [h1])[0 if lang == 'en' else 1].strip()

# chay truoc tu frame 0 de may quay co trang thai giong nhau giua cac doan
for f in range(max(0, f0 - 24), f0):
    dat_khung(f / FPS)
for f in range(f0, f1):
    t = f / FPS
    l = dat_khung(t)
    sc.render.filepath = f'/tmp/r_{f:05d}.png'
    bpy.ops.render.render(write_still=True)
    im = Image.open(sc.render.filepath).convert('RGBA')
    W, H = im.size; s = H / 720
    from PIL import ImageDraw
    d = ImageDraw.Draw(im)
    mvtd.chu_vien(d, (24 * s, 18 * s), 'Ga Nu Na', mvtd.font(30 * s), mvtd.hexc('#FFD23A'), w=int(3 * s))
    if t < 4:
        ft = mvtd.font(84 * s * (1 + .05 * math.sin(t * 6)))
        for k, r in enumerate(mvtd.wrap(d, ten_bai, ft, W * .9)):
            tw = d.textlength(r, font=ft)
            mvtd.chu_vien(d, ((W - tw) / 2, H * .1 + k * 110 * s), r, ft, mvtd.hexc('#FFD23A'), w=int(6 * s))
    if l:
        mvtd.ve_karaoke(im, l, t, W, H, s)
    im.convert('RGB').save(f'{ra}/k_{f:05d}.jpg', quality=93)
    os.remove(sc.render.filepath)
print('XONG', f0, f1)
