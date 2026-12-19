#!/usr/bin/env python3
"""Dung phim GNN-001 v5 tu clip + thoai (FFmpeg, 0 credit). Canh nao chua co clip thi bo qua -> ban nhap; du canh -> ban day du.
python dung_gnn001v5.py <thu_muc_clip S01.mp4..> <thu_muc_ra> [font_dir]"""
import json, os, re, subprocess, sys, wave
import numpy as np
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'TAP'); AU = f'{T}/audio_gnn001v5_thoai'; LG = f'{T}/../ASSETS/logo_gana_v1.png'
C, RA = sys.argv[1:3]; FD = sys.argv[3] if len(sys.argv) > 3 else None; os.makedirs(RA + '/tam', exist_ok=True)
# (canh, tu giay, den giay, {id thoai: giay trong canh}) – da xem khung tung clip 19/12
HOOK = [('S08', 2.5, 4.5, {}), ('S15', 2.1, 4.4, {}), ('S10', 2.5, 4.7, {})]
PHIM = [('S01', 0, 2.7, {}),  # sau 2,8 s clip chuyen mo sang canh khac
 ('S02', 0, 5, {'t00': .8}), ('S03', 0, 7, {'t01': .6, 't02': 2.4, 't03': 4.6}), ('S04', 1.5, 5, {'t04': .6}), ('S05', 0, 6.5, {'t05': .5, 't06': 4.0}),
 ('S06', 0, 5, {'t07': .4}), ('S07', 1, 6, {'t08': 1.3}), ('S08', 0, 4.6, {'t09': 1.6}), ('S09', 0, 4.5, {'t10': .9}), ('S10', 0, 6.4, {'t11': .5}),
 ('S11', 0, 5, {'t12': .8}), ('S12', 0, 7.2, {'t13': 1.2, 't14': 4.6}), ('S13', 0, 6, {'t15': 3.2}),
 ('S14', 0, 1.35, {'t16': .1}),  # sau 1,4 s que kem dung lo lung giua troi -> cat sang can canh kem roi
 ('S15', 1.4, 6.6, {}), ('S16', 0, 4.6, {'t17': .6}), ('S17', 0, 6.2, {'t18': .4, 't19': 3.4}), ('S18', 0, 6.2, {'t20': .4, 't21': 3.4}),
 ('S19', 0, 6.6, {'t22': .3, 't23': 3.0, 't24': 4.8}), ('S20', 0, 6.2, {'t25': .5, 't26': 2.9}), ('S21', 0, 3.5, {})]
MAU = {'Na': 'C77DFF', 'Ga': 'FFD60A', 'Bự': 'FF6B6B', 'Tư': '7FD8FF'}
def ch(*a):
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr[-1500:])
    return r.stderr
