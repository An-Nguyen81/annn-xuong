"""Nhac nen goc cho GNN-001: soan bang ma theo tung canh (MIDI 1 tick = 1 ms) -> FluidSynth. Can: fluidsynth, fluid-soundfont-gm (giay phep MIT), mido."""
import os, subprocess, sys
import mido
SF = next((x for x in ('/usr/share/sounds/sf2/FluidR3_GM.sf2', '/usr/share/sounds/sf2/default-GM.sf2') if os.path.exists(x)), None)
# kenh: (nhac cu GM, pan, am luong)
NC = {'sao': (73, 74, 92), 'mar': (12, 44, 92), 'pizz': (45, 54, 100), 'day': (48, 64, 78), 'cla': (71, 80, 88), 'bas': (70, 46, 98), 'ghi': (24, 50, 84), 'bass': (32, 64, 92),
      'chuong': (9, 88, 78), 'xylo': (13, 78, 88), 'kol': (57, 58, 92), 'vio': (40, 70, 84), 'tim': (47, 64, 100), 'trem': (44, 60, 84), 'cello': (42, 52, 92)}
KENH = {k: c for k, c in zip(NC, [c for c in range(16) if c != 9])}
C = {'C': (48, 52, 55), 'F': (53, 57, 60), 'G': (55, 59, 62), 'Am': (57, 60, 64), 'Dm': (50, 53, 57), 'Em': (52, 55, 59), 'E': (52, 56, 59)}
A1 = [(76, .5), (79, .5), (81, 1), (79, .5), (76, .5), (74, 1), (72, .5), (74, .5), (76, .5), (79, .5), (74, 2)]
A2 = [(76, .5), (79, .5), (81, 1), (84, .5), (81, .5), (79, 1), (76, .5), (74, .5), (72, .5), (74, .5), (72, 2)]
HA = ['C', 'Am', 'C', 'G']; HB = ['C', 'F', 'G', 'C']
TH = [(76, 1), (72, 1), (69, 2), (74, 1), (71, 1), (68, 2)]; HT = ['Am', 'Am', 'E', 'E']   # chu de buon (La thu)

