"""Mix cuối: giọng (voices/) + SFX tổng hợp theo events.json + nền môi trường + nhạc (music/score.wav, nén ~−7 dB khi có thoại).
Chạy: python mix.py  → mix.wav (48 kHz stereo). Độ to −14 LUFS do mux.sh chuẩn hoá."""
import os, sys, json, numpy as np, soundfile as sf
from scipy.signal import lfilter
LIB = os.environ.get('LIB', r'C:/Users/An Nguyen/lemo-opuscar'); sys.path.insert(0, LIB)
from core.audio.sfx import (SR, t_, env_exp, bp, lp, hp, noise, norm, brown, click, clack, whoosh, creak, thump, step,
                            ding, pop, heartbeat, compress, limit, add)
HERE = os.path.dirname(os.path.abspath(__file__))
E = json.load(open(os.path.join(HERE, 'events.json'))); DUR = E['dur']; EV = E['ev']
DURS = json.load(open(os.path.join(HERE, 'voices', 'dur.json')))
N = int(DUR * SR); rng = np.random.default_rng(5)
vox, sfx, amb = (np.zeros((N, 2)) for _ in range(3))
sine = lambda f, d: np.sin(2 * np.pi * f * t_(d))
def sweep(f0, f1, d, kind='sine'):
    f = np.geomspace(f0, f1, len(t_(d))); ph = np.cumsum(2 * np.pi * f / SR)
    return np.sin(ph) if kind == 'sine' else np.sign(np.sin(ph)) * .6 if kind == 'sq' else sum(np.sin(k * ph) / k for k in range(1, 10))
def fcurve(fs, d):   # đường tần số nội suy từ các điểm (t tỉ lệ, f)
    tt = np.linspace(0, 1, len(t_(d))); f = np.interp(tt, [a for a, _ in fs], [b for _, b in fs]); return np.cumsum(2 * np.pi * f / SR)

# —— thư viện SFX ——
def s_bark(v=1.):
    d = .22; ph = fcurve([(0, 520), (.25, 700), (1, 330)], d); x = sum(np.sin(k * ph) / k for k in range(1, 12))
    x = np.tanh(3 * x) + bp(noise(d), 600, 3000) * .5; e = np.sin(np.pi * np.clip(t_(d) / d, 0, 1)) ** .6
    return norm(bp(x, 350, 3500) * e) * v
def s_boing(v=1.):
    d = .7; tt = t_(d); f = 180 * (1 + .35 * np.sin(2 * np.pi * 9 * tt) * np.exp(-tt / .25)) * (1 + tt * .8)
    return np.sin(np.cumsum(2 * np.pi * f / SR)) * np.exp(-tt / .3) * v
def padto(x, n): return np.pad(x, (0, max(0, n - len(x))))[:n]
def s_hit(v=1.):
    d = 1.4; tt = t_(d); x = sum(np.sin(2 * np.pi * f * tt) for f in (73.4, 110, 146.8, 220, 293.7)) * np.exp(-tt / .5)
    return norm(lp(x, 2500) + padto(thump(1, 45), len(tt))) * v
def s_slurp(v=1.):
    d = .6; tt = t_(d); x = bp(noise(d), 500, 1800) * (.5 + .5 * np.sin(2 * np.pi * 14 * tt)) ; return norm(x * np.sin(np.pi * tt / d)) * v * .5
def s_shimmer(v=1., d=1.4):
    out = np.zeros(len(t_(d)))
    for k in range(14):
        at = rng.random() * d * .7; f = rng.choice([2093, 2349, 2637, 3136, 3520, 4186]); n = min(len(out) - int(at * SR), int(.6 * SR))
        if n > 0: out[int(at * SR):int(at * SR) + n] += np.sin(2 * np.pi * f * t_(.6)[:n]) * np.exp(-t_(.6)[:n] / .15)
    return norm(out) * v * .6
def s_whip(v=1.): x = whoosh(.22, 1.); return hp(x, 900) * v
def s_gulp(v=1.):
    d = .18; tt = t_(d); return (sweep(320, 110, d) * np.sin(np.pi * tt / d) + padto(click(.6, .4), len(tt))) * v
def s_crackle(d=.35, v=1.): x = hp(noise(d), 2000) * (rng.random(len(t_(d))) > .97) * 4; return lp(x, 7000) * v * .5
def s_chew(v=1.):
    out = np.zeros(int(1.2 * SR))
    for k in range(4): add2(out, bp(noise(.12), 300, 1500) * np.sin(np.pi * t_(.12) / .12), .28 * k, .4)
    return out * v
