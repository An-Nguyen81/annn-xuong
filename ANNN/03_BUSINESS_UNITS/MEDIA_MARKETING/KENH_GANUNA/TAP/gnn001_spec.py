#!/usr/bin/env python3
"""Sinh kịch bản máy (JSON) cho GaNuNa Tập 1 – Cây Kem Của Bự (theo GNN-001_CAY_KEM_CUA_BU.md)."""
import json, os

GA, NA, BU, MUC, TU = .62, .40, .78, .36, .80
F = .95  # chân chạm đất


def a(id, x, s, act='idle', y=F, **k):
    d = {'id': id, 'x': x, 'y': y, 's': s, 'act': act}; d.update(k); return d


def p(id, x, s, y=F, **k):
    d = {'id': id, 'x': x, 'y': y, 's': s}; d.update(k); return d


def fx(type, **k):
    d = {'type': type}; d.update(k); return d


S = []
def shot(dur, bg, actors=(), props=(), fxs=(), sfx=(), music=None, cam=None, **k):
    d = {'dur': dur, 'bg': bg, 'actors': list(actors), 'props': list(props), 'fx': list(fxs), 'sfx': [list(x) for x in sfx]}
    if music: d['music'] = music
    if cam: d['cam'] = cam
    d.update(k); S.append(d); return len(S) - 1

# ---------------- HỒI 1 – MONG MUỐN
s1 = shot(6, 'toan_canh', music='vui', cam={'zoom': [1.0, 1.15], 'panx': [-.3, .2]}, sfx=[('wave', .5)], fade_in=.6)
s2 = shot(9, 'san_nha', [a('ga', .45, GA, 'idle', face={'blush': 1})],
          [p('heo_dat', .62, .22, y=.93)], [fx('bubble', on='ga', prop='kem_3_tang', dx=.5, dy=.0, **{'from': 0, 'to': 0}),
                                            fx('hearts', on='heo_dat', dy=.0, **{'from': 3, 'to': 8})],
          [('pop', 3), ('ting', 6)], music='vui', cam={'zoom': [1.05, 1.2]})
s3 = shot(6, 'san_nha', [a('na', .5, NA, 'idle', y=.98, rot=-80, face={'closed': 1})], [], [fx('sweat', on='na', dx=.3, dy=.1), fx('zzz', on='na', dx=.6, dy=.1)],
          [('whoosh', 1), ('whoosh', 3)], music='vui', cam={'zoom': 1.3, 'pany': .2})
s4 = shot(4, 'san_nha', [a('na', .5, NA, 'jump', face={'mouth': 'o'}, **{'from': 1.0})], [], [fx('shock', on='na', dy=.0, **{'from': 1.0, 'to': 2.5}), fx('flash', **{'from': 1.0, 'to': 1.4})],
          [('bell', .2), ('bell', .7), ('boing', 1.0)], cam={'zoom': [1.2, 1.4]})
s5 = shot(7, 'duong_lang', [a('tu', [1.2, .55], TU, 'walk', flip=True, face={'mouth': 'smile'})], [], [],
          [('bell', .5), ('bell', 2.5), ('bell', 4.5)], music='vui', cam={'zoom': 1.05})
s6 = shot(6, 'san_nha', [a('na', .5, NA * 1.4, 'idle', y=1.05, face={'mouth': 'o'})], [], [fx('bubble', on='na', prop='kem_3_tang', dx=.6, dy=.05)],
          [('gulp', 2.0), ('gulp', 4.0)], cam={'zoom': [1.3, 1.5], 'pany': [.1, .15]})
s7 = shot(11, 'duong_lang', [a('tu', .65, TU, 'idle', flip=True), a('bu', [-.2, .38], BU, 'walk', **{'to': 4}), a('bu', .38, BU, 'idle', face={'mouth': 'smile'}, **{'from': 4})],
          [p('kem_3_tang', .38, .14, y=.62, **{'from': 5})], [fx('sparkle', on='kem_3_tang', **{'from': 5, 'to': 8}), fx('sad', **{'from': 99})],
          [('whoosh', .5), ('coins', 4.2), ('tada', 5), ('sad', 8.5)], music='vui')
