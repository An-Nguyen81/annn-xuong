"""Trau chuot MV Tet: canh hoa dao roi (lap 10 s lien mach), tua bai 4 giay dau, loi moi dang ky o canh ket. Khong ton credit."""
import math, random, subprocess
from PIL import Image, ImageDraw, ImageFilter
TUA = {'T1': ('CHÚC TẾT ÔNG BÀ', 'Na & Ga khoanh tay chúc Tết'), 'T2': ('MÚA LÂN TÙNG CHENG', 'Nhảy cùng Na & Ga')}

def canh_hoa(ra, w=960, h=540, giay=10, fps=24, so=26):
    R = random.Random(7); N = giay * fps
    H = [dict(x=R.random() * w, y=R.random(), v=R.choice((1, 1, 2)), s=R.uniform(7, 16), l=R.uniform(15, 45), p=R.random() * 6.28, q=R.choice((1, 2, 3)), m=R.choice(((255, 183, 206), (255, 205, 220), (247, 150, 185)))) for _ in range(so)]
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{w}x{h}', '-r', str(fps), '-i', '-', '-c:v', 'qtrle', ra], stdin=subprocess.PIPE)
    for i in range(N):
        u = i / N; im = Image.new('RGBA', (w, h), (255, 190, 210, 0))
        for c in H:
            y = ((c['y'] + u * c['v']) % 1) * (h + 60) - 30; g = 2 * math.pi * u * c['q'] + c['p']; x = c['x'] + c['l'] * math.sin(g)
            s = c['s']; t = Image.new('RGBA', (int(s * 4),) * 2, c['m'] + (0,)); d = ImageDraw.Draw(t); k = .35 + .65 * abs(math.cos(g))
            d.ellipse((s * 2 - s, s * 2 - s * .62 * k, s * 2 + s, s * 2 + s * .62 * k), fill=c['m'] + (215,)); t = t.rotate(math.degrees(g) * 1.0, resample=Image.BICUBIC)
            if s > 13: t = t.filter(ImageFilter.GaussianBlur(1.6))
            im.alpha_composite(t, (max(0, int(x - s * 2)), max(0, int(y - s * 2)))) if x - s * 2 < w and y - s * 2 < h and x > 0 and y > 0 else None
        p.stdin.write(im.tobytes())
    p.stdin.close()
    if p.wait(): raise SystemExit('LOI canh hoa')
    return ra

def chu(f, ma, het, ket, w, h):
    T = lambda x: f'{int(x // 3600)}:{int(x // 60 % 60):02d}:{x % 60:05.2f}'
    dau = f'[Script Info]\nScriptType: v4.00+\nPlayResX: {w}\nPlayResY: {h}\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\n'
    dau += 'Style: T,Baloo 2,190,&H002DDDFF,&H00FFFFFF,&H001810B0,&H80000000,-1,0,0,0,100,100,2,0,1,15,4,5,40,40,40,1\nStyle: P,Baloo 2,84,&H00FFFFFF,&H00FFFFFF,&H001810B0,&H80000000,-1,0,0,0,100,100,0,0,1,9,2,5,40,40,40,1\n'
    dau += '\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n'
    bat = '\\fscx20\\fscy20\\t(0,260,\\fscx112\\fscy112)\\t(260,420,\\fscx100\\fscy100)'
    a, b = TUA.get(ma, ('GANA', ''))
    o = [f'Dialogue: 5,{T(.5)},{T(min(3.9, het))},T,,0,0,0,,{{\\pos({w//2},{int(h*.74)}){bat}\\fad(0,250)}}{a}', f'Dialogue: 5,{T(1.0)},{T(min(3.9, het))},P,,0,0,0,,{{\\pos({w//2},{int(h*.885)}){bat}\\fad(0,250)}}{b}']
    if ket is not False: o.append(f'Dialogue: 5,{T(ket)},{T(het)},P,,0,0,0,,{{\\pos({w//2},{int(h*.86)}){bat}}}Nhờ ba mẹ bấm ĐĂNG KÝ kênh GaNa nha!')
    open(f, 'w', encoding='utf-8').write(dau + '\n'.join(o) + '\n')
