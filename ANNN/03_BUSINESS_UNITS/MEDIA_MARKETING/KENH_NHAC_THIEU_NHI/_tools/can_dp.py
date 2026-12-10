#!/usr/bin/env python3
"""CAN DP – dat tung dong loi vao DUNG cau hat that, dua tren TIENG HAT (khong tin mu AI nghe chu).
Giong hat AI hay hat khong ro -> nhan dang chu sai -> phu de troi. Cach nay khong can nghe ra chu:
  - Moi dong loi phai nam tron trong vung CO tieng hat (do lon giong tach rieng bang demucs).
  - Do dai dong ~ so am tiet x toc do hat cua bai.
  - Khong duoc bo qua mot doan dang hat ma khong gan loi.
  - Dong nen bat dau o cho giong vua cat len (sau khoang lang).
  - Moc cua may nghe (stable-ts) chi la goi y yeu.
Quy hoach dong (DP) tim cach xep toi uu cho ca bai. Chu trong dong: lay moc stable-ts neu hop ly, khong thi chia theo am tiet tren phan co tieng hat.
"""
import re
import numpy as np

FPS = 10  # do phan giai DP (0.1s)


def am_tiet(s, lang):
    s = re.sub(r"[^\w\s'-]", ' ', s.lower())
    if lang == 'vi':
        return max(1, len(s.split()))
    n = 0
    for w in s.split():
        n += max(1, len(re.findall(r'[aeiouy]+', w)) - (1 if w.endswith('e') and len(w) > 2 and not w.endswith('le') else 0))
    return max(1, n)


