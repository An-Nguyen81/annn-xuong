"""Gói phát hành cho 1 tập phim Lemo (chạy sau build.sh): từ bản 16:9 tạo
  1) <TEN>_DOC_916.mp4  – bản dọc 1080x1920 đủ thời lượng cho TikTok / Facebook Reels / YouTube Shorts
     (khung phim ở giữa, nền là chính phim làm mờ, tựa phim phía trên, lời nhắc phía dưới; âm thanh giữ nguyên)
  2) <TEN>_THUMB_16x9.jpg – thumbnail YouTube 1280x720 (khung hình + chữ lớn)
  3) <TEN>_COVER_9x16.jpg – ảnh bìa dọc 1080x1920
Cấu hình: phat_hanh.json trong thư mục hoathinh của tập:
  {"video": "../XOM_CANH_GIAC_T01_FINAL.mp4", "series": "XÓM CẢNH GIÁC", "title": "Tập 1: Chú là bạn của mẹ",
   "thumb_src": "XOM_CANH_GIAC_T01_HOATHINH.mp4", "thumb_t": 185, "thumb_text": "MẸ CON TÊN GÌ?",
   "top_note": "...", "bottom_note": "...", "font": "fonts/baloo2.ttf", "color": "#ffd23a"}
Dùng: python phat_hanh.py <thư mục hoathinh>
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, FW, FH = 1080, 1920, 1080, 608


def run(*a): subprocess.run(list(a), check=True)


def font(path, size):
    for p in [path, '/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf', 'C:/Windows/Fonts/arialbd.ttf']:
        if p and os.path.exists(p):
            f = ImageFont.truetype(p, size)
            try: f.set_variation_by_axes([800])
            except Exception: pass
            return f
    return ImageFont.load_default()


def wrap(d, s, f, maxw):
    out, cur = [], ''
    for w in s.split():
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw or not cur: cur = t
        else: out.append(cur); cur = w
    return out + ([cur] if cur else [])


def ctext(d, y, s, f, fill, stroke=0, sc='#1b1726', maxw=980, gap=1.15):
    for line in wrap(d, s, f, maxw):
        w = d.textlength(line, font=f)
        d.text(((W - w) / 2 if maxw <= W else (maxw - w) / 2, y), line, font=f, fill=fill, stroke_width=stroke, stroke_fill=sc)
        y += int(f.size * gap)
    return y


def grab(src, t, out):
    run('ffmpeg', '-y', '-v', 'error', '-ss', str(t), '-i', src, '-frames:v', '1', out)


def main(hd):
    c = json.load(open(os.path.join(hd, 'phat_hanh.json'), encoding='utf-8'))
    src = os.path.normpath(os.path.join(hd, c['video']))
    base = os.path.splitext(src)[0].replace('_FINAL', '')
    fnt = os.path.join(hd, c.get('font', 'fonts/baloo2.ttf'))
    col = c.get('color', '#ffd23a')
    tmp = os.path.join(hd, 'out'); os.makedirs(tmp, exist_ok=True)
    VY = (H - FH) // 2 - 60

    # —— lớp chữ trong suốt cho bản dọc ——
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle([50, 150, 1030, 330], 50, fill=col, outline='#1b1726', width=8)
    ctext(d, 170, c['series'], font(fnt, 112), '#1b1726')
    y = ctext(d, 370, c['title'], font(fnt, 62), '#ffffff', 9)
    if c.get('top_note'): ctext(d, y + 10, c['top_note'], font(fnt, 46), col, 6)
    d.rectangle([0, VY - 8, W, VY + FH + 8], fill=(27, 23, 38, 255))
    yb = VY + FH + 70
    if c.get('bottom_note'): yb = ctext(d, yb, c['bottom_note'], font(fnt, 58), '#ffffff', 8) + 20
    ctext(d, H - 190, c.get('disclaimer', 'Phim hoạt hình mô phỏng nhằm mục đích cảnh báo'), font(fnt, 38), '#ffffffcc', 4)
    ovp = os.path.join(tmp, 'doc916_overlay.png'); ov.save(ovp)

    out916 = base + '_DOC_916.mp4'
    fc = (f"[0:v]split=2[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=40:4,eq=brightness=-0.25[bg];"
          f"[bg][1:v]overlay=0:0[bg2];[b]scale={FW}:{FH}:flags=lanczos[fg];[bg2][fg]overlay=0:{VY},format=yuv420p[v]")
    run('ffmpeg', '-y', '-v', 'error', '-i', src, '-i', ovp, '-filter_complex', fc, '-map', '[v]', '-map', '0:a?',
        '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-c:a', 'copy', '-movflags', '+faststart', out916)

    # —— thumbnail 16:9 + bìa 9:16 ——
    tsrc = os.path.join(hd, c['thumb_src']) if c.get('thumb_src') and os.path.exists(os.path.join(hd, c['thumb_src'])) else src
    fr = os.path.join(tmp, 'thumb_frame.png'); grab(tsrc, c.get('thumb_t', 5), fr)
    im = Image.open(fr).convert('RGB').resize((1280, 720), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 520, 1280, 720], fill='#1b1726')
    f = font(fnt, 96); s = c.get('thumb_text', c['title'])
    while d.textlength(s, font=f) > 1200 and f.size > 50: f = font(fnt, f.size - 6)
    d.text(((1280 - d.textlength(s, font=f)) / 2, 540), s, font=f, fill=col, stroke_width=6, stroke_fill='#000')
    d.rounded_rectangle([24, 24, 24 + d.textlength(c['series'], font=font(fnt, 44)) + 40, 96], 20, fill=col)
    d.text((44, 30), c['series'], font=font(fnt, 44), fill='#1b1726')
    im.save(base + '_THUMB_16x9.jpg', quality=92)

    cv = Image.open(fr).convert('RGB')
    bg = cv.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30))
    bg = Image.eval(bg, lambda p: int(p * .7))
    bg.paste(cv.resize((FW, FH), Image.LANCZOS), (0, VY))
    d = ImageDraw.Draw(bg)
    d.rounded_rectangle([50, 150, 1030, 330], 50, fill=col, outline='#1b1726', width=8)
    ctext(d, 170, c['series'], font(fnt, 112), '#1b1726')
    ctext(d, 400, c['title'], font(fnt, 66), '#ffffff', 9)
    ctext(d, VY + FH + 90, s, font(fnt, 110), col, 10)
    bg.save(base + '_COVER_9x16.jpg', quality=92)
    for p in (out916, base + '_THUMB_16x9.jpg', base + '_COVER_9x16.jpg'): print('ra:', p)


if __name__ == '__main__':
    main(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.'))