s8 = shot(8, 'duong_lang', [a('bu', .62, BU * 1.2, 'bounce', y=1.05, face={'mouth': 'smile'})], [p('kem_3_tang', .7, .17, y=.55)], [],
          [('slurp', 1.0), ('slurp', 3.5), ('slurp', 6.0)], music='vui', cam={'zoom': 1.15})
s9 = shot(10, 'duong_lang', [a('bu', .62, BU, 'laugh', face={'mouth': 'smile'}), a('na', .36, NA, 'jump', face={'mouth': 'o'})],
          [p('kem_3_tang', .66, .14, y=.2)], [],
          [('boing', 1), ('boing', 2.2), ('boing', 3.4), ('boing', 4.6), ('boing', 5.8)], music='vui')
s10 = shot(6, 'duong_lang', [a('na', .5, NA * 1.6, 'cry', y=1.08, face={'mouth': 'o'})], [], [fx('tears', on='na', dy=.25, **{'from': 1.5})],
           [('sad', 1.0)], music='buon', cam={'zoom': 1.2})
s11 = shot(5, 'san_nha', [a('ga', .5, GA * 1.5, 'menace', y=1.15, face={})], [], [fx('anger', on='ga', dx=.75, dy=.05, **{'from': 1.5}), fx('vignette', **{'from': 1.5})],
           [('drum', 1.5), ('drum', 2.5), ('drum', 3.5)], music='trum', cam={'zoom': [1.0, 1.25]})
# ---------------- HỒI 2 – CHẶNG 1: GA DOẠ
s12 = shot(8, 'duong_lang', [a('ga', [-.2, .3], GA, 'walk', speed=.5, **{'to': 5}), a('ga', .3, GA, 'land', **{'from': 5}), a('bu', .7, BU, 'idle', flip=True)],
           [p('kem_3_tang', .66, .12, y=.42)], [fx('dust', on='ga', dy=.95, **{'from': 0, 'to': 8}), fx('vignette')],
           [('drum', 0.5), ('drum', 1.7), ('drum', 2.9), ('drum', 4.1), ('thud', 5)], music='trum', cam={'shake': [0, 6, 1.0]})
s13 = shot(6, 'duong_lang', [a('ga', .45, GA * 1.25, 'menace', y=1.05, face={'mouth': 'o'})], [], [fx('dust', on='ga', dy=.9), fx('anger', on='ga', dx=.75, dy=.05)],
           [('pinch', .5), ('drum', 1.5), ('whoosh', 2.5)], music='trum', cam={'zoom': [1.0, 1.2], 'shake': [.5, 2, 1]})
s14 = shot(10, 'duong_lang', [a('ga', .3, GA, 'idle'), a('bu', .7, BU, 'shake', flip=True, **{'to': 4}), a('bu', .7, BU, 'laugh', flip=True, face={'mouth': 'smile'}, **{'from': 4})],
           [p('kem_3_tang', .66, .12, y=.42)], [fx('sweat', on='bu', dx=.6, dy=.05, **{'to': 4}), fx('shock', on='ga', **{'from': 5, 'to': 7})],
           [('slurp', 6), ('slurp', 8)], music='vui')
s15 = shot(12, 'duong_lang', [a('ga', .32, [[0, GA], [.3, GA * 1.06], [1, GA * 1.06]], 'shake'), a('na', [.1, .32], NA, 'run', **{'to': 5}),
                              a('na', .32, NA, 'laugh', y=F - GA * 1.06 + .05, **{'from': 5}), a('bu', .7, BU, 'laugh', flip=True, face={'mouth': 'smile'})],
           [], [fx('sweat', on='ga', dx=.65, dy=.05)], [('pop', 2), ('boing', 5), ('pop', 7)], music='vui')
s16 = shot(8, 'duong_lang', [a('ga', .32, GA, 'fall', fall_rot=95, **{'to': 8}), a('na', [.32, .2], NA, 'fall', fall_rot=-60), a('bu', .7, BU, 'laugh', flip=True, face={'mouth': 'o'})],
           [], [fx('dust', on='ga', dy=.95, **{'from': .3, 'to': 3})], [('crash', .3), ('thud', .5), ('boing', 1.5)], music='vui', cam={'shake': [.3, 1.2, 1.5]})
