#!/usr/bin/env python3
"""DUNG MV TU CLIP GOOGLE FLOW (T1/T2...) – chay tren GitHub Actions, khong ton credit, khong nang may An. (18/12/2026)
Khac dung-mv-3d.yml (nhan vat hinh khoi Blender – DA CAM): file nay chi ghep clip Veo da dat QC.
- Moc canh: BANG DUNG (D01, D02...) trong MV_FLOW_LICH.md, dat theo loi hat that (canh_vi.json); 1 clip co the dung 2 doan khac nhau.
- Nhac: dung ban An chon trong DUYET.md (khong co -> dung, khong dung thu).
- Karaoke tieng Viet to tung chu; loudnorm -14 LUFS; 1920x1080 24fps.
- Shorts 9:16: clip 16:9 dat giua nen mo cua chinh clip.
- Tu kiem: do dai, khung den, dung hinh, am luong -> QC_DUNG.json (khong dat -> ma thoat 2).
Dung: python dung_mv_flow.py <thu_muc_bai> <ma T1|T2> <thu_muc_clip> <thu_muc_ra> <xem_truoc|day_du>
"""
import json, os, re, subprocess, sys

FPS, W, H = 24, 1920, 1080
FONT = os.environ.get('FONT_KARAOKE', 'Baloo 2'); FD = os.path.dirname(os.path.abspath(__file__))


def chay(*a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'LOI {a[0]}: {r.stderr[-1500:]}')
    return r


def giay(s):
    m, x = s.split(':'); return int(m) * 60 + float(x)


