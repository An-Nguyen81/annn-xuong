"""Kiem tra loi thoai tieng Viet bang faster-whisper: python vi_check.py lines_vi.json voice_dir [--model small] [--threshold 0.8]
So sanh theo tu (bo dau cau, chu thuong), difflib ratio. Ghi words.json (moc thoi gian tung tu)."""
import sys, json, os, re, difflib, argparse, unicodedata
import numpy as np, soundfile as sf
NUM={'0':'không','1':'một','2':'hai','3':'ba','4':'bốn','5':'năm','6':'sáu','7':'bảy','8':'tám','9':'chín'}
def norm(s):
    s=unicodedata.normalize('NFC',s.lower())
    s=re.sub(r'\d',lambda m:' '+NUM[m.group(0)]+' ',s)
    s=re.sub(r"[^\w\s]",' ',s)
    return s.split()
ap=argparse.ArgumentParser(); ap.add_argument('lines'); ap.add_argument('vdir'); ap.add_argument('--model',default='small'); ap.add_argument('--threshold',type=float,default=0.8); ap.add_argument('--only',default=''); ap.add_argument('--tag',default='')
a=ap.parse_args()
from faster_whisper import WhisperModel
m=WhisperModel(a.model,device='cpu',compute_type='int8')
L=json.load(open(a.lines,encoding='utf-8'))
if a.only: L=[l for l in L if l['id'] in a.only.split(',')]
words={}; bad=0; rep=[]
for l in L:
    y,sr=sf.read(os.path.join(a.vdir,l['id']+'.wav'),dtype='float32')
    if sr!=16000:
        import soxr; y=soxr.resample(y,sr,16000)
    pad=np.zeros(int(.6*16000),np.float32)
    segs,_=m.transcribe(np.concatenate([pad,y,pad]),language='vi',beam_size=5,word_timestamps=True)
    segs=list(segs); got=' '.join(s.text for s in segs).strip()
    words[l['id']]=[{'w':w.word,'t0':round(w.start-.6,3),'t1':round(w.end-.6,3)} for s in segs for w in (s.words or [])]
    want=l.get('asr',l['text']); r=difflib.SequenceMatcher(None,norm(want),norm(got)).ratio(); ok=r>=a.threshold; bad+=not ok
    rep.append(f"{'OK ' if ok else 'BAD'} {l['id']} {r:.2f} | {want} | {got}")
if not a.only: json.dump(words,open(os.path.join(a.vdir,'words.json'),'w',encoding='utf-8'),ensure_ascii=False)
open(os.path.join(a.vdir,'asr_report'+a.tag+'.txt'),'w',encoding='utf-8').write('\n'.join(rep)+f'\nmismatches: {bad}\n')
print('\n'.join(rep)); print('mismatches:',bad); sys.exit(1 if bad else 0)