def add2(buf, x, at, g=1.): s = int(at * SR); e = min(len(buf), s + len(x)); buf[s:e] += x[:e - s] * g
def s_clap(v=1.):
    out = np.zeros(int(.3 * SR))
    for k in range(3): add2(out, bp(noise(.08), 900, 5000) * np.exp(-t_(.08) / .015), .011 * k, 1)
    return out * v
def s_splat(v=1.): d = .35; tt = t_(d); return (lp(noise(d), 1400) * np.exp(-tt / .06) * .8 + padto(thump(.6, 90), len(tt))) * v
def s_kazoo(v=1.):   # wah-wah-wah-waaa
    out = np.zeros(int(2.2 * SR)); seq = [(0, .35, 311), (.4, .35, 293), (.8, .35, 277), (1.2, .9, 262)]
    for at, d, f in seq:
        tt = t_(d); ph = np.cumsum(2 * np.pi * f * (1 + .02 * np.sin(2 * np.pi * 6 * tt) * (tt > .3)) / SR)
        x = np.tanh(2 * sum(np.sin(k * ph) / k for k in range(1, 12))); x = bp(x, 400, 3000) * np.minimum(1, tt / .03) * np.minimum(1, (d - tt) / .05)
        add2(out, x, at)
    return norm(out) * v
def s_pour(v=1., d=1.6): tt = t_(d); x = bp(noise(d), 700, 3200) * (.6 + .4 * np.sin(2 * np.pi * 7 * tt + 3 * np.sin(2 * np.pi * 1.3 * tt))); return norm(x * np.minimum(1, tt / .1) * np.minimum(1, (d - tt) / .3)) * v * .5
def s_growl(v=1., d=1.4): tt = t_(d); x = bp(brown(d), 90, 500) * (.6 + .4 * np.sin(2 * np.pi * 28 * tt)); return norm(x * np.minimum(1, tt / .15) * np.minimum(1, (d - tt) / .2)) * v * .8
def s_snore(v=1., d=10.):
    tt = t_(d); m = np.clip(np.sin(2 * np.pi * tt / 2.6), 0, 1) ** 2; x = bp(noise(d), 90, 700) * m * (1 + .5 * np.sin(2 * np.pi * 30 * tt)); return norm(x) * v * .35
def s_bell(v=1., d=3.):
    tt = t_(d); x = sum(a * np.sin(2 * np.pi * f * tt) for f, a in ((1180, 1), (2750, .5), (3620, .35), (4900, .2)))
    am = .55 + .45 * np.sign(np.sin(2 * np.pi * 19 * tt)); return norm(x * am * np.minimum(1, (d - tt) / .4)) * v * .7
def s_horn(v=1.): d = .38; tt = t_(d); x = np.sign(np.sin(2 * np.pi * 415 * tt)) + np.sign(np.sin(2 * np.pi * 523 * tt)); return lp(x, 2800) * np.minimum(1, (d - tt) / .03) * v * .25
def s_beep(v=1.): return sine(1850, .09) * v * .4
def s_buzz(v=1.): return lp(np.sign(np.sin(2 * np.pi * 110 * t_(.55))), 1500) * v * .3
def s_alarm(v=1.):
    out = np.zeros(int(2.2 * SR))
    for k in range(8): add2(out, lp(np.sign(np.sin(2 * np.pi * (880 if k % 2 == 0 else 660) * t_(.25))), 3000) * .3, k * .26)
    return out * v
def s_radio(v=1.): d = .28; return (bp(noise(d), 1000, 4000) * np.exp(-t_(d) / .1) * .6 + np.pad(sine(1400, .06), (0, int((d - .06) * SR)))[:len(t_(d))] * .3) * v
def s_jump(v=1.): d = .35; return sweep(400, 1500, d) * np.sin(np.pi * t_(d) / d) * v * .5
def s_kick(v=1.): return clack(.8, 1) * v
def s_putt(v=1.):
    out = np.zeros(int(.8 * SR))
    for k in range(5): add2(out, lp(noise(.07), 400) * np.exp(-t_(.07) / .02) * (1 - k * .15), .13 * k)
    return out * v
def s_slide(v=1., d=2.2): return np.sin(fcurve([(0, 700), (.18, 1900), (.55, 1500), (1, 260)], d)) * np.minimum(1, t_(d) / .05) * v * .45
def s_thud(v=1.): return (thump(1, 52) + lp(noise(len(thump(1, 52)) / SR), 300) * np.exp(-t_(len(thump(1, 52)) / SR) / .05) * .4) * v
def s_twinkle(v=1., d=2.6):
    out = np.zeros(len(t_(d)))
    for k in range(int(d * 5)): add2(out, sine(2600 + 400 * (k % 4), .25) * np.exp(-t_(.25) / .07), k * .2)
    return out * v * .35
