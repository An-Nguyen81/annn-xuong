"""Trailer dọc 60 s (1080x1920) cắt từ phim chính: hook → lập kế → "tên là Mẹ" → đối chất → Nu từ chối → rượt + vỏ chuối + Lu → Bà 4 chặn → thẻ tựa.
Chạy: python trailer.py  (cần XOM_CANH_GIAC_T01_HOATHINH.mp4 trong thư mục này) → ../TRAILER_DOC_60S.mp4"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'XOM_CANH_GIAC_T01_HOATHINH.mp4'); OUT = os.path.join(os.path.dirname(HERE), 'TRAILER_DOC_60S.mp4')
# v3: mở thẳng vào cảnh gay cấn (bàn tay lạ → dụ dỗ → 2 câu hỏi → máy đoán 123456 → DẤU HIỆU LẠ) → Nu hét → rượt + vỏ chuối → Bà 4 → thẻ tựa
SEGS = [(5.0, 6.8), (177.8, 191.3), (192.4, 206.0), (212.4, 216.0), (248.4, 261.0), (262.6, 268.0), (24.0, 29.5)]
VY = 600   # vị trí khung phim 1080x608
# —— khung nền (chữ trên/dưới) ——
F = lambda s: ImageFont.truetype(os.path.join(HERE, 'fonts', 'baloo2.ttf'), s)
im = Image.new('RGB', (1080, 1920), '#ffd23a'); d = ImageDraw.Draw(im)
for k in range(0, 1920, 80): d.rectangle([0, k, 1080, k + 40], fill='#ffcb1f')
def ctext(y, s, size, fill, stroke=0, sc='#1b1726', var=None):
    f = F(size)
    try: f.set_variation_by_axes([800])
    except Exception: pass
    w = d.textlength(s, font=f); d.text(((1080 - w) / 2, y), s, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc)
def pill(y0, y1, col, r=40): d.rounded_rectangle([60, y0, 1020, y1], r, fill=col, outline='#1b1726', width=8)
pill(150, 380, '#ff5fa2', 60); d.rounded_rectangle([88, 176, 992, 354], 46, fill='#fff3d6', outline='#1b1726', width=6)
ctext(178, 'XÓM CẢNH GIÁC', 118, '#2f7fd8', 10, var=1)
ctext(420, 'Tập 1: Chú là bạn của mẹ', 64, '#ffffff', 9, var=1)
d.rectangle([0, VY - 10, 1080, VY + 618], fill='#1b1726')
ctext(1290, 'Người lạ xưng "quen ba mẹ"?', 60, '#1b1726', 0, var=1)
ctext(1370, 'Hỏi MẬT KHẨU GIA ĐÌNH!', 70, '#e8322a', 0, var=1)
pill(1500, 1640, '#2e7d4f'); ctext(1520, 'Nghi vấn: gọi 113', 72, '#ffffff', 0, var=1)
ctext(1740, 'Phim hoạt hình mô phỏng nhằm mục đích cảnh báo', 38, '#1b1726', 0, var=1)
bg = os.path.join(HERE, 'out', 'trailer_bg.png'); os.makedirs(os.path.dirname(bg), exist_ok=True); im.save(bg)
# —— cắt + ghép ——
fc = []; n = len(SEGS)
for i, (a, b) in enumerate(SEGS):
    fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}]")
    fc.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={b - a - 0.06:.3f}:d=0.06[a{i}]")
fc.append(''.join(f'[v{i}][a{i}]' for i in range(n)) + f"concat=n={n}:v=1:a=1[cv][ca]")
fc.append("[cv]scale=1080:608:flags=lanczos[sv]")
fc.append(f"[1:v][sv]overlay=0:{VY}:shortest=1,format=yuv420p[ov]")
fc.append("[ca]loudnorm=I=-14:TP=-1.5:LRA=11[oa]")
cmd = ['ffmpeg', '-y', '-v', 'error', '-i', SRC, '-loop', '1', '-framerate', '24', '-i', bg, '-filter_complex', ';'.join(fc),
       '-map', '[ov]', '-map', '[oa]', '-r', '24', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000',
       '-movflags', '+faststart', OUT]
subprocess.run(cmd, check=True)
print(OUT, round(sum(b - a for a, b in SEGS), 2), 's')
