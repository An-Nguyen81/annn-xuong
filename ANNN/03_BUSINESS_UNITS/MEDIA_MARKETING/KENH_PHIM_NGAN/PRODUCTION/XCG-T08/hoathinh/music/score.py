"""Nhạc gốc XÓM CẢNH GIÁC T1 — tổng hợp hoàn toàn bằng numpy (không sample).
Đọc CUES trong story.js, mỗi cue một "ban nhạc" riêng; giữa các cue là cắt cứng (im lặng = punchline).
Chạy: python music/score.py   → music/score.wav (48 kHz stereo, dài đúng DUR)"""
import os, re, sys, numpy as np, soundfile as sf
from scipy.signal import lfilter
LIB = os.environ.get('LIB', r'C:/Users/An Nguyen/lemo-opuscar'); sys.path.insert(0, LIB)
from core.audio.sfx import SR, add, limit, lp, hp, bp, noise, t_

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(ROOT, 'story.js'), encoding='utf-8').read()
DUR = float(re.search(r'DUR = ([\d.]+)', src).group(1))
cue_src = src[src.index('export const CUES'):src.index('export const AMB')]
CUES = [(float(a), b, float(c)) for a, b, c in re.findall(r"\[([\d.]+), '(\w+)', (\d+)\]", cue_src)]
rng = np.random.default_rng(3)

MAJ, MIN = [0, 2, 4, 5, 7, 9, 11], [0, 2, 3, 5, 7, 8, 10]
mf = lambda m: 440 * 2 ** ((m - 69) / 12)
def deg(root, sc, d, octv=0): o, i = divmod(int(d), 7); return root + sc[i] + 12 * (o + octv)
def triad(root, sc, d, octv=0): return [deg(root, sc, d + k, octv) for k in (0, 2, 4)]