def soan(moc, het):
    """moc = {'HOOK': (a, b), 'S01': (a, b), ...} giay"""
    N = []
    def n(nc, t, d, p, v=80): N.append((KENH[nc], t, d, p, v))
    def trong(t, p, v=80): N.append((9, t, .12, p, v))
    def giai(nc, t0, b, ds, v=84, doi=0, ngat=.9):
        t = t0
        for p, d in ds: n(nc, t, d * b * ngat, p + doi, v); t += d * b
        return t
    def nhip(t0, t1, b0):  # chinh toc do de vua so phach chan
        s = max(2, 2 * round((t1 - t0) / b0 / 2)); return (t1 - t0) / s, s
    def dem(t0, b, so, hop, kieu, v=62):
        for i in range(so):
            h = C[hop[(i // 2) % len(hop)]]; t = t0 + i * b
            if kieu == 'vui':
                n('bass', t, b * .7, h[0] - 12 if i % 2 == 0 else h[2] - 12, v + 8)
                for p in h: n('mar', t + b / 2, b * .3, p + 12, v - 4)
                trong(t + b / 2, 70, v - 22)
            elif kieu == 'ren':
                n('pizz', t, b * .4, h[0] - 12 if i % 2 == 0 else h[2] - 12, v + 14)
            elif kieu == 'am':
                for j, p in enumerate((h[0], h[2], h[1] + 12, h[2])): n('ghi', t + j * b / 4, b * .8, p, v - 6)
                if i % 2 == 0:
                    for p in h: n('day', t, b * 1.95, p + 12, v - 16)
                    n('bass', t, b * 1.8, h[0] - 12, v)
            elif kieu == 'buon' and i % 2 == 0:
                for p in h: n('day', t, b * 1.95, p + 12, v - 12)
    def vui(a, z, nc='sao', kieu='vui', b0=.52, v=80):
        b, s = nhip(a, z, b0); cau, hop = (A1 + A2), HA + HB; dem(a, b, s, hop, kieu)
        t = 0
        for p, d in cau * 4:
            if t + d > s: break
            n(nc, a + t * b, d * b * .9, p, v); t += d
    S = lambda *k: (moc[k[0]][0], moc[k[-1]][1])
    # hook: don dap, dut o cu dap heo
    a, z = moc['HOOK']; b = (z - a) / 14
    for i in range(12):
        n('trem', a + i * b, b, 45 + i // 2, 58 + i * 4); n('cello', a + i * b, b * .5, 33 + i // 2, 74 + i * 3); n('tim', a + i * b, .2, 33 + i // 4, 60 + i * 4)
    for p in (33, 45, 57): n('kol' if p > 40 else 'tim', a + 12 * b, b * 1.6, p, 96)
    vui(*S('S01', 'S02')); vui(*S('S03'), nc='cla', kieu='ren', b0=.6, v=72)
    a, z = S('S04')                                                    # chuong xe kem
    for i in range(8): n('chuong', a + .1 + i * .18, .3, (88, 91)[i % 2], 66)
    vui(a, moc['S05'][1], nc='xylo', b0=.5, v=72)
    a, z = S('S06'); b, s = nhip(a, z, .5); dem(a, b, s, ['Am', 'Dm', 'E', 'Am'], 'ren')       # Bu treu
    giai('bas', a, b, [(57, .5), (60, .5), (59, .5), (56, .5), (57, 1), (52, 1), (57, .5), (60, .5), (63, .5), (62, .5), (57, 1.5)], 88)
    a, z = S('S07'); b, s = nhip(a, z, .8); dem(a, b, s, HT, 'buon'); giai('vio', a, b, TH[:max(3, s - 2)], 78)
    a, z = S('S08', 'S09')                                             # doi dau kieu cao boi
    t = a
    while t < z - .6: n('trem', t, 1.15, 45, 62); n('trem', t, 1.15, 52, 56); n('tim', t, .25, 33, 78); n('tim', t + .9, .2, 33, 52); t += 1.2
    giai('ghi', moc['S08'][0] + 3.3, .28, [(69, 1), (72, 1), (76, 3)], 92); giai('kol', moc['S09'][0] + 2.9, .22, [(57, 1), (60, 1), (64, 2)], 74)
    a, z = S('S10'); b = .8; dem(a, b, 4, HT, 'buon', 66); giai('cello', a, b, [(57, 1), (60, 1), (59, 1), (56, .8)], 88)   # im luc heo vo (~3,9 s)
    giai('chuong', a + 4.3, .16, [(84, 1), (79, 1), (76, 1), (72, 2)], 58); giai('vio', a + 5.1, .5, [(69, 1), (68, 1.3)], 60)
    a, z = S('S11'); vui(a, z, nc='kol', b0=.46, v=76)
    b, s = nhip(a, z, .46)
    for i in range(s): trong(a + i * b, 38 if i % 2 else 36, 52)
    a, z = S('S12'); b, s = nhip(a, z, .85); dem(a, b, s, HT, 'buon', 60); giai('cla', a, b, TH[:4], 66)
    giai('kol', a + 5.5, .3, [(58, 1), (57, 1), (56, 1), (55, 2.4)], 82)                      # "ua ua ua" hut hang
    a, z = S('S13'); b, s = nhip(a, z, .5); dem(a, b, s, ['Am', 'E', 'Am', 'E'], 'ren', 66)   # ron ren dat cua
    giai('bas', a, b, [(57, .5), (0, .5), (59, .5), (0, .5), (60, .5), (0, .5), (63, 1), (64, .5), (0, .5), (63, .5), (0, .5), (60, 1)], 84, ngat=.5)
    a, z = S('S14')
    for i in range(12): n('xylo', a + i * .11, .1, 69 + i * 2, 84); n('pizz', a + i * .11, .1, 45 + i, 80)
    a, z = S('S15')                                                    # kem roi cham -> no cat
    for i in range(9): n('day', a + i * .28, .5, 84 - i * 3, 70); n('chuong', a + i * .28, .4, 96 - i * 3, 54)
    for p in (33, 45): n('tim', a + 2.65, .9, p, 104)
    trong(a + 2.65, 49, 80); giai('bas', a + 4.1, .32, [(50, 1), (49, 1), (48, 1.6)], 80)
    a, z = S('S16'); b, s = nhip(a, z, .6); dem(a, b, s, HT, 'buon', 64); giai('vio', a, b, [(81, 1.5), (80, .5), (81, 1), (76, 1), (77, 1), (76, 2)], 82)
    vui(*S('S17'), b0=.5); vui(*S('S18'), nc='cla', kieu='am', b0=.62, v=70)
    a, z = S('S19'); b, s = nhip(a, a + 2.4, .4); dem(a, b, s, ['C', 'G'], 'ren', 68); giai('xylo', a + .1, b, [(72, .5), (74, .5), (76, .5), (77, .5), (78, .5), (79, 1)], 76)
    for p in (48, 60, 67): n('pizz', a + 2.75, .3, p, 104)             # up kem
    trong(a + 2.75, 55, 72); vui(a + 3.9, z, nc='xylo', b0=.42, v=72)
    a, z = moc['S20'][0], moc['S21'][1]; vui(a, z - 1.2, nc='sao', kieu='am', b0=.6, v=80)
    for j, p in enumerate((72, 76, 79, 84, 88)): n('chuong', z - 1.15 + j * .07, 1, p, 70)
    for p in (36, 48, 55, 64): n('day', z - 1.2, 1.1, p, 62)
    return [x for x in N if x[3] > 0 and x[1] < het]

def render(moc, het, ra):
    ev = [(0, 0, mido.Message('program_change', channel=KENH[k], program=p)) for k, (p, _, _) in NC.items()]
    for k, (_, pan, vol) in NC.items(): ev += [(0, 1, mido.Message('control_change', channel=KENH[k], control=c, value=v)) for c, v in ((10, pan), (7, vol), (91, 45))]
    for c, t, d, p, v in soan(moc, het):
        d = min(d, het - t)
        ev += [(round(t * 1000), 3, mido.Message('note_on', channel=c, note=int(p), velocity=min(127, int(v)))), (round((t + d) * 1000), 2, mido.Message('note_off', channel=c, note=int(p)))]
    m = mido.MidiFile(ticks_per_beat=500); tr = mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo', tempo=500000)); cu = 0
    for t, _, msg in sorted(ev, key=lambda x: (x[0], x[1])): tr.append(msg.copy(time=t - cu)); cu = t
    m.save(ra + '.mid')
    subprocess.run(['fluidsynth', '-ni', '-q', '-g', '0.5', '-r', '48000', '-F', ra, SF, ra + '.mid'], check=True, capture_output=True)
