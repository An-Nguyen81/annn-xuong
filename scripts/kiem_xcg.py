#!/usr/bin/env python3
"""Kiem tap Xom Canh Giac truoc khi day len Kaggle: moi cau thoai trong story.js (VO) phai co trong lines_vi.json.
Loi 17/12/2026: XCG-T02/T03 chi thay lines_vi.json (24 cau) nhung story.js van la timeline Tap 1 (41 cau)
-> main.js 'Cannot read properties of undefined (reading who)', ton 9 phut Kaggle moi lan.
Dung: python3 scripts/kiem_xcg.py <thu_muc_hoathinh>  -> exit 0 neu khop, 1 neu lech (in cau thieu)."""
import json, re, sys
d = sys.argv[1].rstrip('/')
try:
    ids = {l['id'] for l in json.load(open(f'{d}/lines_vi.json', encoding='utf-8'))}
    s = open(f'{d}/story.js', encoding='utf-8').read()
    m = re.search(r'export const VO = \{(.*?)\};', s, re.S)
    vo = set(re.findall(r'\b(L\d+[a-z]?)\s*:', m.group(1))) if m else set()
except Exception as e:
    print(f'kiem_xcg: khong doc duoc {d}: {e}'); sys.exit(1)
thieu = sorted(vo - ids)
# 17/12: T04 khop VO nhung main.js/voices van la ban sao Tap 1 -> 'reading toFixed'; hinh Tap 1 + thoai tap khac = phim sai
import os
tap = os.path.basename(os.path.dirname(os.path.abspath(d)))
dau = open(f'{d}/main.js', encoding='utf-8').readline()
if tap != 'XCG-T01' and 'Tập 1' in dau:
    print(f'kiem_xcg: {d} LECH – main.js van la ban sao Tap 1 ("{dau.strip()[:60]}"), can viet timeline/hinh rieng cho {tap}')
    sys.exit(1)
if not vo or thieu:
    print(f'kiem_xcg: {d} LECH – story.js co {len(vo)} cau, lines_vi.json co {len(ids)}; thieu: {" ".join(thieu[:20])}')
    sys.exit(1)
print(f'kiem_xcg: {d} khop ({len(vo)} cau)')