def canh_dp(lines, env24, lang, prior=None, nguong=.12, w_pri=.12):
    """lines: list chuoi; env24: do lon giong 24 khung/s (0..1); prior: {i: (t0,t1,[(w,t0,t1)])} tu stable-ts.
    Tra ve list dict {i,text,t0,t1,words:[{w,t0,t1}]}"""
    e = np.asarray(env24, float)
    T = len(e) * FPS // 24
    env = np.array([e[int(k * 24 / FPS):int((k + 1) * 24 / FPS)].mean() if int((k + 1) * 24 / FPS) > int(k * 24 / FPS) else 0 for k in range(T)])
    v = (env > nguong).astype(float)
    V = np.concatenate([[0], np.cumsum(v)])  # so khung co tieng hat tich luy
    N = len(lines)
    syl = np.array([am_tiet(x, lang) for x in lines], float)
    spb = max(.18, min(.6, (V[-1] / FPS) / syl.sum()))  # giay / am tiet cua bai nay
    exp_ = syl * spb
    # dong co ngat giua (hoi-dap "Ga Na oi? Da, me oi!") duoc phep co khoang lang ben trong
    cho_lang = np.array([1.6 if re.search(r'[?!.,;:]\s+\S', x.strip()[:-1]) and re.search(r'[?!]', x.strip()[:-1]) else .35 for x in lines])
    on = np.zeros(T)  # diem cat giong: truoc lang, sau co tieng
    on[1:] = np.clip(env[1:] - env[:-1], 0, None) + (v[1:] * (1 - v[:-1]))
    INF = 1e9
    D_prev = np.full(T + 1, INF); D_prev[0] = 0  # D[e]: chi phi tot nhat khi dong truoc ket thuc o e (dong ao -1 ket thuc o 0)
    W_GAP, W_DUR, W_LANG, W_ON, W_PRI = 1.2, 2.5, 4.0, .6, w_pri
    back = []
    for i in range(N):
        # G[s] = min_{e'<=s} D_prev[e'] + W_GAP * (so giay co tieng hat bi bo qua giua e' va s)
        a = D_prev - W_GAP * V / FPS
        G = np.minimum.accumulate(a) + W_GAP * V / FPS
        argG = np.zeros(T + 1, int); best = 0
        for s in range(T + 1):
            if a[s] < a[best]:
                best = s
            argG[s] = best
        lo = max(3, int(exp_[i] * .45 * FPS)); hi = max(lo + 2, int(exp_[i] * 2.6 * FPS) + 3)
        D = np.full(T + 1, INF); arg = np.zeros(T + 1, int)
        ends = np.arange(T + 1)
        p0 = prior.get(i, (None,))[0] if prior else None
        for d in range(lo, hi):
            s = ends - d
            ok = s >= 0
            s_ = np.where(ok, s, 0)
            lang_s = np.maximum(0, (d - (V[ends] - V[s_])) / FPS - cho_lang[i])
            vd = (V[ends] - V[s_]) / FPS  # do dai thuc su co tieng hat
            c = G[s_] + W_DUR * np.log(np.maximum(vd, .1) / exp_[i]) ** 2 + W_LANG * lang_s - W_ON * on[np.minimum(s_, T - 1)]
            if p0 is not None:
                c = c + W_PRI * np.minimum(np.abs(s_ / FPS - p0), 8)
            c = np.where(ok, c, INF)
            m = c < D
            D[m] = c[m]; arg[m] = s_[m]
        back.append((arg, argG))
        D_prev = D
    # ket thuc: phan co tieng hat sau dong cuoi cung bi phat
    fin = D_prev + W_GAP * (V[-1] - V) / FPS
    e_ = int(np.argmin(fin))
    seg = []
    for i in range(N - 1, -1, -1):
        arg, argG = back[i]
        s = int(arg[e_]); seg.append((s, e_)); e_ = int(argG[s])
    seg = seg[::-1]
    out = []
    for i, (s, e_) in enumerate(seg):
        t0, t1 = s / FPS, e_ / FPS
        # bo phan lang o hai dau dong
        while s < e_ - 1 and not v[s]: s += 1
        while e_ - 1 > s and not v[e_ - 1]: e_ -= 1
        t0, t1 = s / FPS, e_ / FPS
        ws = lines[i].split()
        pw = (prior or {}).get(i, (None, None, []))[2] or []
        if len(pw) == len(ws) and all(t0 - .3 <= a <= t1 + .3 for _, a, _ in pw) and all(pw[k][1] <= pw[k + 1][1] for k in range(len(pw) - 1)):
            words = [{'w': w, 't0': round(max(t0, a), 2), 't1': round(min(t1, b), 2)} for w, (_, a, b) in zip(ws, pw)]
            nguon = 'stable-ts'
        else:  # chia theo am tiet tren cac khung co tieng hat trong dong
            fr = [k for k in range(s, e_) if v[k]] or list(range(s, e_))
            sw = np.array([am_tiet(w, lang) for w in ws], float); cs = np.concatenate([[0], np.cumsum(sw)]) / sw.sum()
            words = []
            for k, w in enumerate(ws):
                a = fr[min(len(fr) - 1, int(cs[k] * len(fr)))]; b = fr[min(len(fr) - 1, max(0, int(cs[k + 1] * len(fr)) - 1))] + 1
                words.append({'w': w, 't0': round(a / FPS, 2), 't1': round(b / FPS, 2)})
            nguon = 'tieng-hat'
        out.append({'i': i, 'text': lines[i], 't0': round(t0, 2), 't1': round(t1, 2), 'words': words, 'nguon': nguon})
    return out


if __name__ == '__main__':  # thu: python can_dp.py <bai> <lang>
    import json, sys
    b, lang = sys.argv[1], sys.argv[2]
    song = json.load(open(f'{b}/song_{lang}.json', encoding='utf-8'))
    L = [x.strip() for x in song['lyrics'].splitlines() if x.strip() and not re.match(r'^\[.*\]$', x.strip())]
    env = json.load(open(f'{b}/env_{lang}.json'))
    cj = json.load(open(f'{b}/canh_{lang}.json', encoding='utf-8'))
    pr = {l['i']: (l['t0'], l['t1'], [(w['w'], w['t0'], w['t1']) for w in l['words']]) for l in cj['lines']}
    for l in canh_dp(L, env, lang, pr):
        print(f"{l['t0']:6.2f}-{l['t1']:6.2f} [{l['nguon']}] {l['text']}   (cu {pr.get(l['i'], (0,))[0]})")