def s_rip(v=1.): d = .4; tt = t_(d); return bp(noise(d), 1800, 7000) * (rng.random(len(tt)) > .5) * np.minimum(1, (d - tt) / .1) * v * .5
def s_roll(v=1., d=1.4): tt = t_(d); x = lp(brown(d), 200) + s_crackle(d, .6) ; return norm(x) * np.minimum(1, (d - tt) / .2) * v * .6
def s_bonk(v=1.): d = .35; tt = t_(d); return (np.sin(2 * np.pi * 310 * tt) + .5 * np.sin(2 * np.pi * 740 * tt)) * np.exp(-tt / .06) * v
def s_swish(v=1.): d = .3; tt = t_(d); return bp(noise(d), 1200, 6000) * np.sin(np.pi * tt / d) ** 2 * v * .6
def s_gasp(v=1.): d = .5; tt = t_(d); return bp(noise(d), 500, 1800) * np.sin(np.pi * tt / d) * v * .4
def s_siren(v=1., d=5.):
    tt = t_(d); f = 950 + 420 * np.sin(2 * np.pi * tt / 1.1); x = np.sin(np.cumsum(2 * np.pi * f / SR)); x = x + .3 * np.sign(x)
    return lp(x, 3500) * np.clip(tt / d * 1.4, .2, 1) * np.minimum(1, (d - tt) / .5) * v * .4
def s_brake(v=1.): d = .7; tt = t_(d); return (np.sin(2 * np.pi * 2350 * tt) * .5 + bp(noise(d), 1500, 5000) * .3) * np.minimum(1, tt / .05) * np.minimum(1, (d - tt) / .1) * v * .4
def s_stab(v=1.): d = .5; tt = t_(d); x = sum(np.sin(k * 2 * np.pi * f * tt) / k for f in (220, 261.6, 329.6, 440) for k in range(1, 7)); return norm(lp(x, 4000) * np.exp(-tt / .15)) * v
def s_swirl(v=1.): d = .8; tt = t_(d); return (hp(whoosh(d, 1.), 300) * .8 + np.sin(fcurve([(0, 300), (1, 1600)], d)) * np.sin(np.pi * tt / d) * .25) * v
def s_pop(v=1.): return pop(v)
def s_tick(v=1.): return click(1.6, v)
def s_tic(v=1.): return click(1., v)

LIBFX = {'heart': lambda e: heartbeat(e.get('v', 1)), 'whoosh': lambda e: whoosh(.35, e.get('v', 1)), 'hit': lambda e: s_hit(1),
         'boing': lambda e: s_boing(e.get('v', 1)), 'bark': lambda e: s_bark(e.get('v', 1)), 'pop': lambda e: s_pop(.8),
         'step': lambda e: step(e.get('v', 1)) * .7, 'stepHeavy': lambda e: (thump(.6, 62) + padto(step(.6), len(thump(.6, 62)))) * e.get('v', 1),
         'slurp': lambda e: s_slurp(), 'shimmer': lambda e: s_shimmer(), 'ting': lambda e: ding(.6), 'whip': lambda e: s_whip(),
         'gulp': lambda e: s_gulp(), 'peelOpen': lambda e: s_crackle(.35, 1), 'chew': lambda e: s_chew(), 'tic': lambda e: s_tic(.7),
         'clap': lambda e: s_clap(), 'splat': lambda e: s_splat(), 'kazoo': lambda e: s_kazoo(.9), 'pour': lambda e: s_pour(),
         'growl': lambda e: s_growl(1, e.get('d', 1.4)), 'tick': lambda e: s_tick(e.get('v', 1)), 'snore': lambda e: s_snore(1, e.get('d', 10)),
         'bell': lambda e: s_bell(1, e.get('d', 3)), 'creak': lambda e: creak(e.get('v', 1)), 'horn': lambda e: s_horn(),
         'beep': lambda e: s_beep(), 'buzz': lambda e: s_buzz(), 'alarm': lambda e: s_alarm(), 'shake': lambda e: thump(.9, 42),
         'radio': lambda e: s_radio(e.get('v', 1)), 'jump': lambda e: s_jump(), 'kick': lambda e: s_kick(), 'putt': lambda e: s_putt(),
         'slide': lambda e: s_slide(1, e.get('d', 2.2)), 'thud': lambda e: s_thud(e.get('v', 1)), 'twinkle': lambda e: s_twinkle(1, e.get('d', 2.6)),
         'rip': lambda e: s_rip(), 'roll': lambda e: s_roll(1, e.get('d', 1.4)), 'bonk': lambda e: s_bonk(), 'swish': lambda e: s_swish(),
         'gasp': lambda e: s_gasp(), 'siren': lambda e: s_siren(1, e.get('d', 5)), 'brake': lambda e: s_brake(), 'stab': lambda e: s_stab(.9),
         'aww': lambda e: s_shimmer(.5), 'swirl': lambda e: s_swirl(.8)}
