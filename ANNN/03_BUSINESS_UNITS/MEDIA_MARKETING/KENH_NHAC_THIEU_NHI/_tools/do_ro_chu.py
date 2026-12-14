#!/usr/bin/env python3
"""DO RO CHU nhieu file nhac so voi loi goc (Whisper, cung cach tinh voi cham_ban.py) – de so sanh ban goc va ban giong tre.
Dung: python do_ro_chu.py <song_<lang>.json> <a.mp3> [b.mp3 ...]  -> in JSON {file: ti_le_sai_chu}
Bien WHISPER_MODEL (mac dinh small). Can: pip install faster-whisper.
"""
import json, os, re, sys, unicodedata


def chu(x):
    x = unicodedata.normalize('NFC', x.lower())
    x = re.sub(r'\[[^\]]*\]', ' ', x)
    x = re.sub(r"[^\w\s']", ' ', x)
    return x.split()


def wer(ref, hyp):
    if not ref: return 1.0
    d = list(range(len(hyp) + 1))
    for i in range(1, len(ref) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(hyp) + 1):
            cur = d[j]
            d[j] = min(d[j] + 1, d[j - 1] + 1, prev + (ref[i - 1] != hyp[j - 1]))
            prev = cur
    return d[len(hyp)] / len(ref)


s = json.load(open(sys.argv[1], encoding='utf-8'))
goc = chu(s['lyrics'])
from faster_whisper import WhisperModel
m = WhisperModel(os.environ.get('WHISPER_MODEL', 'small'), device='cpu', compute_type='int8')
kq = {}
for f in sys.argv[2:]:
    segs, _ = m.transcribe(f, language=s.get('lang', 'vi'), beam_size=1, vad_filter=False, condition_on_previous_text=False)
    kq[os.path.basename(f)] = round(wer(goc, chu(' '.join(x.text for x in segs))), 3)
    print(f'RO CHU {os.path.basename(f)}: sai chu {kq[os.path.basename(f)]:.0%}', file=sys.stderr)
print(json.dumps(kq, ensure_ascii=False))
