#!/usr/bin/env python3
"""HOC LINK: phan tich link An gui qua Telegram (hang _he-thong/link_queue.jsonl, do duyet.py ghi).
Moi lan chay xu ly toi da 5 link "cho": yt-dlp (info + phu de + video thap) / trang web / GitHub README
-> Gemini 2.5 Flash phan loai {phim, nhac, he_thong, khac} + phan tich -> ghi markdown + INDEX -> bao Telegram.
CHI DE XUAT, khong cai gi. Bien moi truong: GEMINI_API_KEY, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, GH_TOKEN, GITHUB_REPOSITORY.
"""
import glob, html, json, mimetypes, os, re, subprocess, sys, tempfile, time
import urllib.error, urllib.parse, urllib.request
from datetime import datetime, timezone, timedelta

HANG = '_he-thong/link_queue.jsonl'
GOC = 'ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING'
NOI_LUU = {
    'phim': f'{GOC}/KENH_GANUNA/HOC_LINK',
    'nhac': f'{GOC}/KENH_NHAC_THIEU_NHI/HOC_LINK',
    'he_thong': '_he-thong/de-xuat',
    'khac': '_he-thong/kien-thuc',
}
CHO_DUYET = '_he-thong/cho-an-duyet.md'
TOI_DA = 5
VN = timezone(timedelta(hours=7))
KEY = os.environ.get('GEMINI_API_KEY', '').strip()
TOK = os.environ.get('TELEGRAM_BOT_TOKEN', '').strip()
CHAT = os.environ.get('TELEGRAM_CHAT_ID', '').strip()
GH = os.environ.get('GH_TOKEN', '').strip()
MODEL = 'gemini-2.5-flash'
MODELS = [MODEL, 'gemini-3.5-flash-lite', 'gemini-3.8-flash']  # 2.5-flash hay het quota free
API = 'https://generativelanguage.googleapis.com'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'


def an(s):
    """Che token/key truoc khi in ra log."""
    s = str(s)
    for k in (KEY, TOK, GH):
        if k:
            s = s.replace(k, '***')
    return s


def log(*a):
    print(an(' '.join(str(x) for x in a)), flush=True)


def http(url, data=None, headers=None, method=None, timeout=120, raw=False):
    h = {'User-Agent': UA}
    h.update(headers or {})
    if isinstance(data, (dict, list)):
        data = json.dumps(data).encode()
        h.setdefault('Content-Type', 'application/json')
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read()
            return (body, dict(r.headers)) if raw else body
    except urllib.error.HTTPError as e:
        raise RuntimeError(f'HTTP {e.code}: {an(e.read()[:300].decode("utf-8", "ignore"))}') from None


def gui_tg(txt):
    if not TOK or not CHAT:
        log('(khong co telegram) ' + txt); return
    try:
        http(f'https://api.telegram.org/bot{TOK}/sendMessage',
             {'chat_id': CHAT, 'text': txt[:4000], 'disable_web_page_preview': True}, timeout=30)
    except Exception as e:
        log('tg loi', e)


# ---------- phan luong ----------
def luong(url):
    h = urllib.parse.urlparse(url).netloc.lower()
    if re.search(r'(^|\.)(youtube\.com|youtu\.be)$', h):
        return 'youtube'
    if re.search(r'(^|\.)(tiktok\.com|facebook\.com|fb\.watch|fb\.com|instagram\.com|douyin\.com)$', h):
        return 'mxh'
    if h in ('github.com', 'www.github.com') and len([x for x in urllib.parse.urlparse(url).path.split('/') if x]) >= 2:
        return 'github'
    if re.search(r'(^|\.)(vimeo\.com|dailymotion\.com|bilibili\.com|twitter\.com|x\.com)$', h):
        return 'video'
    return 'web'


def doan_loai(url, info):
    """Phan loai tho khi khong co Gemini."""
    if luong(url) == 'github':
        return 'he_thong'
    t = ' '.join(str(info.get(k, '')) for k in ('title', 'description', 'categories', 'tags')).lower()
    if re.search(r'nursery|song|music|nhạc|bài hát|thiếu nhi|lyrics|karaoke', t):
        return 'nhac'
    if re.search(r'cartoon|animation|hoạt hình|phim|episode|tập', t):
        return 'phim'
    return 'khac'


