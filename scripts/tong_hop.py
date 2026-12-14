#!/usr/bin/env python3
"""Video TONG HOP 30-60 phut (cong thuc ChuChu/Cocomelon: compilation = gio xem lon nhat).
Lay ban MV moi nhat cua moi bai trong KHO (bo 'ban cu'), noi lai thanh 1 video, tao chuong (chapters),
thumbnail, youtube.json. Dung: python scripts/tong_hop.py <lang EN|VI> <thu_muc_ra> [so_bai_toi_thieu]"""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

KHO = 'ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KHO_SAN_PHAM.md'
lang, ra = sys.argv[1].upper(), sys.argv[2]
toi_thieu = int(sys.argv[3]) if len(sys.argv) > 3 else 5
R = os.environ.get('GITHUB_REPOSITORY', 'An-Nguyen81/annn-xuong')
os.makedirs(ra, exist_ok=True)
bai = {}
for row in open(KHO, encoding='utf-8'):
    c = [x.strip() for x in row.split('|')]
    if len(c) < 7 or 'Ga Nu Na' not in c[2] or 'bản cũ' in c[-2]:
        continue
    if os.environ.get('CHI_DA_DANG') == '1' and not re.match(r'(đã đăng|đã duyệt)', c[-2]):
        continue  # chi ghep bai cua kenh DA DANG/DA DUYET (LUAT_KIEM_TIEN.md)
    tag = (re.search(r'/releases/tag/([^)\s]+)', row) or [None, None])[1]
    if tag:
        bai[c[3]] = tag  # ban moi nhat de len ban cu
ds = sorted(bai.items())
print('so bai:', len(ds))
if len(ds) < toi_thieu:
    print(f'CHUA DU {toi_thieu} bai -> chua lam tong hop'); sys.exit(0)
parts, chap, t = [], [], 0.0
for ma, tag in ds:
    f = f'{ra}/{ma}_MV_{lang}.mp4'
    if subprocess.run(['gh', 'release', 'download', tag, '-R', R, '-p', f'{ma}_MV_{lang}.mp4', '-D', ra, '--clobber']).returncode or not os.path.exists(f):
        continue
    d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())
    ten = ma
    sm = f'ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_NHAC_THIEU_NHI/ORIGINAL/{ma}/song.md'
    if os.path.exists(sm):
        h = open(sm, encoding='utf-8').readline().lstrip('# ').split('–', 1)[-1]
        en, vi = (h.split('/', 1) + [h])[:2]
        ten = (en if lang == 'EN' else vi).strip()
    chap.append((t, ten)); parts.append(f); t += d
# lap lai danh sach cho toi >= 30 phut
goc_p, goc_c, vong = list(parts), list(chap), 1
while t < 30 * 60 and goc_p:
    for f, (_, ten) in zip(goc_p, goc_c):
        d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())
        chap.append((t, ten)); parts.append(f); t += d
    vong += 1
open(f'{ra}/ds.txt', 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
out = f'{ra}/GANUNA_TONG_HOP_{lang}.mp4'
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{ra}/ds.txt', '-c', 'copy', '-movflags', '+faststart', out], check=True)
phut = int(t // 60)
def mm(x):
    x = int(x); return f'{x // 3600}:{x // 60 % 60:02d}:{x % 60:02d}' if x >= 3600 else f'{x // 60}:{x % 60:02d}'
chuong = '\n'.join(f'{mm(a)} {b}' for a, b in chap)
if lang == 'EN':
    title = f'Ga Nu Na Kids Songs Compilation | {phut} Minutes of Nursery Rhymes & Sing Along'
    desc = f"{phut} minutes of fun kids songs with Ga Na, BoBo, Mây and Robo Bip! 🎵\n\n{chuong}\n\nSubscribe to Ga Nu Na 🔔\nMade with AI-assisted animation. Original songs.\n#kidssongs #nurseryrhymes #GaNuNa"
else:
    title = f'Liên Khúc Nhạc Thiếu Nhi Ga Nu Na | {phut} Phút Vui Nhộn Cho Bé'
    desc = f"{phut} phút nhạc thiếu nhi vui nhộn cùng Ga Na, BoBo, Mây và Rô-bô Bíp! 🎵\n\n{chuong}\n\nĐăng ký Ga Nu Na nhé 🔔\nMade with AI-assisted animation. Bài hát gốc.\n#nhacthieunhi #lienkhucthieunhi #GaNuNa"
# thumbnail: anh bia bai dau + chu "<phut> MIN"
th = f'{ra}/GANUNA_TONG_HOP_THUMB.jpg'
try:
    subprocess.run(['gh', 'release', 'download', ds[0][1], '-R', R, '-p', '*_THUMB_16x9.jpg', '-D', ra, '--clobber'], check=True)
    im = Image.open(next(f'{ra}/{x}' for x in os.listdir(ra) if x.endswith('_THUMB_16x9.jpg') and 'TONG' not in x)).convert('RGB')
    dr = ImageDraw.Draw(im); F = '/usr/share/fonts/truetype/noto/NotoSans-Black.ttf'
    F = F if os.path.exists(F) else '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
    dr.rounded_rectangle((850, 520, 1260, 700), 30, fill=(255, 90, 60))
    dr.text((1055, 610), f'{phut} MIN', font=ImageFont.truetype(F, 96), fill='white', anchor='mm', stroke_width=6, stroke_fill=(60, 30, 40))
    im.save(th, quality=92)
except Exception as e:
    print('thumb loi', e); th = None
json.dump([dict(file=os.path.basename(out), title=title[:100], description=desc[:4900], categoryId='10', madeForKids=True,
                lang=lang.lower(), thumbnail=os.path.basename(th) if th else None,
                tags=['kids songs compilation', 'nursery rhymes', 'children songs', 'Ga Nu Na', 'Ga Nu Na Town', 'nhạc thiếu nhi', 'liên khúc thiếu nhi'])],
          open(f'{ra}/youtube.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'OK {out} {phut} phut, {len(goc_p)} bai x {vong} vong')