def clip(s): return next((f'{C}/{s}{h}.mp4' for h in ('', 'b') if os.path.exists(f'{C}/{s}{h}.mp4')), None)
def tim(s): return clip(s) or next((x for x in [f'{C}/khung/{s}.png'] if os.path.exists(x)), None)  # ban nhap: chua co clip thi the tam bang khung
def hoi(f, *a): return subprocess.check_output(['ffprobe', '-v', 'error', *a, '-of', 'csv=p=0', f], text=True).strip()
thoai = {x['id']: x for x in json.load(open(f'{T}/gnn001v5_thoai.json', encoding='utf-8'))}
ds = [(s, a, b, v) for s, a, b, v in HOOK + PHIM if tim(s)]; thieu = [s for s, *_ in PHIM if not clip(s)]
t, cau, files, moc, so_hook = 0.0, [], [], {}, sum(1 for x in HOOK if tim(x[0]))
for i, (s, a, b, v) in enumerate(ds):
    f = f'{RA}/tam/{i:02d}.mkv'; n = round((b - a) * 24); d = n / 24; files.append(f)
    src = tim(s); anh = src.endswith('.png')
    if anh: vao = ['-i', src]; vf = f"scale=2560:-2,zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1280x720:fps=24,drawtext=text='KHUNG TAM':x=24:y=20:fontsize=26:fontcolor=white@0.8:box=1:boxcolor=black@0.4"
    else:
        co = float(hoi(src, '-show_entries', 'format=duration')) - a - .05; k = max(1, d / co)
        if k > 1.35: sys.exit(f'{s}: clip {co:.1f}s khong phu duoc {d:.1f}s')
        vao = ['-ss', str(a), '-i', src]; vf = f'setpts={k:.4f}*PTS,fps=24,scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720'
    tieng = not anh and hoi(src, '-select_streams', 'a', '-show_entries', 'stream=index')
    ch('ffmpeg', '-y', '-v', 'error', *vao, *([] if tieng else ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo']), '-map', '0:v', '-map', '0:a' if tieng else '1:a', '-vf', vf + ',setsar=1', '-frames:v', str(n), '-t', f'{d:.4f}',
       '-af', f'aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{d},afade=t=in:d=0.04,afade=t=out:st={d-.08}:d=0.08', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', f)
    for k, g in v.items(): cau.append((t + g, thoai[k]))
    if i < so_hook: moc['HOOK'] = (0, t + d)
    else: moc[s] = (t, t + d)
    t += d
open(f'{RA}/tam/ds.txt', 'w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in files))
ch('ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{RA}/tam/ds.txt', '-c', 'copy', f'{RA}/tam/hinh.mkv')
# dat thoai theo dung mau am (amix/adelay cua FFmpeg tung lam hut 10 s)
SR = 48000; nen = np.zeros((round(t * SR), 2), np.float32); sub, het0 = [], 0
for g, x in cau:
    m = f"{AU}/{x['id']}.mp3"; e = ch('ffmpeg', '-hide_banner', '-i', m, '-af', 'silencedetect=n=-40dB:d=0.15', '-f', 'null', '-')
    k = float(re.findall(r'silence_start: (\S+)', e)[-1]) + .12
    if g < het0: sys.exit(f"thoai de nhau: {x['id']} {g:.2f} < {het0:.2f}")
    het0 = g + k; sub.append((g, g + k + .25, x))
    y = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', m, '-t', f'{k:.3f}', '-ar', str(SR), '-ac', '2', '-f', 'f32le', '-']), np.float32).reshape(-1, 2)
    r = np.abs(y).max(axis=1); rms = np.sqrt((y[r > .02] ** 2).mean()); y = np.clip(y * min(.14 / rms, 4), -.85, .85)
    i = round(g * SR); y = y[:len(nen) - i]; nen[i:i + len(y)] += y
tv, tho = f'{RA}/tam/thoai.wav', f'{RA}/tam/tieng.wav'
with wave.open(tv, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(nen, -1, 1) * 32767).astype('<i2').tobytes())
nh = f'{RA}/tam/nhac.wav'
if all(k in moc for k in ['HOOK'] + [f'S{i:02d}' for i in range(1, 22)]):
    from nhac_gnn001 import render; render(moc, t, nh)
else: ch('ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-t', f'{t:.3f}', nh); print('CHUA DU CANH -> khong nhac')
# nhac -23 LUFS, tu ha khi co thoai; tieng goc clip 0.4
ch('ffmpeg', '-y', '-v', 'error', '-i', f'{RA}/tam/hinh.mkv', '-i', tv, '-i', nh, '-filter_complex', f'[0:a]volume=0.4[n];[2:a]atrim=0:{t:.3f},loudnorm=I=-23:TP=-4:LRA=14,aresample=48000[m0];[1:a]asplit=3[v][k][k2];[n][k]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=350[nn];[m0][k2]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=450[mm];[nn][v][mm]amix=inputs=3:normalize=0:duration=longest,apad=whole_dur={t:.3f},atrim=0:{t:.3f}[m]', '-map', '[m]', '-ar', '48000', tho)
for f in (tv, tho):
    d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
    if abs(d - t) > .3: sys.exit(f'LOI: {f} dai {d:.1f}s, can {t:.1f}s')
def ts(x): return f'{int(x//3600)}:{int(x//60%60):02d}:{x%60:05.2f}'
def ass(f, w, h, co, le):
    o = f'[Script Info]\nScriptType: v4.00+\nPlayResX: {w}\nPlayResY: {h}\nWrapStyle: 0\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: T,{"Baloo 2" if FD else "DejaVu Sans"},{co},&H00FFFFFF,&H00FFFFFF,&H00201010,&H80000000,-1,0,0,0,100,100,0,0,1,{max(3,co//13)},1,2,40,40,{le},1\n\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n'
    for a, b, x in sub:
        c = MAU[x['who']]; o += f"Dialogue: 0,{ts(a)},{ts(b)},T,,0,0,0,,{{\\c&H{c[4:]}{c[2:4]}{c[:2]}&}}{x['who']}:{{\\c&HFFFFFF&}} {x['text']}\n"
    open(f, 'w', encoding='utf-8').write(o)
ten = 'GNN001_NHAP' if thieu else 'GNN001'; fd = f':fontsdir={FD}' if FD else ''
ln = f'loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000'
ass(f'{RA}/tam/n.ass', 1280, 720, 46, 34); ass(f'{RA}/tam/d.ass', 1080, 1920, 64, 470)
X = ['-c:v', 'libx264', '-crf', '23', '-maxrate', '3800k', '-bufsize', '7600k', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest']
ch('ffmpeg', '-y', '-v', 'error', '-i', f'{RA}/tam/hinh.mkv', '-i', tho, '-i', LG, '-filter_complex', f'[2:v]scale=150:-1[lg];[0:v]ass={RA}/tam/n.ass{fd}[t];[t][lg]overlay=28:22[o]', '-map', '[o]', '-map', '1:a', '-af', ln, *X, f'{RA}/{ten}_16x9.mp4')
ch('ffmpeg', '-y', '-v', 'error', '-i', f'{RA}/tam/hinh.mkv', '-i', tho, '-i', LG, '-filter_complex', f'[2:v]scale=300:-1[lg];[0:v]split[a][b];[a]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,boxblur=12:2,scale=1080:1920,eq=brightness=-0.06[n];[b]scale=1080:-2[v];[n][v]overlay=0:(H-h)/2,ass={RA}/tam/d.ass{fd}[t];[t][lg]overlay=(W-w)/2:250[o]', '-map', '[o]', '-map', '1:a', '-af', ln, *X, f'{RA}/{ten}_9x16.mp4')
print(f'XONG {t:.1f}s, {len(cau)} cau, thieu: {thieu}')