# ---------------- CHẶNG 2: ĐẬP HEO ĐẤT
s17 = shot(12, 'san_nha', [a('ga', .4, GA * 1.2, 'idle', y=1.05)], [p('heo_dat', .55, .24, y=.85)],
           [fx('bubble', on='ga', prop='kem_3_tang', dx=.6, dy=.0, **{'from': 6, 'to': 11})], [('sad', 2), ('ting', 6)], music='am', cam={'zoom': [1.0, 1.2]})
s18 = shot(8, 'san_nha', [a('ga', .4, GA, 'menace', **{'to': 2.2}), a('ga', .4, GA, 'laugh', **{'from': 2.2})],
           [p('heo_dat', .58, .18, y=.9, **{'to': 2.2}), p('heo_vo', .6, .14, y=.95, rot=95, alpha=.85, **{'from': 2.2})],
           [fx('coins', on='heo_vo', dy=.3, **{'from': 2.2, 'to': 4.5}), fx('flash', **{'from': 2.2, 'to': 2.6})], [('whoosh', 1.6), ('crash', 2.2), ('coins', 2.3)], music='duoi',
           cam={'shake': [2.2, 3.0, 1.5]})
s19 = shot(15, 'bo_de', [a('ga', [-.3, 1.3], GA, 'run', speed=1.3), a('na', [-.38, 1.22], NA, 'bounce', y=F - .18), a('muc', [-.7, 1.1], MUC, 'run', speed=1.6, **{'from': 4})],
           [], [fx('speed'), fx('dust', on='ga', dy=.95)], [('whoosh', .5), ('bark', 5), ('bark', 6), ('bark', 9), ('bell', 12)], music='duoi', cam={'panx': [-.2, .2]})
s20 = shot(10, 'bai_bien', [a('tu', .7, TU, 'idle', flip=True), a('ga', [-.2, .35], GA, 'run', **{'to': 3}), a('ga', .35, GA, 'idle', face={'mouth': 'o'}, **{'from': 3})],
           [p('xe_kem', .82, .32), p('thuyen_thung', .15, .18, y=.98)], [fx('shock', on='ga', **{'from': 5, 'to': 7})], [('wave', 0), ('pop', 5), ('sad', 6)], music='vui')
s21 = shot(15, 'bai_bien', [a('ga', .4, GA, 'cry', rot=0, face={'mouth': 'o'}, **{'to': 8}), a('na', .62, NA, 'idle', **{'to': 8}), a('na', [.62, 1.2], NA, 'run', **{'from': 8, 'to': 11}),
                            a('na', .75, NA, 'laugh', face={'mouth': 'smile'}, **{'from': 11})],
           [p('keo_bong', .79, .14, y=.66, **{'from': 11})], [fx('tears', on='ga', dy=.25, **{'to': 8}), fx('sparkle', on='keo_bong', **{'from': 11})],
           [('sad', .5), ('pop', 6), ('whoosh', 8), ('coins', 10), ('tada', 11)], music='buon')
# ---------------- CHẶNG 3: CUỘC ĐUA & SỰ CỐ
s22 = shot(10, 'bai_bien', [a('bu', [1.2, .7], BU, 'walk', flip=True, **{'to': 4}), a('bu', .7, BU, 'laugh', flip=True, face={'mouth': 'smile'}, **{'from': 4}),
                            a('ga', .35, GA, 'menace'), a('na', .2, NA, 'idle')],
           [p('kem_3_tang', .66, .12, y=.42, **{'from': 4}), p('thuyen_thung', .5, .16, y=.7)], [fx('anger', on='ga', dx=.75, dy=.05, **{'from': 5})],
           [('wave', 0), ('drum', 6), ('drum', 7)], music='trum')
s23 = shot(15, 'bai_bien', [a('ga', [.1, .8], GA, 'run', speed=1.4), a('bu', [.1, .95], BU, 'run', speed=1.6), a('na', .3, NA, 'laugh', face={'mouth': 'smile'}, **{'from': 6})],
           [p('cua', [.3, .9], .07, **{'from': 7})], [fx('speed'), fx('dust', on='ga', dy=.95)], [('whoosh', .3), ('pinch', 8), ('pinch', 9)], music='duoi', cam={'panx': [-.15, .15]})