# ---------- lay noi dung ----------
def vtt_sang_chu(f):
    out = []
    for d in open(f, encoding='utf-8', errors='ignore'):
        d = d.strip()
        if not d or d.startswith(('WEBVTT', 'Kind:', 'Language:', 'NOTE')) or '-->' in d or d.isdigit():
            continue
        d = re.sub(r'<[^>]+>', '', html.unescape(d)).strip()
        if d and (not out or out[-1] != d):
            out.append(d)
    return ' '.join(out)


def yt_dlp(args, timeout=300):
    for them in ([], ['--impersonate', 'chrome']):
        cmd = ['yt-dlp', '--no-warnings', '--no-playlist', '--socket-timeout', '30'] + them + args
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        if r.returncode == 0:
            return True, ''
        loi = (r.stderr or r.stdout).strip().splitlines()
        loi = loi[-1] if loi else 'yt-dlp loi'
        log('yt-dlp', 'impersonate' if them else 'thuong', '->', loi[:300])
    return False, loi


def lay_video(url, thu_muc, tai_video):
    """info.json + phu de (vi/en) + (tuy chon) video <=480p. Tra ve dict."""
    kq = {'info': {}, 'phu_de': '', 'video': None, 'loi': ''}
    ok, loi = yt_dlp(['--skip-download', '--write-info-json', '--write-subs', '--write-auto-subs',
                      '--sub-langs', 'vi.*,vi,en.*,en,-live_chat', '--sub-format', 'vtt/best', '--convert-subs', 'vtt',
                      '-o', f'{thu_muc}/v.%(ext)s', url])
    fj = glob.glob(f'{thu_muc}/*.info.json')
    if fj:
        i = json.load(open(fj[0], encoding='utf-8'))
        kq['info'] = {k: i.get(k) for k in ('title', 'description', 'uploader', 'channel', 'channel_follower_count',
                                            'view_count', 'like_count', 'comment_count', 'duration', 'upload_date',
                                            'tags', 'categories', 'webpage_url', 'width', 'height')}
    else:
        kq['loi'] = loi or 'khong lay duoc info'
    subs = sorted(glob.glob(f'{thu_muc}/*.vtt'), key=lambda f: (0 if '.vi' in f else 1, f))
    if subs:
        kq['phu_de'] = vtt_sang_chu(subs[0])[:20000]
    dur = kq['info'].get('duration') or 0
    if tai_video and (fj and dur and dur <= 600):
        ok, loi2 = yt_dlp(['-f', 'b[height<=480][ext=mp4]/b[height<=480]/w[ext=mp4]/w', '--max-filesize', '90M',
                           '-o', f'{thu_muc}/video.%(ext)s', url], timeout=600)
        vs = [f for f in glob.glob(f'{thu_muc}/video.*') if not f.endswith(('.part', '.json', '.vtt'))]
        if vs:
            kq['video'] = vs[0]
        else:
            log('khong tai duoc video:', loi2)
    return kq


def oembed_youtube(url):
    try:
        j = json.loads(http('https://www.youtube.com/oembed?format=json&url=' + urllib.parse.quote(url, safe=''), timeout=30))
        return {'title': j.get('title'), 'uploader': j.get('author_name'), 'webpage_url': url}
    except Exception as e:
        log('oembed loi', e)
        return {}


