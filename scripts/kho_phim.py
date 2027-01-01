"""So kho phim ngan GaNa (phim-ngan/kho-phim.json) va cac chot truoc khi dang."""
import copy, json, os
from datetime import datetime, timedelta, timezone

DUONG_DAN = 'phim-ngan/kho-phim.json'
VN = timezone(timedelta(hours=7))
GIAY_MIN, GIAY_MAX = 3, 90          # gioi han Reels cua Meta
RONG_MIN, CAO_MIN = 540, 960
DAI = 'dai'                         # kieu_fb = 'dai': MV ngang dai, dang dang video thuong, khong phai Reels
DAI_GIAY_MAX = 1200
TEN_TOONS, TEN_MUSIC = 'GaNa Toons', 'GaNa Music'
# Ma tap quyet dinh kenh: GN-T.. = phim, GN-M.. = nhac. Moi kenh mot khoa dang rieng.
KENH = {'GN-T': (TEN_TOONS, 'FB_GANA_MO_DANG'), 'GN-M': (TEN_MUSIC, 'FB_MUSIC_MO_DANG')}
BAM_LAP_GIAY = 120
DANG_DUOC = ('cho_dang', 'loi')     # 'loi' = hong TRUOC buoc cong khai, dang lai an toan


def ten_kenh(ma):
    return KENH[ma[:4]][0]


def bien_mo_dang(ma):
    return KENH[ma[:4]][1]


def bay_gio():
    return datetime.now(VN).isoformat(timespec='seconds')


def doc(duong_dan=DUONG_DAN):
    with open(duong_dan, encoding='utf-8') as f:
        return json.load(f)


def ghi(kho, duong_dan=DUONG_DAN):
    tam = duong_dan + '.tam'
    with open(tam, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(kho, f, ensure_ascii=False, indent=2)
        f.write('\n')
    os.replace(tam, duong_dan)


def cap_nhat(kho, ma, **doi):
    """Tra ve so MOI, khong sua so cu."""
    moi = copy.deepcopy(kho)
    moi[ma].update(doi)
    return moi


def duyet(kho, ma, boi):
    """Lenh duyet gan chat voi dau van tay cua dung ban phim."""
    return cap_nhat(kho, ma, duyet={'luc': bay_gio(), 'boi': boi, 'sha256': kho[ma]['sha256']})


def vua_duyet(phim, giay=BAM_LAP_GIAY):
    """Dung ban nay vua duoc duyet xong (bam nut nhieu lan lien tiep)."""
    d = phim.get('duyet') or {}
    if d.get('sha256') != phim['sha256'] or not d.get('luc'):
        return False
    return datetime.now(VN) - datetime.fromisoformat(d['luc']) < timedelta(seconds=giay)


def ly_do_chan(phim):
    """Danh sach ly do CHUA duoc dang (rong = duoc dang)."""
    ly = []
    if phim.get('trang_thai') not in DANG_DUOC:
        ly.append(f"trạng thái đang là '{phim.get('trang_thai')}'")
    if (phim.get('duyet') or {}).get('sha256') != phim['sha256']:
        ly.append('An chưa bấm duyệt đúng bản phim này')
    if phim.get('kieu_fb') == DAI:
        if not GIAY_MAX < phim['giay'] <= DAI_GIAY_MAX:
            ly.append(f"dài {phim['giay']} giây, video dài chỉ nhận trên {GIAY_MAX} tới {DAI_GIAY_MAX}")
        if phim['cao'] < 720 or phim['rong'] * 9 != phim['cao'] * 16:
            ly.append('khung hình video dài không phải 16:9')
        if not phim.get('loi_dang', '').strip():
            ly.append('thiếu lời đăng')
        return ly
    if not GIAY_MIN <= phim['giay'] <= GIAY_MAX:
        ly.append(f"dài {phim['giay']} giây, Reels chỉ nhận {GIAY_MIN}-{GIAY_MAX}")
    if phim['rong'] < RONG_MIN or phim['cao'] < CAO_MIN or phim['rong'] * 16 != phim['cao'] * 9:
        ly.append('khung hình không phải 9:16')
    if not phim.get('loi_dang', '').strip():
        ly.append('thiếu lời đăng')
    return ly
