"""Canh lời bài hát theo file nhạc thật (karaoke): faster-whisper lấy mốc thời gian từng chữ, so khớp với lời gốc.
Dùng: python can_loi.py <bai.mp3> <song_xx.json> <ra.json> [--model small] [--lang en|vi]
Ra JSON: {"dur": <giây>, "lines": [{"i":0,"sec":"chorus","text":"...","t0":12.3,"t1":15.8,
          "words":[{"w":"Count","t0":12.3,"t1":12.6}, ...]}, ...]}
Chữ không khớp được thì nội suy theo chữ khớp gần nhất; whisper hỏng hẳn thì chia đều theo thời lượng.
"""
import argparse, json, re, subprocess, unicodedata
from difflib import SequenceMatcher


def norm(w):
    w = unicodedata.normalize('NFD', w.lower())
    w = ''.join(c for c in w if unicodedata.category(c) != 'Mn').replace('đ', 'd')
    return re.sub(r'[^a-z0-9]', '', w)


def duration(path):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                         capture_output=True, text=True).stdout.strip()
    return float(out or 0)


def parse_lyrics(text):
    lines, sec = [], 'verse'
    for raw in text.splitlines():
        s = raw.strip()
        if not s:
            continue
        m = re.fullmatch(r'\[([^\]]+)\]', s)
        if m:
            sec = m.group(1).strip().lower(); continue
        words = [w for w in s.split() if norm(w)]
        if words:
            lines.append({'sec': sec, 'text': s, 'words': words})
    return lines


def transcribe(path, model, lang, goi_y=''):
    try:
        from faster_whisper import WhisperModel
        import numpy as np
        # tu giai ma bang ffmpeg (tranh loi PyAV 'metadata_errors' cua faster-whisper)
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 's16le', '-ac', '1', '-ar', '16000', '-'],
                             capture_output=True, check=True).stdout
        audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
        wm = WhisperModel(model, device='cpu', compute_type='int8')
        segs, _ = wm.transcribe(audio, language=lang, word_timestamps=True, vad_filter=False, condition_on_previous_text=False,
                                initial_prompt=goi_y[:220] or None, no_speech_threshold=.5, temperature=0)
        return [(w.word.strip(), w.start, w.end, si) for si, s in enumerate(segs) for w in (s.words or []) if norm(w.word)]
    except Exception as e:  # noqa: BLE001
        print('whisper lỗi:', e); return []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('audio'); ap.add_argument('song'); ap.add_argument('out')
    ap.add_argument('--model', default='small'); ap.add_argument('--lang', default=None)
    a = ap.parse_args()
    song = json.load(open(a.song, encoding='utf-8'))
    lang = a.lang or song.get('lang', 'en')
    dur = duration(a.audio)
    lines = parse_lyrics(song['lyrics'])
    lw = [(li, w) for li, l in enumerate(lines) for w in l['words']]
    heard = transcribe(a.audio, a.model, lang, ' '.join(l['text'] for l in lines))
    bad = {h[3] for h in heard if re.search(r'subscribe|kênh|ghiền|bỏ lỡ|video|like|share|cảm ơn đã xem', h[0], re.I)}
    heard = [h for h in heard if h[3] not in bad]  # bo ca doan whisper ao giac (loi moi dang ky...)
    times = [None] * len(lw)
    if heard:
        sm = SequenceMatcher(None, [norm(w) for _, w in lw], [norm(h[0]) for h in heard], autojunk=False)
        for b in sm.get_matching_blocks():
            for k in range(b.size):
                _, t0, t1, _ = heard[b.b + k]; times[b.a + k] = (t0, t1)
    known = [i for i, t in enumerate(times) if t]
    # Lam sach moc: diep khuc lap lai de khop nham cho -> giu day moc tang dan dai nhat (LIS),
    # roi bo moc lam mat do chu vo ly (>5 chu/giay) so voi moc truoc.
    if known:
        import bisect
        tails, prev, idx = [], [None] * len(known), []
        for k, i in enumerate(known):
            p = bisect.bisect_left([times[known[x]][0] for x in idx], times[i][0])
            if p > 0:
                prev[k] = idx[p - 1]
            if p == len(idx):
                idx.append(k)
            else:
                idx[p] = k
        keep, k = [], idx[-1] if idx else None
        while k is not None:
            keep.append(known[k]); k = prev[k]
        keep = keep[::-1]
        ok = []
        for i in keep:
            if ok and (i - ok[-1]) / max(.05, times[i][0] - times[ok[-1]][0]) > 5:
                continue
            ok.append(i)
        for i in set(known) - set(ok):
            times[i] = None
        known = ok
    if heard and len(known) < len(lw) * .12 and len(heard) >= 20:
        # Giong hat khac xa loi viet (AI hat sai/doi chu) -> phu de theo DUNG cai dang hat, de chu luon khop tieng
        res, cur = [], []
        for h in heard:
            if cur and (h[3] != cur[-1][3] or h[1] - cur[-1][2] > .8 or len(cur) >= 9):
                res.append(cur); cur = []
            cur.append(h)
        res.append(cur)
        out = [{'i': i, 'sec': 'nghe', 'text': ' '.join(x[0] for x in g), 't0': round(g[0][1], 2), 't1': round(g[-1][2], 2),
                'words': [{'w': x[0], 't0': round(x[1], 2), 't1': round(x[2], 2)} for x in g]} for i, g in enumerate(res)]
        json.dump({'dur': round(dur, 2), 'lang': lang, 'matched': len(known), 'total_words': len(lw), 'nguon': 'whisper', 'lines': out},
                  open(a.out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'CANH BAO: loi viet chi khop {len(known)}/{len(lw)} chu -> dung loi nghe duoc ({len(out)} dong)'); return
    if len(known) < max(4, len(lw) // 10):  # whisper không dùng được → chia đều (chừa 8% intro/outro)
        st, en = dur * .08, dur * .92; step = (en - st) / max(1, len(lw))
        times = [(st + i * step, st + (i + .9) * step) for i in range(len(lw))]
        print('Cảnh báo: chia đều thời gian (whisper khớp ít)')
    else:
        for i in range(len(times)):
            if times[i]:
                continue
            p = max([k for k in known if k < i], default=None); n = min([k for k in known if k > i], default=None)
            if p is not None and n is not None:
                f = (i - p) / (n - p); t = times[p][1] + f * (times[n][0] - times[p][1])
            elif p is not None:
                t = times[p][1] + (i - p) * .35
            else:
                t = max(0, times[n][0] - (n - i) * .35)
            times[i] = (t, min(dur, t + .3))
    res = []
    for li, l in enumerate(lines):
        ws = [{'w': w, 't0': round(times[k][0], 2), 't1': round(times[k][1], 2)}
              for k, (lj, w) in enumerate(lw) if lj == li]
        res.append({'i': li, 'sec': l['sec'], 'text': l['text'], 't0': ws[0]['t0'], 't1': ws[-1]['t1'], 'words': ws})
    json.dump({'dur': round(dur, 2), 'lang': lang, 'matched': len(known), 'total_words': len(lw), 'lines': res},
              open(a.out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'OK {a.out}: {len(res)} dòng, khớp {len(known)}/{len(lw)} chữ, dài {dur:.1f}s')


if __name__ == '__main__':
    main()