def lay_github(url):
    p = [x for x in urllib.parse.urlparse(url).path.split('/') if x]
    o, r = p[0], re.sub(r'\.git$', '', p[1])
    h = {'Accept': 'application/vnd.github+json'}
    if GH:
        h['Authorization'] = f'Bearer {GH}'
    info = {}
    try:
        j = json.loads(http(f'https://api.github.com/repos/{o}/{r}', headers=h, timeout=30))
        info = {'title': j.get('full_name'), 'description': j.get('description'), 'stars': j.get('stargazers_count'),
                'forks': j.get('forks_count'), 'license': (j.get('license') or {}).get('spdx_id'),
                'language': j.get('language'), 'topics': j.get('topics'), 'pushed_at': j.get('pushed_at'),
                'homepage': j.get('homepage'), 'archived': j.get('archived'), 'webpage_url': j.get('html_url')}
    except Exception as e:
        log('github api loi', e)
    readme = ''
    try:
        h2 = dict(h, Accept='application/vnd.github.raw')
        readme = http(f'https://api.github.com/repos/{o}/{r}/readme', headers=h2, timeout=30).decode('utf-8', 'ignore')
    except Exception as e:
        log('readme loi', e)
    return info, readme[:30000]


def lay_web(url):
    from bs4 import BeautifulSoup
    raw = http(url, headers={'Accept': 'text/html,*/*', 'Accept-Language': 'vi,en;q=0.8'}, timeout=45)
    s = BeautifulSoup(raw, 'html.parser')
    for t in s(['script', 'style', 'noscript', 'nav', 'footer', 'header', 'aside', 'form', 'svg']):
        t.decompose()
    tieu_de = (s.title.string or '').strip() if s.title else ''
    md = s.find('meta', attrs={'name': 'description'}) or s.find('meta', attrs={'property': 'og:description'})
    goc = s.find('article') or s.find('main') or s.body or s
    dong = []
    for t in goc.find_all(['h1', 'h2', 'h3', 'p', 'li', 'pre', 'blockquote']):
        x = ' '.join(t.get_text(' ', strip=True).split())
        if len(x) > 2 and (not dong or dong[-1] != x):
            dong.append(('## ' if t.name in ('h1', 'h2', 'h3') else '') + x)
    return {'title': tieu_de, 'description': md.get('content') if md else '', 'webpage_url': url}, '\n'.join(dong)[:30000]


# ---------- Gemini ----------
def gm_tai_len(f):
    mime = mimetypes.guess_type(f)[0] or 'video/mp4'
    n = os.path.getsize(f)
    _, hd = http(f'{API}/upload/v1beta/files', {'file': {'display_name': os.path.basename(f)}}, raw=True,
                 headers={'x-goog-api-key': KEY, 'X-Goog-Upload-Protocol': 'resumable', 'X-Goog-Upload-Command': 'start',
                          'X-Goog-Upload-Header-Content-Length': str(n), 'X-Goog-Upload-Header-Content-Type': mime})
    up = {k.lower(): v for k, v in hd.items()}['x-goog-upload-url']
    j = json.loads(http(up, open(f, 'rb').read(), timeout=600,
                        headers={'Content-Length': str(n), 'X-Goog-Upload-Offset': '0',
                                 'X-Goog-Upload-Command': 'upload, finalize'}))['file']
    for _ in range(60):
        if j.get('state') == 'ACTIVE':
            return j['uri'], mime
        if j.get('state') == 'FAILED':
            raise RuntimeError('Gemini xu ly video that bai')
        time.sleep(5)
        j = json.loads(http(f"{API}/v1beta/{j['name']}", headers={'x-goog-api-key': KEY}, timeout=30))
    raise RuntimeError('Gemini xu ly video qua lau')