def do_dai(f):
    return float(chay('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f).stdout)


def doc_bang(bai):
    """BANG DUNG trong MV_FLOW_LICH.md: | D01 | t0 | t1 | clip | tu_giay | ... (moc lay tu canh_vi.json – loi hat that)"""
    ra = []
    for d in open(f'{bai}/MV_FLOW_LICH.md', encoding='utf-8'):
        m = re.match(r'\|\s*(D\d\d)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*(C\d\d|OUTRO)\s*\|\s*([\d.]+)\s*\|', d)
        if m:
            ra.append([m[1], round(float(m[2]) * FPS) / FPS, round(float(m[3]) * FPS) / FPS, m[4], float(m[5])])
    if not ra or ra[0][1] != 0 or any(a[2] != b[1] for a, b in zip(ra, ra[1:])) or any(x[2] <= x[1] for x in ra):
        sys.exit('LOI: BANG DUNG trong MV_FLOW_LICH.md thieu hoac moc khong lien tuc')
    return ra


def nhac_duyet(bai):
    p = f'{bai}/DUYET.md'
    if not os.path.exists(p):
        sys.exit('DUNG: bai chua co DUYET.md')
    m = re.search(r'Bản nhạc chọn:\s*((?:v\d/)?audio/\S+?\.mp3)', open(p, encoding='utf-8').read())
    if not m or not os.path.exists(f'{bai}/{m[1]}'):
        sys.exit('LOI: DUYET.md khong ghi ban nhac hop le')
    return f'{bai}/{m[1]}'


def ass(dong, het, ra, w, h, co):
    def t(x):
        x = max(0, x); return f'{int(x // 3600)}:{int(x // 60 % 60):02d}:{x % 60:05.2f}'
    o = [f'[Script Info]\nScriptType: v4.00+\nPlayResX: {w}\nPlayResY: {h}\nWrapStyle: 0\n',
         '[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding',
         f'Style: K,{FONT},{co},&H0000D7FF,&H00FFFFFF,&H00202060,&H80000000,-1,0,0,0,100,100,1,0,1,{max(4, co // 14)},2,2,60,60,{int(h * .06)},1\n',
         '[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text']
    for i, l in enumerate(dong):
        a = l['t0']
        if a >= het:
            break
        ke = dong[i + 1]['t0'] if i + 1 < len(dong) else het
        hien = max(a - .3, dong[i - 1]['t1'] if i else 0) if i and a - .3 < dong[i - 1]['t1'] else a - .3
        hien = max(0, min(hien, a)); tat = min(het, max(l['t1'], min(l['t1'] + .4, ke - .3)))
        s, n = '', hien
        for x in l['words']:
            s += f"{{\\k{max(0, round((x['t0'] - n) * 100))}}}" if x['t0'] > n else ''
            s += f"{{\\kf{max(5, round((x['t1'] - max(n, x['t0'])) * 100))}}}{x['w']} "; n = max(n, x['t1'])
        o.append(f'Dialogue: 0,{t(hien)},{t(tat)},K,,0,0,0,,{s.strip()}')
    open(ra, 'w', encoding='utf-8').write('\n'.join(o) + '\n')


def doan(src, dai, ra, tu=0.0, toi_da=1.35, so=0):
    """1 clip -> doan dung dai giay. Clip ngan hon thi lam cham toi da 1,35x; khong du thi bao loi (khong dong bang hinh)."""
    if src.lower().endswith(('.jpg', '.png')):  # canh khong nhan vat, lia may toi da 4 s
        n = round(dai * FPS)
        vf = f"scale=3840:-2,zoompan=z='1+0.10*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS}"
        chay('ffmpeg', '-y', '-v', 'error', '-i', src, '-vf', vf, '-frames:v', str(n), '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', ra)
        return
    if tu + 1 > do_dai(src):
        sys.exit(f'LOI: {os.path.basename(src)} ngan hon diem bat dau {tu}s')
    d = do_dai(src) - tu; k = max(1.0, dai / (d - .05))
    if k > toi_da:
        sys.exit(f'LOI: {os.path.basename(src)} dai {d:.1f}s khong phu duoc canh {dai:.1f}s')
    n = round(dai * FPS); vf = f'setpts={k:.5f}*PTS,fps={FPS},scale={W}:{H}:flags=lanczos:force_original_aspect_ratio=increase,crop={W}:{H}'
    # may quay: doan chan day vao, doan le keo ra (toi da 7%); doan >= 5,8 s: nua sau doi co canh (gan hon 16%) cho co nhip cat
    z = f'(1+0.07*n/{n})' if so % 2 == 0 else f'(1.07-0.07*n/{n})'
    if dai >= 5.8: z = f'if(lt(n,{n // 2}),{z},1.16+0.05*(n-{n // 2})/{n})'
    vf += f",scale=w='2*trunc({W}*({z})/2)':h='2*trunc({H}*({z})/2)':eval=frame:flags=bicubic,crop={W}:{H}:(in_w-{W})/2:(in_h-{H})*0.40"
    chay('ffmpeg', '-y', '-v', 'error', '-ss', f'{tu}', '-i', src, '-vf', vf, '-frames:v', str(round(dai * FPS)), '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', ra)


def noi(ds, ra):
    open(ra + '.txt', 'w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in ds))
    chay('ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', ra + '.txt', '-c', 'copy', ra)


def kiem(f, dai):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-vf', 'blackdetect=d=0.5:pix_th=0.08,freezedetect=n=0.001:d=1.5',
                        '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
    tom = e[e.rfind('Summary:'):]
    lufs = float(re.search(r'I:\s+(-?[\d.]+) LUFS', tom)[1]); dinh = float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', tom)[1])
    q = {'file': os.path.basename(f), 'dai_s': round(do_dai(f), 2), 'can_s': round(dai, 2), 'lufs': lufs, 'dinh_db': dinh,
         'khung_den': len(re.findall('black_start', e)), 'dung_hinh': len(re.findall('freeze_start', e))}
    q['dat'] = abs(q['dai_s'] - dai) < .5 and abs(lufs + 14) <= 1 and dinh <= -.8 and not q['khung_den'] and not q['dung_hinh']
    return q


def main():
    bai, ma, cd, ra, che_do = sys.argv[1:6]
    tam = f'{ra}/tam'; os.makedirs(tam, exist_ok=True)
    nhac = nhac_duyet(bai); tong = do_dai(nhac)
    cj = f'{bai}/canh_vi.json'
    cl = json.load(open(cj, encoding='utf-8')) if os.path.exists(cj) else {}
    dong = cl.get('lines', [])
    if cl.get('dur') and abs(cl['dur'] - tong) > 1:  # 19/12: doi nhac ma chua can loi lai -> phu de/canh sai het
        sys.exit(f"LOI: canh_vi.json can theo ban nhac dai {cl['dur']}s, nhac duyet dai {tong:.1f}s -> chay che_do canh_loi va viet lai BANG DUNG")
    canh = doc_bang(bai)
    if canh[-1][2] > tong + .05:
        sys.exit('LOI: BANG DUNG dai hon ban nhac')

    def tim(c):
        ten = ['OUTRO.mp4'] if c == 'OUTRO' else [f'{ma}_{c}.mp4', f'{ma}_{c}.jpg', f'{ma}_{c}.png']
        return next((f'{cd}/{x}' for x in ten if os.path.exists(f'{cd}/{x}')), None)
    co = {c[3]: tim(c[3]) for c in canh}
    thieu = [c for c, f in co.items() if not f]
    for c in canh:
        if co[c[3]] and not co[c[3]].endswith('.mp4') and c[2] - c[1] > 4.05:
            sys.exit(f'LOI: {c[0]} dung anh tinh qua 4 s')
    print('NHAC', nhac, f'{tong:.1f}s | co {len(co) - len(thieu)}/{len(co)} canh | thieu:', ' '.join(thieu) or 'khong')
    if che_do == 'day_du' and thieu:
        sys.exit('LOI: chua du clip, khong dung ban day du')
    dung = []
    for c in canh:  # xem truoc: tu C01 toi canh lien tiep cuoi cung da co
        if not co[c[3]]:
            break
        dung.append(c)
    if not dung:
        sys.exit('LOI: chua co clip C01')
    ds = []
    for c, a, b, k, tu in dung:
        f = f'{tam}/{c}.mp4'; doan(co[k], b - a, f, tu, so=len(ds)); ds.append(f); print(f'  {c} {a:6.2f}-{b:6.2f} {os.path.basename(co[k])} tu {tu}s')
    het = dung[-1][2]; noi(ds, f'{tam}/hinh.mp4')
    ten = f'{ma}_MV_VI' if che_do == 'day_du' else f'{ma}_xem_truoc'
    if dong:
        ass(dong, het, f'{tam}/k.ass', W, H, 122)
    else:
        print('CANH BAO: chua co canh_vi.json -> khong co karaoke')
        if che_do == 'day_du':
            sys.exit('LOI: ban day du bat buoc co karaoke')
    mo = min(1.5, het / 10); f = f'{ra}/{ten}.mp4'
    from trau_chuot import canh_hoa, chu
    hoa = canh_hoa(f'{tam}/hoa.mov'); chu(f'{tam}/chu.ass', ma, het, dung[-1][3] == 'OUTRO' and max([dung[-1][1]] + [l['t1'] + .6 for l in dong if l['t0'] < het]), W, H)
    lop = f"[1:v]scale={W}:{H}[h];[0:v][h]overlay=shortest=1" + (f",ass={tam}/k.ass:fontsdir={FD}" if dong else '') + f",ass={tam}/chu.ass:fontsdir={FD}[t];[3:v]scale=230:-1[lg];[t][lg]overlay=44:34[o]"  # logo GaNa goc trai tren (nhan dien kenh, KHONG dat de che logo phan mem)

    def tieng(t0, d):  # 2 buoc: do LUFS that cua doan -> chinh gain + chan dinh (loudnorm 1 buoc lech 1–2 LU o doan ngan)
        c = f'atrim={t0}:{t0 + d},asetpts=PTS-STARTPTS,afade=t=out:st={d - mo}:d={mo},aresample=48000'
        g = 0.0
        for _ in range(3):
            af = f'{c},volume={g:.2f}dB,alimiter=limit=0.80:attack=3:release=60:level=disabled'
            e = chay('ffmpeg', '-hide_banner', '-i', nhac, '-af', af + ',ebur128', '-f', 'null', '-').stderr
            g += -14 - float(re.search(r'I:\s+(-?[\d.]+) LUFS', e[e.rfind('Summary:'):])[1])
        return f'{c},volume={g:.2f}dB,alimiter=limit=0.80:attack=3:release=60:level=disabled'
    chay('ffmpeg', '-y', '-v', 'error', '-i', f'{tam}/hinh.mp4', '-stream_loop', '-1', '-i', hoa, '-i', nhac, '-i', os.path.join(FD, '..', '..', 'KENH_GANUNA', 'ASSETS', 'logo_gana_v1.png'), '-filter_complex', lop, '-map', '[o]', '-map', '2:a', '-af', tieng(0, het),
         '-t', f'{het:.3f}', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f)
    qc = [kiem(f, het)]
    # Shorts: 1 mach nhac lien tuc (khong cat roi) tu dau diep khuc dau tien trong phan da dung, 15–45 s
    if het >= 15:
        dau = dung[1][1] if len(dung) > 1 and het - dung[1][1] >= 15 else 0
        cuoi = max([c[2] for c in dung if c[2] - dau <= 45] or [min(het, dau + 45)]); d = cuoi - dau
        s = f'{ra}/{ma}_SHORT_VI.mp4' if che_do == 'day_du' else f'{ra}/{ten}_short.mp4'
        fc = '[0:v]split[a][b];[a]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,boxblur=12:2,scale=1080:1920,eq=brightness=-0.06[n];[b]scale=1080:-2[v];[n][v]overlay=0:(H-h)/2'
        if dong:
            doi = [dict(l, t0=l['t0'] - dau, t1=l['t1'] - dau, words=[dict(w, t0=w['t0'] - dau, t1=w['t1'] - dau) for w in l['words']]) for l in dong if l['t0'] >= dau - .2]
            ass(doi, d, f'{tam}/s.ass', 1080, 1920, 108)
            p = open(f'{tam}/s.ass', encoding='utf-8').read().replace(f',60,60,{int(1920 * .06)},1', ',60,60,480,1'); open(f'{tam}/s.ass', 'w', encoding='utf-8').write(p)
            fc += f',ass={tam}/s.ass:fontsdir={FD}'
        chay('ffmpeg', '-y', '-v', 'error', '-ss', f'{dau}', '-t', f'{d}', '-i', f'{tam}/hinh.mp4', '-i', nhac, '-filter_complex', fc + '[o]', '-map', '[o]', '-map', '1:a',
             '-af', tieng(dau, d), '-t', f'{d:.3f}', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', s)
        qc.append(kiem(s, d))
    json.dump({'ma': ma, 'che_do': che_do, 'co': [c[0] for c in dung], 'tong_doan': len(canh), 'clip_thieu': thieu, 'qc': qc}, open(f'{ra}/{ma}_QC_DUNG.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for q in qc:
        print('QC', 'DAT' if q['dat'] else 'KHONG DAT', json.dumps(q, ensure_ascii=False))
    sys.exit(0 if all(q['dat'] for q in qc) else 2)


if __name__ == '__main__':
    main()
