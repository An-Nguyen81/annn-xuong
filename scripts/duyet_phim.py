"""Nut bam va lenh Telegram cho PHIM NGAN (GN-T..) va NHAC (GN-M..) GaNa. Duoc scripts/duyet.py goi moi vong nhip tim.
Nut: "dang:GN-T01" | "bo:GN-T01".  Go tay: "duyet GN-T01" | "dang GN-T01" | "bo GN-T01".
"""
import os, re, subprocess
import kho_phim

NUT_RE = re.compile(r'^(dang|bo):(GN-[TM]\d+)$')
LENH_RE = re.compile(r'^/?(duyệt|duyet|đăng|dang|ok|bỏ|bo)\s+(GN-[TM]\d+)\s*$', re.I)


def hieu(chu, la_nut):
    k = (NUT_RE if la_nut else LENH_RE).match((chu or '').strip())
    if not k:
        return None
    return ('bo' if k.group(1).lower() in ('bo', 'bỏ') else 'dang'), k.group(2).upper()


def goi_dang(ma):
    r = subprocess.run(['gh', 'workflow', 'run', 'dang-fanpage.yml', '-R', os.environ['GITHUB_REPOSITORY'],
                        '-f', f'ma={ma}'], check=False)
    return r.returncode == 0


def xu_ly(lenh, gui, goi=goi_dang, duong_dan=kho_phim.DUONG_DAN):
    viec, ma = lenh
    kho = kho_phim.doc(duong_dan)
    if ma not in kho:
        gui(f'⚠️ Không có mã {ma} trong kho.'); return
    phim = kho[ma]
    ten = f'{ma} "{phim["ten"]}"'
    if phim['trang_thai'] not in kho_phim.DANG_DUOC + ('khong_dat',):
        gui(f'ℹ️ {ten} đang ở trạng thái {phim["trang_thai"]}, không làm lại. {phim.get("link") or ""}'.strip()); return
    if viec == 'bo':
        kho_phim.ghi(kho_phim.cap_nhat(kho, ma, trang_thai='khong_dat', duyet=None), duong_dan)
        gui(f'🗑 {ten}: đã ghi KHÔNG đăng. Bro nhắn lý do cho Claude để sửa.'); return
    if phim['trang_thai'] == 'cho_dang' and kho_phim.vua_duyet(phim):
        return   # bam lap: lenh dau da goi buoc dang
    mo_lai = kho_phim.cap_nhat(kho, ma, trang_thai='cho_dang') if phim['trang_thai'] == 'khong_dat' else kho
    kho_phim.ghi(kho_phim.duyet(mo_lai, ma, 'Telegram'), duong_dan)
    da_goi = goi(ma)
    if not da_goi:   # cho phep bam lai ngay
        kho_phim.ghi(kho_phim.cap_nhat(kho_phim.doc(duong_dan), ma, duyet=None), duong_dan)
    if da_goi:
        gui(f'✅ {ten}: đã nhận duyệt, đang chuyển sang bước đăng Fanpage {kho_phim.ten_kenh(ma)}.')
    else:
        gui(f'⚠️ {ten}: chưa gọi được bước đăng. Bấm lại sau ít phút.')