HUONG_DAN = """Bạn là trợ lý phân tích nội dung cho An (người Việt) — An làm 2 kênh YouTube: (1) phim hoạt hình "Ga & Na" (series thiếu nhi, nhân vật gà Ga và Na), (2) kênh nhạc thiếu nhi; và xây hệ thống AI cá nhân (Claude + n8n + GitHub Actions + MCP, ưu tiên local-first, miễn phí).
An vừa gửi 1 link. Hãy XEM/ĐỌC nội dung đính kèm (video, phụ đề, metadata, nội dung trang) rồi:
1) Phân loại đúng 1 loại:
 - "phim": video hoạt hình/phim ngắn/hài/kể chuyện (có thể học cách làm phim)
 - "nhac": bài hát, MV, nhạc (nhất là nhạc thiếu nhi)
 - "he_thong": công cụ, phần mềm, repo GitHub, AI tool, workflow, hướng dẫn kỹ thuật có thể dùng cho hệ thống của An
 - "khac": mọi thứ còn lại
2) Viết phần "phan_tich" bằng tiếng Việt, markdown (dùng ### cho tiêu đề mục), cụ thể, dựa trên cái THẬT SỰ thấy/nghe — nếu không xem được video thì nói rõ là phân tích từ metadata/phụ đề:
 - phim: ### Cốt truyện & gag (diễn biến theo mốc thời gian), ### Nhân vật & tạo hình, ### Nhịp cắt (ước lượng số cảnh, độ dài cảnh trung bình), ### Hook 3 giây đầu, ### Góc máy, ### Âm thanh (nhạc, SFX, lồng tiếng), ### Vì sao viral, ### Áp dụng cho Ga & Na (3–5 điểm cụ thể, làm được ngay)
 - nhac: ### Thể loại, ### BPM ước lượng, ### Cấu trúc (intro/verse/chorus… kèm mốc thời gian), ### Hook, ### Lặp từ/giai điệu, ### Nhạc cụ, ### Giọng hát, ### Hình ảnh MV, ### Áp dụng cho kênh nhạc thiếu nhi (3–5 điểm cụ thể)
 - he_thong: ### Là gì, ### Làm được gì, ### License, ### Chi phí, ### Độ hợp với hệ An: CAO/TB/THẤP (giải thích), ### Rủi ro (bảo mật, phụ thuộc, bảo trì), ### Lệnh cài (chỉ để tham khảo) — CHỈ ĐỀ XUẤT, không tự cài
 - khac: ### Tóm tắt, ### Điểm đáng nhớ
3) "ten": tên ngắn của nội dung/tool (≤ 6 từ). "tom_tat": 1 câu ≤ 25 từ. "y_chinh": đúng 3 ý chính, mỗi ý ≤ 15 từ. "viec_de_xuat": 1 việc An nên làm tiếp (≤ 20 từ).
Trả về JSON đúng schema."""

SCHEMA = {'type': 'OBJECT', 'properties': {
    'loai': {'type': 'STRING', 'enum': ['phim', 'nhac', 'he_thong', 'khac']},
    'ten': {'type': 'STRING'}, 'tom_tat': {'type': 'STRING'},
    'y_chinh': {'type': 'ARRAY', 'items': {'type': 'STRING'}},
    'viec_de_xuat': {'type': 'STRING'}, 'phan_tich': {'type': 'STRING'}},
    'required': ['loai', 'ten', 'tom_tat', 'y_chinh', 'viec_de_xuat', 'phan_tich']}