s24 = shot(12, 'bai_bien', [a('bu', .55, BU, 'jump', speed=1.5, face={'mouth': 'shout'}), a('muc', [-.2, .45], MUC, 'run', speed=1.8, **{'from': 3}), a('ga', .3, GA, 'shock' if False else 'shake')],
           [p('cua', .55, .07, y=F), p('kem_3_tang', .62, .12, y=[.45, .1], rot=[0, 360], **{'from': 6})],
           [fx('dust', on='bu', dy=.95), fx('shock', on='ga')], [('pinch', .5), ('boing', 1.2), ('bark', 3), ('bark', 3.6), ('crash', 6), ('whoosh', 6.5)], music='duoi', cam={'shake': [6, 8, 1.2]})
s25 = shot(8, 'bai_bien', [], [p('kem_3_tang', .5, .22, y=[[0, .2], [1, .97]], rot=[0, 540], ease='in')], [fx('flash', **{'from': 7.3, 'to': 7.8})],
           [('sad', .5), ('splat', 7.4)], music='buon', cam={'zoom': [1.0, 1.25]})
s26 = shot(15, 'bai_bien', [a('bu', .62, BU * .8, 'cry', y=.98, face={'mouth': 'o'}), a('na', .3, NA, 'cry', face={'mouth': 'o'}), a('muc', .85, MUC, 'idle', rot=8), a('ga', .45, GA, 'idle')],
           [], [fx('tears', on='bu', dy=.2), fx('tears', on='na', dy=.25), fx('sweat', on='ga', dx=.65, dy=.05)], [('sad', 1), ('sad', 6)], music='buon')
s27 = shot(10, 'bai_bien', [a('ga', .5, GA * 1.5, 'idle', y=1.15)], [], [], [('ting', 6)], music='am', cam={'zoom': [1.0, 1.2]})
# ---------------- HỒI 3 – GIẢI QUYẾT
s28 = shot(8, 'bai_bien', [a('tu', [1.3, .75], TU, 'walk', flip=True, face={'mouth': 'smile'})], [p('xe_kem', [1.45, .88], .32, **{'to': 8})], [fx('sparkle', x=.75, y=.5, **{'from': 5})],
           [('bell', .5), ('bell', 2), ('bell', 3.5), ('tada', 6)], music='vui')
s29 = shot(12, 'bai_bien', [a('ga', .4, GA, 'bounce'), a('tu', .7, TU, 'idle', flip=True, face={'mouth': 'smile'}), a('bu', .9, BU * .8, 'idle', flip=True, y=.98)],
           [p('kem_3_tang', .48, .12, y=.5, **{'from': 4}), p('kem_3_tang', [.48, .85], .12, y=.5, **{'from': 8})],
           [fx('coins', on='ga', dy=.4, **{'from': 1, 'to': 3})], [('coins', 1), ('pop', 4), ('pop', 8)], music='am')
s30 = shot(10, 'bai_bien', [a('bu', .62, BU, 'idle', flip=True, face={'blush': 1}), a('ga', .38, GA, 'idle', face={'blush': 1})], [p('kem_3_tang', .58, .12, y=.42)],
           [fx('hearts', x=.5, y=.35, **{'from': 5})], [('ting', 5)], music='am')
s31 = shot(12, 'bo_de', [a('na', .58, NA * 1.4, 'idle', y=1.03, face={'blush': 1}), a('ga', .32, GA * 1.25, 'idle', y=1.07)], [p('kem_3_tang', [.66, .48], .14, y=.6, **{'from': 3})],
           [fx('sparkle', x=.48, y=.45, **{'from': 6})], [('ting', 6)], music='am', cam={'zoom': [1.0, 1.15]})
