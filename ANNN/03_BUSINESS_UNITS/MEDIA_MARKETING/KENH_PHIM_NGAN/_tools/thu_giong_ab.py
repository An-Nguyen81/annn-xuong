"""Nghe thử A/B giọng: edge-tts (đang dùng) vs VieNeu-TTS cho vài câu của một tập.
Ra 1 file mp3: [tiếng bíp] câu X bản edge → câu X bản VieNeu → ... để An nghe so sánh nhanh.
Dùng: python thu_giong_ab.py <hoathinh> <out.mp3> [L14 L15 L32 ...]
"""
import json, os, subprocess, sys, tempfile, asyncio
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tts_vieneu as tv


def sh(*a): subprocess.run(list(a), check=True)


async def edge(text, voice, rate, pitch, out):
    import edge_tts
    await edge_tts.Communicate(text, voice, rate=rate or '+0%', pitch=pitch or '+0Hz').save(out)


def main():
    hd, out = sys.argv[1], sys.argv[2]
    want = sys.argv[3:] or ['L00', 'L01', 'L02', 'L14', 'L15', 'L32']
    lines = {l['id']: l for l in json.load(open(os.path.join(hd, 'lines_vi.json'), encoding='utf-8'))}
    cast = dict(tv.CAST)
    cp = os.path.join(hd, 'cast_vieneu.json')
    if os.path.exists(cp):
        for k, val in json.load(open(cp, encoding='utf-8')).items():
            if not k.startswith('_'): cast[k] = (val, cast.get(k, (val, 120))[1])
    from vieneu import Vieneu
    v = Vieneu()
    print('Giọng VieNeu có sẵn:'); [print('  ', l, '|', i) for l, i in v.list_preset_voices()]
    t = tempfile.mkdtemp(); parts = []
    beep = os.path.join(t, 'beep.wav'); gap = os.path.join(t, 'gap.wav')
    sh('ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'sine=f=880:d=0.15', '-ar', '48000', '-ac', '1', beep)
    sh('ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono', '-t', '0.6', gap)
    for i in want:
        l = lines[i]; text = l.get('say') or l['text']
        e_mp3, e = os.path.join(t, i + '_e.mp3'), os.path.join(t, i + '_e.wav')
        asyncio.run(edge(text, l['voice'], l.get('rate'), l.get('pitch'), e_mp3))
        sh('ffmpeg', '-y', '-v', 'error', '-i', e_mp3, '-ar', '48000', '-ac', '1', e)
        name, base = cast.get(l['who'], ('Hải Đăng', 120))
        vid = tv.resolve(v, name)
        r, n = os.path.join(t, i + '_vr.wav'), os.path.join(t, i + '_v.wav')
        v.save(v.infer(text, voice=vid), r)
        tv.fx(r, n, tv.num(l.get('rate'), '%'), tv.num(l.get('pitch'), 'Hz'), base)
        print(f'{i} {l["who"]}: "{text}"  edge={tv.dur(e):.2f}s  vieneu({name})={tv.dur(n):.2f}s')
        parts += [beep, e, gap, n, gap, gap]
    lst = os.path.join(t, 'l.txt')
    open(lst, 'w').write('\n'.join(f"file '{p}'" for p in parts))
    sh('ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-ar', '48000', '-ac', '1', '-b:a', '128k', out)
    print('ra:', out)


if __name__ == '__main__':
    main()
