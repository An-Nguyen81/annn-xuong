#!/usr/bin/env python3
"""CHON CONG CU san xuat (Flow/Wan/FFmpeg/ACE-Step/Flashloop...) va GHI SO chi phi.
Chi tu van + gac cong + ghi so: KHONG tu goi API, KHONG tieu credit, KHONG la bo dieu phoi.
Giam doc MMO van ra lenh, agent co Flashloop MCP moi la ben goi tool theo 'lenh_mcp' in ra.

  python3 scripts/chon_cong_cu.py chon --loai video --hang-muc GNN002 --canh S01 --giay 8 --nhan-vat Na,Ga --flow-con 50
  python3 scripts/chon_cong_cu.py ghi --cong-cu flashloop-veo-3 --hang-muc GNN002 --canh S01 --credit 2000 \\
      --duyet FL-0002 --clip KHO/S01_v1.mp4 --qc 9 --giay-tao 90
  python3 scripts/chon_cong_cu.py bao-cao
Luat: _he-thong/CONG_CU_FLASHLOOP.md"""
import argparse, csv, datetime, json, os, re, sys

GOC = os.environ.get('XUONG_GOC') or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DK = os.path.join(GOC, '_he-thong/cong-cu.json')
SO_FLOW = os.path.join(GOC, '_he-thong/flow-credit.csv')      # so cu: CHI DOC
SO_CC = os.path.join(GOC, '_he-thong/so-cong-cu.csv')         # so cong cu ngoai Flow
DUYET = os.path.join(GOC, 'viec/cho-an-duyet.md')             # CHI DOC
# 10 cot dau trung het flow-credit.csv de doc chung
COT = ['ngay', 'gio_vn', 'hang_muc', 'canh', 'loai', 'credit', 'clip', 'lan_lam', 'dat_qc', 'ghi_chu',
       'ma_viec', 'asset_id', 'nha_cung_cap', 'model', 'giay_tao', 'qc', 'nhan_vat', 'prompt_ver', 'cai_dat', 'ket_qua', 'trang_thai', 'duyet']


def so(x, mac=0.0):
    try:
        return float(x)
    except (TypeError, ValueError):
        return mac


def doc_csv(f):
    if not os.path.exists(f):
        return []
    with open(f, encoding='utf-8-sig', newline='') as h:
        return list(csv.DictReader(h))


def cong_cu_cua_dong(r):
    """So cu khong co cot cong cu: suy tu cot loai."""
    return {'veo': 'flow-veo', 'wan': 'wan-hf', 'anh': 'flow-nano-banana'}.get(r['loai'], r['loai'])


def do_thuc_te():
    """QC trung binh + ti le dat, tinh tu so that (khong uoc luong)."""
    d = {}
    for r in doc_csv(SO_FLOW):
        m = re.search(r'QC\s*(\d+(?:[.,]\d+)?)\s*/\s*10', r.get('ghi_chu') or '')
        d.setdefault(cong_cu_cua_dong(r), []).append((so(m.group(1).replace(',', '.')) if m else None, r['dat_qc'] == 'co', so(r['credit']), None))
    for r in doc_csv(SO_CC):
        if r['ket_qua'] == 'chan':   # bi chan truoc khi tao (het credit...) khong tinh vao chat luong
            continue
        d.setdefault(r['nha_cung_cap'], []).append((so(r['qc'], None), r['dat_qc'] == 'co', so(r['credit']), so(r['giay_tao'], None)))
    kq = {}
    for k, v in d.items():
        q = [x[0] for x in v if x[0] is not None]; g = [x[3] for x in v if x[3] is not None]
        kq[k] = {'so_lan': len(v), 'qc_tb': round(sum(q) / len(q), 2) if q else None, 'ti_le_dat': round(sum(x[1] for x in v) / len(v), 2),
                 'credit': sum(x[2] for x in v), 'giay_tb': round(sum(g) / len(g), 1) if g else None}
    return kq