def gm_goi(parts):
    body = {'contents': [{'role': 'user', 'parts': parts}],
            'generationConfig': {'responseMimeType': 'application/json', 'responseSchema': SCHEMA,
                                 'temperature': 0.4, 'maxOutputTokens': 16384,
                                 'mediaResolution': 'MEDIA_RESOLUTION_LOW'}}
    for lan in range(3 * len(MODELS)):
        m = MODELS[lan // 3]
        try:
            j = json.loads(http(f'{API}/v1beta/models/{m}:generateContent', body,
                                headers={'x-goog-api-key': KEY}, timeout=600))
            c = (j.get('candidates') or [{}])[0]
            txt = ''.join(p.get('text', '') for p in (c.get('content') or {}).get('parts', []))
            if not txt:
                raise RuntimeError('Gemini tra rong: ' + str(c.get('finishReason') or j.get('promptFeedback'))[:200])
            return json.loads(txt)
        except Exception as e:
            log(f'gemini {m} lan {lan % 3 + 1} loi:', e)
            if 'HTTP 400' in str(e) and 'mediaResolution' not in str(e):
                raise
            if lan == 3 * len(MODELS) - 1:
                raise
            if 'HTTP 429' in str(e) or 'HTTP 404' in str(e) or 'HTTP 400' in str(e):
                continue  # het quota / model khong ho tro -> thu lan sau (cuoi cung sang model ke)
            time.sleep(20 * (lan % 3 + 1))


def phan_tich(x, nd):
    """x: muc hang; nd: noi dung da lay. Tra ve dict ket qua Gemini."""
    ngu_canh = (f"LINK: {x['url']}\nLời An gửi kèm: {x.get('text_kem') or '(không)'}\n"
                f"METADATA: {json.dumps(nd['info'], ensure_ascii=False)[:6000]}\n")
    if nd.get('phu_de'):
        ngu_canh += f"PHỤ ĐỀ/LỜI THOẠI:\n{nd['phu_de'][:15000]}\n"
    if nd.get('van_ban'):
        ngu_canh += f"NỘI DUNG TRANG/README:\n{nd['van_ban'][:25000]}\n"
    media = []
    if nd.get('video'):
        uri, mime = gm_tai_len(nd['video'])
        media = [{'file_data': {'file_uri': uri, 'mime_type': mime}}]
        ngu_canh += '(Có đính kèm file video đã tải về — hãy xem và nghe.)\n'
    elif nd.get('yt_url'):
        p = {'file_data': {'file_uri': nd['yt_url']}}
        if (nd['info'].get('duration') or 0) > 600:
            p['video_metadata'] = {'end_offset': '600s'}
            ngu_canh += '(Video dài, chỉ xem 10 phút đầu.)\n'
        media = [p]
        ngu_canh += '(Có đính kèm video YouTube — hãy xem và nghe.)\n'
    try:
        return gm_goi(media + [{'text': HUONG_DAN + '\n\n' + ngu_canh}])
    except Exception as e:
        if not media:
            raise
        log('gemini voi video loi, thu lai chi bang chu:', e)
        return gm_goi([{'text': HUONG_DAN + '\n\n' + ngu_canh + '(KHÔNG xem được video, chỉ phân tích từ chữ.)\n'}])


# ---------- ghi file ----------
def slug(s, n=40):
    s = re.sub(r'[^\w-]+', '-', str(s or ''), flags=re.U).strip('-')
    return s[:n] or 'link'


def ghi_ket_qua(x, nd, kq, loai, ngay):
    d = NOI_LUU[loai]
    os.makedirs(d, exist_ok=True)
    f = f"{d}/{ngay}_{slug(x['id'])}.md"
    i = nd['info']
    ten = kq.get('ten') or i.get('title') or x['url']
    meta = [f"- Link: {x['url']}", f"- An gửi: {x.get('date', '')}" + (f" — \"{x['text_kem']}\"" if x.get('text_kem') else ''),
            f"- Loại: **{loai}**"]
    for k, nhan in (('title', 'Tiêu đề'), ('uploader', 'Kênh/tác giả'), ('view_count', 'Lượt xem'),
                    ('like_count', 'Lượt thích'), ('duration', 'Thời lượng (s)'), ('upload_date', 'Ngày đăng'),
                    ('stars', 'Sao GitHub'), ('license', 'License'), ('language', 'Ngôn ngữ')):
        if i.get(k) not in (None, '', []):
            meta.append(f'- {nhan}: {i[k]}')
    meta.append(f"- Nguồn phân tích: {nd.get('nguon', '')}")
    md = [f'# {ten}', '', *meta, '']
    if kq.get('tom_tat'):
        md += ['## Tóm tắt', kq['tom_tat'], '']
    if kq.get('y_chinh'):
        md += ['## 3 ý chính', *[f'- {y}' for y in kq['y_chinh'][:3]], '']
    if kq.get('viec_de_xuat'):
        md += ['## Việc đề xuất', f"- [ ] {kq['viec_de_xuat']}", '']
    if kq.get('phan_tich'):
        md += ['## Phân tích', kq['phan_tich'].strip(), '']
    if i.get('description'):
        md += ['## Mô tả gốc', '```', str(i['description'])[:3000], '```', '']
    if nd.get('phu_de'):
        md += ['## Phụ đề (trích)', '```', nd['phu_de'][:6000], '```', '']
    elif nd.get('van_ban') and not kq.get('phan_tich'):
        md += ['## Nội dung trang (trích)', '```', nd['van_ban'][:6000], '```', '']
    md += [f"_Tạo tự động bởi scripts/hoc_link.py lúc {datetime.now(VN):%d/%m/%Y %H:%M}._", '']
    open(f, 'w', encoding='utf-8').write('\n'.join(md))
    # INDEX de kich ban / bai hat sau doc
    fi = f'{d}/INDEX.md'
    if not os.path.exists(fi):
        open(fi, 'w', encoding='utf-8').write(f'# Học từ link — {loai}\n\nMỗi dòng: ngày | tên | tóm tắt | file. Mới nhất ở cuối.\n\n')
    tt = (kq.get('tom_tat') or i.get('title') or '').replace('\n', ' ').replace('|', '/')
    with open(fi, 'a', encoding='utf-8') as fh:
        fh.write(f"- {ngay} | {str(ten).replace('|', '/')} | {tt} | [{os.path.basename(f)}]({os.path.basename(f)})\n")
    if loai == 'he_thong':
        if not os.path.exists(CHO_DUYET):
            open(CHO_DUYET, 'w', encoding='utf-8').write('# Việc chờ An duyệt\n\nĐánh [x] khi đã duyệt. Hệ thống CHỈ ĐỀ XUẤT, không tự cài.\n\n')
        with open(CHO_DUYET, 'a', encoding='utf-8') as fh:
            fh.write(f"- [ ] {datetime.now(VN):%d/%m/%Y} | Hệ thống | Duyệt đề xuất cài {ten} | {f}\n")
    return f


# ---------- xu ly 1 link ----------
def xu_ly(x, tmp):
    url = x['url']
    lu = luong(url)
    nd = {'info': {}, 'phu_de': '', 'video': None, 'van_ban': '', 'yt_url': None, 'nguon': lu}
    if lu in ('youtube', 'mxh', 'video'):
        v = lay_video(url, tmp, tai_video=(lu != 'youtube') and bool(KEY))
        nd.update(info=v['info'], phu_de=v['phu_de'], video=v['video'])
        if lu == 'youtube':
            nd['yt_url'] = (v['info'].get('webpage_url') or url) if not v['video'] else None
            if not nd['info']:
                nd['info'] = oembed_youtube(url)
                nd['nguon'] += ' (yt-dlp bị chặn, dùng oEmbed + Gemini xem URL)'
        elif not v['info'] and not v['video']:
            return None, 'can_may_An', f"tải bị chặn ({v['loi'][:120]})"
        nd['nguon'] += ' + video' if nd['video'] else (' + URL YouTube' if nd['yt_url'] else '')
        nd['nguon'] += ' + phụ đề' if nd['phu_de'] else ''
    elif lu == 'github':
        nd['info'], nd['van_ban'] = lay_github(url)
        nd['nguon'] = 'GitHub API + README'
    else:
        try:
            nd['info'], nd['van_ban'] = lay_web(url)
            nd['nguon'] = 'nội dung trang web'
        except Exception as e:
            # co the la trang video khac -> thu yt-dlp
            v = lay_video(url, tmp, tai_video=bool(KEY))
            if not v['info']:
                return None, f'loi: khong doc duoc trang ({an(e)[:100]})', ''
            nd.update(info=v['info'], phu_de=v['phu_de'], video=v['video'], nguon='yt-dlp')
    if not KEY:
        kq = {'ten': nd['info'].get('title') or url, 'tom_tat': '', 'y_chinh': [], 'viec_de_xuat': 'Thêm GEMINI_API_KEY để phân tích', 'phan_tich': ''}
        loai = doan_loai(url, nd['info'])
        return (kq, loai, nd), 'loi: chua co Gemini key', ''
    kq = phan_tich(x, nd)
    loai = kq.get('loai') if kq.get('loai') in NOI_LUU else 'khac'
    return (kq, loai, nd), 'xong', ''


def doc_hang():
    out = []
    if os.path.exists(HANG):
        for d in open(HANG, encoding='utf-8'):
            if d.strip():
                try:
                    out.append(json.loads(d))
                except Exception:
                    pass
    return out


def git(*a, check=False):
    r = subprocess.run(['git', *a], capture_output=True, text=True)
    if r.returncode and check:
        raise RuntimeError(an(r.stderr[-300:]))
    return r


def day_len(trang_thai):
    """Commit file ket qua, roi cap nhat trang_thai tren ban hang MOI NHAT (tranh de link nhip-tim vua them)."""
    git('add', '-A', '--', '.', f':(exclude){HANG}', check=True)
    if git('diff', '--cached', '--quiet').returncode:
        git('commit', '-qm', 'Hoc link: ket qua phan tich', check=True)
    git('checkout', '--', HANG)
    for lan in range(3):
        if git('pull', '-q', '--rebase', 'origin', 'main').returncode:
            git('rebase', '--abort')
            time.sleep(5); continue
        hang = doc_hang()
        for h in hang:
            if h.get('id') in trang_thai:
                h['trang_thai'] = trang_thai[h['id']]
        open(HANG, 'w', encoding='utf-8').write(''.join(json.dumps(h, ensure_ascii=False) + '\n' for h in hang))
        git('add', HANG)
        co_commit = git('commit', '-qm', 'Hoc link: cap nhat trang thai').returncode == 0
        if git('push', '-q', 'origin', 'HEAD:main').returncode == 0:
            log('da push'); return True
        if co_commit:
            git('reset', '-q', '--hard', 'HEAD~1')
        time.sleep(5 * (lan + 1))
    log('push that bai 3 lan'); return False


def main():
    os.chdir(subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip() or '.')
    cho = [h for h in doc_hang() if h.get('trang_thai') == 'cho']
    # nhip-tim goi workflow nay TRUOC khi push link moi -> doi toi ~3 phut cho link len
    for _ in range(6):
        if cho or os.environ.get('KHONG_DOI'):
            break
        time.sleep(30)
        git('pull', '-q', '--rebase', 'origin', 'main')
        cho = [h for h in doc_hang() if h.get('trang_thai') == 'cho']
    if not cho:
        log('khong co link cho'); return
    log(f'{len(cho)} link cho, xu ly {min(len(cho), TOI_DA)}')
    ngay = datetime.now(VN).strftime('%Y-%m-%d')
    trang_thai = {}
    for x in cho[:TOI_DA]:
        log('==>', x['id'], x['url'])
        with tempfile.TemporaryDirectory() as tmp:
            try:
                ra, tt, ly_do = xu_ly(x, tmp)
            except Exception as e:
                ra, tt, ly_do = None, f'loi: {an(e)[:150]}', ''
        if ra:
            kq, loai, nd = ra
            f = ghi_ket_qua(x, nd, kq, loai, ngay)
            if tt == 'xong':
                dong = [f"✅ Học link [{loai}] {kq.get('ten', '')[:60]}"]
                dong += [f'• {y[:90]}' for y in (kq.get('y_chinh') or [])[:3]]
                dong += [f"👉 {kq.get('viec_de_xuat', '')[:120]}", f'📄 {f}']
            else:
                dong = [f"⚠️ Chưa có Gemini key — đã lưu metadata{' + phụ đề' if nd.get('phu_de') else ''}",
                        f"🔗 {nd['info'].get('title') or x['url']}"[:120], f'📄 {f}']
            gui_tg('\n'.join(dong[:6]))
        elif tt == 'can_may_An':
            gui_tg(f"🚫 Link bị chặn tải từ máy chủ: {x['url'][:80]}\n👉 Cần máy An (Claude Desktop) mở và học link này.")
        else:
            gui_tg(f"❌ Học link lỗi: {x['url'][:80]}\n{tt[:200]}")
        trang_thai[x['id']] = tt
        if ly_do:
            log('   ly do:', ly_do)
        log('   ->', trang_thai[x['id']])
    day_len(trang_thai)
    con = len(cho) - TOI_DA
    if con > 0 and os.environ.get('GITHUB_REPOSITORY'):
        subprocess.run(['gh', 'workflow', 'run', 'hoc-link.yml', '-R', os.environ['GITHUB_REPOSITORY']], check=False)
        log(f'con {con} link, da goi lai workflow')


if __name__ == '__main__':
    main()