# —— dao động & bao hình ——
def osc(kind, f, d):
    tt = t_(d); w = 2 * np.pi * f * tt; nmax = int(max(1, min(24, 9000 / f)))
    if kind == 'sine': return np.sin(w)
    if kind == 'sq': return sum(np.sin(n * w) / n for n in range(1, nmax + 1, 2)) * .8
    if kind == 'saw': return sum(np.sin(n * w) / n for n in range(1, nmax + 1)) * .6
    if kind == 'tri': return sum(((-1) ** ((n - 1) // 2)) * np.sin(n * w) / n ** 2 for n in range(1, min(nmax, 13) + 1, 2))
    if kind == 'organ': return np.sin(w) + .5 * np.sin(2 * w) + .3 * np.sin(3 * w) + .15 * np.sin(4 * w)
    if kind == 'mar': return np.sin(w) + .25 * np.sin(3.93 * w) * np.exp(-tt / .05)
    raise ValueError(kind)
def env(d, a=.005, dec=.1, sus=.6, rel=.08):
    tt = t_(d + rel)
    e = np.where(tt < a, tt / max(a, 1e-4), sus + (1 - sus) * np.exp(-(tt - a) / max(dec, 1e-3)))
    return e * np.where(tt > d, np.clip(1 - (tt - d) / rel, 0, 1), 1)
def note(kind, m, d, v=1., a=.005, dec=.1, sus=.6, rel=.08, lpf=None, det=0):
    x = osc(kind, mf(m), d + rel)
    if det: x = .5 * x + .5 * osc(kind, mf(m + det), d + rel)
    x = x * env(d, a, dec, sus, rel)
    return (lp(x, lpf) if lpf else x) * v

# —— trống ——
def kick(v=1.):
    tt = t_(.35); f = 48 + 120 * np.exp(-tt / .03); return np.sin(np.cumsum(2 * np.pi * f / SR)) * np.exp(-tt / .17) * v
def snare(v=1.):
    tt = t_(.25); return (bp(noise(.25), 1500, 7000) * .55 * np.exp(-tt / .08) + np.sin(2 * np.pi * 185 * tt) * np.exp(-tt / .05) * .5) * v
def hat(v=1., op=False):
    d = .22 if op else .06; tt = t_(d); return hp(noise(d), 7000) * np.exp(-tt / (.1 if op else .022)) * v * .45
def rim(v=1.): tt = t_(.06); return (np.sin(2 * np.pi * 1700 * tt) * .5 + hp(noise(.06), 3000) * .4) * np.exp(-tt / .012) * v
def shaker(v=1.): tt = t_(.09); return bp(noise(.09), 4000, 11000) * np.sin(np.pi * tt / .09) ** 2 * v * .35
def timp(m, v=1.): tt = t_(1.2); return (np.sin(2 * np.pi * mf(m) * tt) + .4 * np.sin(2 * np.pi * mf(m) * 1.5 * tt)) * np.exp(-tt / .45) * v + lp(noise(1.2), 300) * np.exp(-tt / .05) * v * .3

# —— giọng chính liền mạch (theremin / huýt sáo / kazoo) ——
def lead(notes, length, kind='theremin', glide=.05, vib=(5.6, .3)):
    n = int(length * SR); notes = sorted(notes)
    if not notes: return np.zeros(n)
    fm = np.full(n, float(notes[0][2])); am = np.zeros(n)
    for i, (t0, d, m, v) in enumerate(notes):
        s = int(t0 * SR); e2 = int(notes[i + 1][0] * SR) if i + 1 < len(notes) else n
        fm[s:e2] = m; am[s:min(n, int((t0 + d * .92) * SR))] = v
    a = np.exp(-1 / (glide * SR)); fm = lfilter([1 - a], [1, -a], fm - fm[0]) + fm[0]
    b = np.exp(-1 / (.012 * SR)); am = lfilter([1 - b], [1, -b], am)
    tt = np.arange(n) / SR; fm = fm + vib[1] * np.sin(2 * np.pi * vib[0] * tt) * (.6 + .4 * np.sin(2 * np.pi * .3 * tt))
    ph = np.cumsum(2 * np.pi * mf(fm) / SR)
    if kind == 'theremin': x = np.sin(ph) + .2 * np.sin(2 * ph) + .07 * np.sin(3 * ph)
    elif kind == 'whistle': x = np.sin(ph) + bp(rng.standard_normal(n), 2000, 6000) * .04
    elif kind == 'kazoo':
        x = sum(np.sin(k * ph) / k for k in range(1, 14)); x = np.tanh(2.2 * x)
        x = bp(x, 450, 3200) + .6 * bp(x, 900, 1300)
    else: raise ValueError(kind)
    return x * am

# —— giai điệu (độ trong thang âm, mỗi ô nhịp: (phách, độ dài, bậc)) ——
THEME = [[(0, .5, 2), (.5, .5, 4), (1, 1, 5), (2, 1, 4), (3, .5, 2), (3.5, .5, 4)],
         [(0, 1, 3), (1, .5, 2), (1.5, .5, 1), (2, 2, 0)],
         [(0, .5, 5), (.5, .5, 5), (1, 1, 4), (2, .5, 2), (2.5, .5, 4), (3, 1, 5)],
         [(0, 1.5, 4), (1.5, .5, 3), (2, 2, 1)]]
# nhạc hề: bán cung (semitone so với chủ âm)
CIRCUS = [[(0, .25, 7), (.25, .25, 6), (.5, .5, 7), (1, .25, 9), (1.25, .25, 8), (1.5, .5, 9), (2, .5, 12), (2.5, .5, 11), (3, 1, 7)],
          [(0, .25, 5), (.25, .25, 4), (.5, .5, 5), (1, .5, 7), (1.5, .5, 5), (2, .5, 4), (2.5, .5, 2), (3, 1, 0)],
          [(0, .5, 7), (.5, .5, 7), (1, .25, 9), (1.25, .25, 10), (1.5, .5, 11), (2, 1, 12), (3, .5, 7), (3.5, .5, 4)],
          [(0, .5, 5), (.5, .5, 2), (1, .5, 7), (1.5, .5, -1), (2, 1.5, 0)]]
WOBBLE = [[(0, .5, 12), (.5, .5, 13), (1, .5, 12), (1.5, .5, 13), (2, .5, 15), (2.5, .5, 13), (3, 1, 12)]]

STY = {
    'hook':    dict(root=62, sc=MIN, prog=[0, 5, 3, 4], layers={'pad': .55, 'pluckhi': .35}),
    'theme':   dict(root=60, sc=MAJ, prog=[0, 5, 3, 4], layers={'drums': .8, 'bass': .7, 'stabs': .4, 'arp': .16, 'lead': ('theremin', THEME, .5, 'deg')}),
    'sitcom':  dict(root=65, sc=MAJ, prog=[0, 4, 5, 3], layers={'drumsLite': .5, 'bassWalk': .55, 'marimba': .35}),
    'walk':    dict(root=65, sc=MAJ, prog=[0, 5, 3, 4], layers={'drumsLite': .5, 'bassWalk': .55, 'marimba': .25, 'lead': ('whistle', THEME, .32, 'deg')}),
    'sneaky':  dict(root=50, sc=MIN, prog=[0, 0, 3, 4], layers={'sneakBass': .7, 'hatOff': .35, 'pizz': .3}),
    'lapse':   dict(root=65, sc=MAJ, prog=[0, 3, 4, 0], layers={'musicbox': .35, 'hatOff': .25, 'bassWalk': .35}),
    'tense':   dict(root=57, sc=MIN, prog=[0, 0, 5, 4], layers={'pulse': .5, 'timp': .55, 'stacc': .28}),
    'tense2':  dict(root=57, sc=MIN, prog=[0, 5, 0, 4], layers={'pulse': .55, 'timp': .6, 'stacc': .32}),
    'alarm':   dict(root=62, sc=MIN, prog=[0, 0, 6, 4], layers={'drums': .7, 'pulse': .5, 'brass': .35, 'lead': ('theremin', WOBBLE, .35, 'semi')}),
    'resolve': dict(root=67, sc=MAJ, prog=[0, 4, 5, 3], soft=220.8, layers={'drums': .65, 'bass': .6, 'brass': .3, 'pad': .3, 'lead': ('theremin', THEME, .42, 'deg')}),
    'clown':   dict(root=58, sc=MAJ, prog=[0, 4, 0, 4], layers={'oompah': .75, 'drumsCircus': .55, 'stabsOff': .35, 'lead': ('kazoo', CIRCUS, .45, 'semi')}),
    'warm':    dict(root=65, sc=MAJ, prog=[0, 5, 3, 4], layers={'pad': .35, 'marimba': .3, 'bassWalk': .35}),
    'warm2':   dict(root=65, sc=MAJ, prog=[0, 5, 3, 4], layers={'pad': .3, 'marimba': .25, 'bassWalk': .45, 'drumsLite': .4, 'lead': ('whistle', THEME, .3, 'deg')}),
    'lesson':  dict(root=60, sc=MAJ, prog=[0, 3, 5, 4], layers={'pad': .32, 'marimbaArp': .3}),
    'outro':   dict(root=60, sc=MAJ, prog=[0, 5, 3, 4], layers={'drums': .8, 'bass': .7, 'stabs': .4, 'lead': ('theremin', THEME, .5, 'deg')}),
}

def render_cue(name, bpm, t0, t1):
    S = STY[name]; L = t1 - t0; n = int(L * SR); buf = np.zeros((n + SR * 2, 2))
    root, sc, prog = S['root'], S['sc'], S['prog']; bt = 60 / bpm; bar = 4 * bt; nb = int(np.ceil(L / bar))
    soft = S.get('soft'); quiet = lambda tt: (soft is not None and t0 + tt >= soft)
    for layer, g in S['layers'].items():
        if layer == 'lead':
            kind, mel, gg, mode = g; notes = []
            for b in range(nb):
                for (be, du, d) in mel[b % len(mel)]:
                    tt = b * bar + be * bt
                    if tt >= L: continue
                    m = deg(root, sc, d, 1) if mode == 'deg' else root + 12 + d
                    notes.append((tt, du * bt, m, .55 if quiet(tt) else 1.))
            x = lead(notes, L + 1, kind); add(buf, x, 0, gg, .12); continue
        for b in range(nb):
            ch = triad(root, sc, prog[b % len(prog)]); r = ch[0]; tb = b * bar
            if tb >= L: break
            q = .45 if quiet(tb) else 1.
            def put(x, beat, gain=1., pan=0.):
                if tb + beat * bt < L: add(buf, x, tb + beat * bt, g * gain * q, pan)
            if layer == 'drums':
                if quiet(tb): continue
                for k in (0, 2, 2.5): put(kick(), k, 1)
                for k in (1, 3): put(snare(), k, .8)
                for k in range(8): put(hat(), k / 2, .5 if k % 2 else .7, .3)
                if b % 4 == 3: put(hat(1, True), 3.5, .6, .3)
            elif layer == 'drumsLite':
                for k in (0, 2): put(kick(.6), k)
                for k in (1, 3): put(rim(), k, .5, -.2)
                for k in range(8): put(shaker(), k / 2, .6 if k % 2 else .9, .35)
            elif layer == 'drumsCircus':
                for k in (0, 2): put(kick(), k)
                for k in (1, 3): put(snare(), k, .7); put(hat(1, True), k, .3, .3)
            elif layer == 'hatOff':
                for k in range(4): put(hat(), k + .5, .8, .3)
            elif layer == 'bass':
                for k, m in ((0, r), (1.5, r), (2, r), (3, r + 7), (3.5, r + 12)):
                    put(note('sq', m - 24, bt * .45, 1, dec=.12, sus=.5, lpf=900), k)
            elif layer == 'bassWalk':
                nxt = triad(root, sc, prog[(b + 1) % len(prog)])[0]
                for k, m in enumerate((r, ch[1], ch[2], nxt - 1)): put(note('tri', m - 24, bt * .8, 1.1, dec=.2, sus=.5), k)
            elif layer == 'sneakBass':
                pat = (0, 3, 5, 6) if b % 2 == 0 else (7, 6, 5, 3)
                for k, s_ in enumerate(pat): put(note('tri', r - 12 + s_, bt * .35, 1.2, dec=.06, sus=.3), k)
                put(note('tri', r - 12, bt * .3, .6, dec=.05, sus=.3), 2.5)
            elif layer == 'pizz':
                for k, i in ((0.5, 2), (1.5, 1), (3, 2)): put(note('sine', ch[i] + 12, .14, 1, dec=.05, sus=0, rel=.05), k, 1, .4)
            elif layer == 'oompah':
                for k, m in ((0, r - 24), (2, r - 17)): put(note('saw', m, bt * .7, 1, a=.02, dec=.2, sus=.6, lpf=500), k)
            elif layer in ('stabs', 'stabsOff'):
                beats = (.5, 1.5, 2.5, 3.5) if layer == 'stabs' else (1, 3)
                for k in beats:
                    for m in ch: put(note('organ', m, bt * .25, .33, dec=.05, sus=.4, rel=.04), k, 1, -.25)
            elif layer == 'arp':
                for k in range(16): put(note('sq', ch[k % 3] + 12 * (1 + (k // 3) % 2), bt * .22, 1, dec=.04, sus=.2, rel=.03, lpf=3500), k / 4, 1, .4 if k % 2 else -.4)
            elif layer == 'marimba':
                for k, i in ((0, 0), (1, 2), (1.5, 1), (2.5, 2), (3, 0)): put(note('mar', ch[i] + 12, .3, 1, a=.002, dec=.12, sus=0, rel=.15), k, 1, .2)
            elif layer == 'marimbaArp':
                for k in range(8): put(note('mar', ch[k % 3] + 12 + (12 if k in (3, 7) else 0), .3, 1, a=.002, dec=.15, sus=0, rel=.2), k / 2, .9 if k % 2 else 1, -.15)
            elif layer == 'musicbox':
                for k in range(8): put(note('mar', ch[(k * 2) % 3] + 24, .25, 1, a=.001, dec=.2, sus=0, rel=.25), k / 2, 1, .3)
            elif layer == 'pluckhi':
                for k in range(4): put(note('sine', ch[k % 3] + 24 + (k // 3) * 12, .2, 1, a=.002, dec=.3, sus=0, rel=.3), k, 1, (-1) ** k * .4)
            elif layer == 'pad':
                for m in ch: put(note('saw', m, bar, .3, a=.4, dec=1., sus=.8, rel=.6, lpf=1100, det=.12), 0, 1, -.1)
            elif layer == 'brass':
                for half in (0, 2):
                    for m in ch: put(note('saw', m, bt * 1.7, .3, a=.03, dec=.3, sus=.7, rel=.12, lpf=1900, det=.08), half, 1, .15)
            elif layer == 'pulse':
                for k in range(8): put(note('saw', r - 12, bt * .3, 1, dec=.05, sus=.3, rel=.04, lpf=650), k / 2)
            elif layer == 'timp':
                put(timp(r - 24), 0, 1)
                if b % 4 == 3:
                    for k in range(8): put(timp(r - 24, .35 + k * .06), 2 + k / 4)
            elif layer == 'stacc':
                for k in (0, 1.5, 2.5):
                    for m in ch: put(note('saw', m + 12, .12, .3, dec=.04, sus=.2, rel=.05, lpf=2600), k, 1, .3)
    out = buf[:n]
    fi, fo = int(.01 * SR), int(.06 * SR)
    out[:fi] *= np.linspace(0, 1, fi)[:, None]; out[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return out

mix = np.zeros((int(DUR * SR), 2))
for i, (t0, name, bpm) in enumerate(CUES):
    t1 = CUES[i + 1][0] if i + 1 < len(CUES) else DUR
    if name == 'silence' or bpm <= 0: continue
    seg = render_cue(name, bpm, t0, t1)
    if name == 'outro': seg[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))[:, None]
    add(mix, seg[:, 0], t0, 1, -1); add(mix, seg[:, 1], t0, 1, 1)
    print(f'{name:8s} {t0:6.1f}-{t1:6.1f}  peak {np.abs(seg).max():.2f}')
mix = np.stack([limit(mix[:, 0] / (np.abs(mix).max() + 1e-9) * .95), limit(mix[:, 1] / (np.abs(mix).max() + 1e-9) * .95)], 1)
sf.write(os.path.join(HERE, 'score.wav'), mix.astype(np.float32), SR)
print('score.wav', mix.shape[0] / SR, 's')