def uoc_tinh(c, giay, dpg, so_tc):
    p = c['chi_phi']
    if 'theo_giay' in p:
        moc = [int(k) for k in p['theo_giay'] if int(k) >= (giay or 0)]
        return p['theo_giay'][str(min(moc))] if moc else None
    if 'moi_giay' in p:
        return p['moi_giay'].get(dpg or '720p', None) and p['moi_giay'][dpg or '720p'] * max(int(-(-(giay or 5) // 1)), c.get('toi_thieu_giay', 0))
    if p.get('moi_lan') is None:
        return None
    return p['moi_lan'] + p.get('moi_tham_chieu', 0) * so_tc


def phieu_duyet(ma):
    """Dong An da tich: - [x] <ngay> | Flashloop | FL-0001 | hang_muc=TEST | canh=* | toi_da=200 | ..."""
    if not ma or not os.path.exists(DUYET):
        return None
    for l in open(DUYET, encoding='utf-8'):
        o = [x.strip() for x in l.split('|')]
        if not (re.match(r'-\s*\[[xX]\]', l) and len(o) > 2 and o[1].lower() == 'flashloop' and o[2] == ma):
            continue
        t = dict(x.split('=', 1) for x in o[3:] if '=' in x)
        return {'ma': ma, 'hang_muc': t.get('hang_muc', '').strip(), 'canh': [x.strip() for x in t.get('canh', '').split(',')],
                'toi_da': so(t.get('toi_da')), 'da_dung': sum(so(r['credit']) for r in doc_csv(SO_CC) if r['duyet'] == ma)}
    return None


def loi_duyet(ma, hang_muc, canh, credit, khoa):
    p = phieu_duyet(ma)
    if not p:
        return 'chua co phieu FL-xxxx An da tich [x] trong viec/cho-an-duyet.md'
    if p['hang_muc'] != hang_muc:
        return f"phieu {ma} chi cho hang muc {p['hang_muc'] or '(trong)'}"
    if canh not in p['canh'] and (khoa or '*' not in p['canh']):
        return f'phieu {ma} khong ghi dich danh canh {canh}'
    if p['da_dung'] + credit > p['toi_da']:
        return f"phieu {ma} con {p['toi_da'] - p['da_dung']:.0f} credit, can {credit:.0f}"
    return None


def chon(a):
    dk = json.load(open(DK, encoding='utf-8'))
    nv = [x for x in (a.nhan_vat or '').split(',') if x]
    khoa = a.hang_muc in dk['hang_muc_khoa']['ma']
    kq = {'hang_muc': a.hang_muc, 'canh': a.canh, 'loai': a.loai, 'chon': None, 'ung_vien': [], 'loai_bo': []}
    if a.da_duyet:
        return dict(kq, chon='dung-lai', asset=a.da_duyet, ly_do='Da co san pham duoc duyet: dung lai, khong tao moi')
    do = do_thuc_te()
    for c in dk['cong_cu']:
        if a.loai not in c['loai']:
            continue
        fl, loi = c['nhom'] == 'flashloop', []
        gia = uoc_tinh(c, a.giay, a.do_phan_giai, len(nv))
        if a.giay and c.get('toi_da_giay') and a.giay > c['toi_da_giay']:
            loi.append(f"chi dai toi {c['toi_da_giay']}s")
        if a.do_phan_giai and c.get('do_phan_giai') and a.do_phan_giai not in c['do_phan_giai']:
            loi.append(f'khong co {a.do_phan_giai}')
        if nv and c.get('nhan_vat') is False:
            loi.append('khong giu nhan vat')
        if c['id'] in (a.tat or '').split(','):
            loi.append('dang khong dung duoc (--tat)')
        if c['chi_phi']['don_vi'] == 'flow' and a.flow_con is not None and a.flow_con < gia:
            loi.append(f'Flow con {a.flow_con:.0f}, can {gia}')
        m = do.get(c['id'], {}); nguong = c.get('nguong_qc', dk['nguong_qc'])
        if m.get('qc_tb') is not None and m['qc_tb'] < nguong:
            loi.append(f"QC do duoc {m['qc_tb']} < {nguong}")
        if fl:
            if a.muc_dich == 'dang' and c['quyen_thuong_mai'] != 'da-xac-minh':
                loi.append('quyen thuong mai Flashloop chua xac minh: chi dung de thu')
            if gia is None:
                loi.append('chua biet gia: chay flashloop_estimate_cost truoc')
            else:
                if gia and (a.fl_con is None or a.fl_con < gia):
                    loi.append(f"Flashloop can {gia} credit, con {'chua kiem' if a.fl_con is None else int(a.fl_con)}")
                if gia or khoa:
                    e = loi_duyet(a.duyet, a.hang_muc, a.canh, gia, khoa)
                    if e:
                        loi.append(e)
        dong = {'id': c['id'], 'uoc_credit': gia, 'don_vi': c['chi_phi']['don_vi'], 'qc_do_duoc': m.get('qc_tb'), 'so_lan_do': m.get('so_lan', 0)}
        if loi:
            kq['loai_bo'].append(dict(dong, ly_do=loi))
        else:
            # Co so do -> truoc chua do; cong cu co san truoc Flashloop; roi moi toi gia.
            # --uu-tien chat-luong: ai QC do duoc cao hon thi len truoc, ke ca Flashloop.
            q = -(m.get('qc_tb') or 0)
            kq['ung_vien'].append((((q, fl, gia) if a.uu_tien == 'chat-luong' else (fl, m.get('qc_tb') is None, gia, q)), dict(dong, _c=c)))
    kq['ung_vien'] = [d for _, d in sorted(kq['ung_vien'], key=lambda x: x[0])]
    if kq['ung_vien']:
        c = kq['ung_vien'][0]['_c']; kq['chon'] = c['id']
        if c['nhom'] == 'flashloop':
            kq['lenh_mcp'] = {'tool': c['mcp']['tool'], 'model': c['mcp']['model'], 'giay': a.giay, 'do_phan_giai': a.do_phan_giai,
                              'tham_chieu': {n: dk['nhan_vat'].get(n) for n in nv}, 'duyet': a.duyet,
                              'nho': 'estimate_cost + get_credits lai ngay truoc khi goi; xong thi chay lenh ghi'}
        else:
            kq['cach_goi'] = c['goi']
    else:
        kq['ly_do'] = 'Khong cong cu nao dat dieu kien: cho credit/duyet, khong tu tieu tien'
    for d in kq['ung_vien']:
        d.pop('_c')
    return kq


def ghi(a):
    dk = json.load(open(DK, encoding='utf-8')); c = next((x for x in dk['cong_cu'] if x['id'] == a.cong_cu), None)
    if not c:
        sys.exit(f'LOI: khong co cong cu {a.cong_cu} trong cong-cu.json')
    if c['id'] in ('flow-veo', 'flow-nano-banana', 'wan-hf'):
        sys.exit('LOI: Flow/Wan ghi vao flow-credit.csv nhu cu, khong ghi hai so')
    cu = doc_csv(SO_CC)
    if a.clip and any(r['clip'] == a.clip for r in cu + doc_csv(SO_FLOW)):
        sys.exit(f'LOI: {a.clip} da co trong so. Khong ghi de: dat ten moi _v2, _v3')
    # Credit da tieu thi LUON phai vao so; sai phieu -> van ghi, danh dau, thoat ma 3.
    canh_bao = loi_duyet(a.duyet, a.hang_muc, a.canh, a.credit, a.hang_muc in dk['hang_muc_khoa']['ma']) if c['nhom'] == 'flashloop' and a.credit > 0 else None
    t = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7)))
    n = len(cu) + 1
    r = dict(zip(COT, [''] * len(COT)), ngay=t.strftime('%Y-%m-%d'), gio_vn=t.strftime('%H:%M'), hang_muc=a.hang_muc, canh=a.canh, loai=c['loai'][0],
             credit=f'{a.credit:g}', clip=a.clip, lan_lam=1 + sum(x['hang_muc'] == a.hang_muc and x['canh'] == a.canh for x in cu),
             dat_qc='co' if a.ket_qua == 'ok' and a.qc is not None and a.qc >= c.get('nguong_qc', dk['nguong_qc']) else 'khong',
             ghi_chu=(f'VUOT DUYET: {canh_bao}. ' if canh_bao else '') + a.ghi_chu, ma_viec=a.ma_viec or f'CC-{n:04d}', asset_id=f'{a.hang_muc}-{a.canh}-{n:04d}' if a.clip else '',
             nha_cung_cap=c['id'], model=(c.get('mcp') or {}).get('model') or c['ten'], giay_tao='' if a.giay_tao is None else f'{a.giay_tao:g}', qc='' if a.qc is None else f'{a.qc:g}',
             nhan_vat=a.nhan_vat.replace(',', '+'), prompt_ver=a.prompt_ver, cai_dat=a.cai_dat, ket_qua=a.ket_qua, trang_thai='cho-duyet' if a.clip else '', duyet=a.duyet)
    moi = not os.path.exists(SO_CC)
    with open(SO_CC, 'a', encoding='utf-8', newline='') as h:
        w = csv.DictWriter(h, COT, lineterminator='\n')
        if moi:
            w.writeheader()
        w.writerow(r)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    if canh_bao:
        print('CANH BAO: ' + canh_bao, file=sys.stderr); sys.exit(3)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest='lenh', required=True)
    c = s.add_parser('chon'); g = s.add_parser('ghi'); s.add_parser('bao-cao')
    for x in (c, g):
        x.add_argument('--hang-muc', required=True); x.add_argument('--canh', required=True)
        x.add_argument('--nhan-vat', default=''); x.add_argument('--duyet', default='')
    c.add_argument('--loai', required=True, choices=['video', 'anh', 'nhac', 'dung', 'nang-net'])
    c.add_argument('--giay', type=float); c.add_argument('--do-phan-giai')
    c.add_argument('--flow-con', type=float); c.add_argument('--fl-con', type=float, help='so du tu flashloop_get_credits')
    c.add_argument('--muc-dich', choices=['dang', 'thu'], default='dang'); c.add_argument('--uu-tien', choices=['chi-phi', 'chat-luong'], default='chi-phi')
    c.add_argument('--da-duyet', help='duong dan san pham da duyet'); c.add_argument('--tat', help='id cong cu dang hong, cach nhau dau phay')
    g.add_argument('--cong-cu', required=True); g.add_argument('--credit', type=float, required=True); g.add_argument('--clip', default='')
    g.add_argument('--qc', type=float); g.add_argument('--giay-tao', type=float); g.add_argument('--ket-qua', choices=['ok', 'loi', 'chan'], default='ok')
    for x in ('--ma-viec', '--prompt-ver', '--cai-dat', '--ghi-chu'):
        g.add_argument(x, default='')
    a = p.parse_args()
    if a.lenh == 'ghi':
        return ghi(a)
    print(json.dumps(chon(a) if a.lenh == 'chon' else do_thuc_te(), ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