s32 = shot(10, 'bo_de', [a('ga', .4, GA * 1.25, 'idle', y=1.07, **{'to': 4}), a('ga', .4, GA * 1.25, 'shake', y=1.07, face={'mouth': 'o'}, **{'from': 4}),
                         a('na', .6, NA * 1.4, 'idle', y=1.03, **{'to': 4.5}), a('na', [.6, 1.3], NA * 1.4, 'run', y=1.03, face={'mouth': 'smile'}, **{'from': 4.5})],
           [p('kem_3_tang', [.55, .43], .14, y=[.6, .3], rot=[0, 180], **{'from': 2, 'to': 4})],
           [fx('flash', **{'from': 4, 'to': 4.4}), fx('sweat', on='ga', dx=.65, dy=.05, **{'from': 4.5})], [('whoosh', 3), ('splat', 4), ('whoosh', 5)], music='vui', cam={'shake': [4, 5, 1.5]})
s33 = shot(8, 'bo_de', [a('ga', .4, GA, 'laugh', face={'mouth': 'smile'}), a('bu', .7, BU, 'laugh', flip=True, face={'mouth': 'smile'}), a('muc', .2, MUC, 'jump')],
           [], [fx('hearts', x=.4, y=.3)], [('bark', 1), ('pop', 3)], music='vui')
s34 = shot(15, 'hoang_hon_de', [a('ga', [.0, .55], GA, 'walk', speed=.5), a('na', [.0, .55], NA, 'bounce', y=F - .3), a('bu', [-.15, .4], BU, 'walk', speed=.5),
                                a('muc', [.15, .75], MUC, 'run', speed=.7)], [], [fx('sparkle', x=.8, y=.2)], [('wave', 0), ('wave', 6)], music='am', fade_out=1.2)
s35 = shot(8, 'hoang_hon_de', [a('na', .5, NA * 1.6, 'laugh', y=1.08, face={'mouth': 'smile'})], [],
           [fx('text', text='Tập sau: Ga muốn làm anh hùng của làng!', y=.08, size=.06, **{'from': 3})], [('ting', 2), ('tada', 3)], music='vui', fade_out=1)

spec = {
    'title': 'Cây Kem Của Bự',
    'cast': {
        'ga': {'img': 'goc/ga_v1.png', 'rig': {'neck': .30, 'eyes': [[.40, .215, .022], [.62, .215, .022]], 'mouth': [.5, .255, .09]}},
        'na': {'img': 'goc/na_toan_than_v1.png', 'rig': {}},
        'bu': {'img': 'goc/phu_bu_v1.png', 'rig': {'neck': .25, 'eyes': [[.45, .165, .012], [.57, .165, .012]], 'mouth': [.51, .2, .06]}},
        'muc': {'img': 'goc/phu_muc_v1.png', 'rig': {'eyes': [[.21, .29, .02], [.36, .29, .02]]}},
        'tu': {'img': 'dao_cu/ong_tu.jpg', 'rig': {}},
    },
    'props': dict({k: f'dao_cu/{k}.jpg' for k in ('heo_dat', 'kem_3_tang', 'thuyen_thung', 'xe_kem', 'cua', 'keo_bong')}, heo_vo='dao_cu/heo_dat.jpg'),
    'crop': dict({k: [0, 0, 1, .91] for k in ('heo_dat', 'heo_vo', 'kem_3_tang', 'thuyen_thung', 'xe_kem', 'cua', 'keo_bong', 'tu')}),
    'hook': [[s13, 1.5, 2.5], [s25, 4.5, 2.5], [s18, 1.6, 2.4], [s32, 2.5, 2.6]],
    'hook_text': 'Ai ăn được cây kem cuối cùng?',
    'shots': S,
    'parts': [
        {'shots': [s4, s16], 'hook': [s16, .0, 3], 'caption': 'Có đứa em như này thì làm anh khổ lắm 😂'},
        {'shots': [s17, s21], 'hook': [s18, 1.6, 3], 'caption': 'Đập heo đất vì em… và cái kết 😂'},
        {'shots': [s22, s27], 'hook': [s25, 4, 3], 'caption': 'Cuộc đua trên bãi biển 🦀🍦'},
        {'shots': [s28, s35], 'hook': [s32, 2.5, 3], 'caption': 'Phần thưởng của anh trai 🍦😂'},
    ],
}
# cắt ảnh Na: lấy bé bên trái nếu là ảnh gộp
json.dump(spec, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gnn001.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('tong', sum(s['dur'] for s in S), 's,', len(S), 'shot')