GAIN = {'heart': .9, 'step': .35, 'stepHeavy': .5, 'tick': .35, 'bark': .75, 'hit': .9, 'siren': .7, 'bell': .55, 'alarm': .5, 'snore': .5, 'swirl': .6}
PAN = {'horn': -.3, 'siren': -.5, 'bark': .2}

# —— giọng ——
TARGET = .085
vo_spans = []
for e in EV:
    if e['type'] != 'vo': continue
    y, sr = sf.read(os.path.join(HERE, 'voices', e['id'] + '.wav')); y = y if y.ndim == 1 else y.mean(1)
    y = compress(y, .22, 3.0); act = y[np.abs(y) > .02]; r = np.sqrt((act ** 2).mean()) if len(act) else .1
    y = y * TARGET / r
    if e['id'] in ('L35', 'L35b'): y = y * .85
    # phòng nhỏ: 2 phản xạ sớm
    y = y + .12 * np.pad(y, (int(.013 * SR), 0))[:len(y)] + .07 * np.pad(y, (int(.029 * SR), 0))[:len(y)]
    add(vox, y, e['t'], 1, 0); vo_spans.append((e['t'], e['t'] + len(y) / SR))

# —— SFX ——
for e in EV:
    f = LIBFX.get(e['type'])
    if f is None: continue
    x = np.asarray(f(e), dtype=float); add(sfx, x, e['t'], GAIN.get(e['type'], .75), PAN.get(e['type'], 0))

# —— nền môi trường ——
def bed(kind, d):
    tt = t_(d)
    if kind == 'crowd': x = bp(noise(d), 300, 2800) * (.6 + .4 * lp(rng.standard_normal(len(tt)), 3) * 30); return norm(x) * .05
    if kind == 'kids': x = bp(noise(d), 400, 3500) * (.5 + .5 * np.abs(lp(rng.standard_normal(len(tt)), 4) * 40)); return norm(x) * .07
    if kind == 'kitchen': return norm(lp(brown(d), 120) + .2 * sine(100, d)) * .025
    if kind in ('alley', 'yard'):
        x = norm(lp(brown(d), 300)) * .02
        for k in range(int(d / 1.7)):
            at = rng.random() * (d - .4); ch = np.sin(fcurve([(0, 3200), (.5, 4200), (1, 3000)], .12)) * np.sin(np.pi * t_(.12) / .12)
            for j in range(3): add2(x, ch * .035, at + j * .14)
        return x
    if kind == 'noon': return norm(hp(noise(d), 4500) * (.5 + .5 * np.sin(2 * np.pi * 42 * tt)) * (.6 + .4 * np.sin(2 * np.pi * .15 * tt))) * .02 + norm(lp(brown(d), 250)) * .025
    if kind in ('traffic', 'street'): return norm(lp(brown(d), 220) + .3 * bp(noise(d), 200, 900)) * (.06 if kind == 'traffic' else .035)
    return np.zeros(len(tt))
for e in EV:
    if e['type'] == 'amb' and e['w'] != 'none':
        x = bed(e['w'], e['d']); fd = int(.3 * SR); x[:fd] *= np.linspace(0, 1, fd); x[-fd:] *= np.linspace(1, 0, fd)
        add(amb, x, e['t'], 1, .15); add(amb, np.roll(x, 2000), e['t'], 1, -.15)

# —— nhạc + nén nhạc khi có thoại ——
mus, sr = sf.read(os.path.join(HERE, 'music', 'score.wav')); mus = mus[:N]
if len(mus) < N: mus = np.pad(mus, ((0, N - len(mus)), (0, 0)))
duck = np.ones(N)
for a, b in vo_spans: duck[int(max(0, a - .1) * SR):int(min(DUR, b + .25) * SR)] = 10 ** (-7.5 / 20)
k = np.exp(-1 / (.12 * SR)); duck = lfilter([1 - k], [1, -k], duck)
MUSIC = .30
mix = vox + sfx * .9 + amb * duck[:, None] + mus * MUSIC * duck[:, None]
mix = np.stack([limit(mix[:, 0], .95), limit(mix[:, 1], .95)], 1)
sf.write(os.path.join(HERE, 'mix.wav'), mix.astype(np.float32), SR)
print('mix.wav', round(N / SR, 1), 's  peak', round(float(np.abs(mix).max()), 3), ' vo', len(vo_spans))
