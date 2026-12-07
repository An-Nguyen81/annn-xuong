"""Tự tải video lên YouTube (YouTube Data API v3) – chạy trong Actions 'Dang YouTube'.
Cần secrets: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (tạo 1 lần bằng scripts/yt_auth.py trên máy An).
Đọc <thu_muc_bai>/youtube.json: [{"file": "TT-..._MV_EN.mp4", "title": "...", "description": "...", "tags": [...],
  "categoryId": "10", "madeForKids": true, "lang": "en", "thumbnail": "..._THUMB_16x9.jpg", "publishAt": "2026-12-08T11:00:00Z"}]
File video lấy từ thư mục tải về của Release (--kq). Kết quả ghi vào <thu_muc_bai>/youtube_ket_qua.json.
LƯU Ý: dự án API chưa qua audit của YouTube thì video bị khoá ở chế độ RIÊNG TƯ (không đổi được) → chỉ bật khi An đã có
dự án đã audit, hoặc đặt biến YT_CHO_PHEP_CHUA_AUDIT=1 để thử.
"""
import json, os, sys, glob
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload


def main():
    bai, kq = sys.argv[1], sys.argv[2]
    meta = json.load(open(os.path.join(bai, 'youtube.json'), encoding='utf-8'))
    cr = Credentials(None, refresh_token=os.environ['YT_REFRESH_TOKEN'], client_id=os.environ['YT_CLIENT_ID'],
                     client_secret=os.environ['YT_CLIENT_SECRET'], token_uri='https://oauth2.googleapis.com/token',
                     scopes=['https://www.googleapis.com/auth/youtube.upload', 'https://www.googleapis.com/auth/youtube'])
    yt = build('youtube', 'v3', credentials=cr, cache_discovery=False)
    out = []
    for m in meta:
        f = (glob.glob(os.path.join(kq, m['file'])) or [None])[0]
        if not f:
            print('Không thấy file', m['file']); continue
        if os.environ.get('YT_DANG_NGAY') == '1':  # An da duyet -> cong khai ngay, bo lich
            m['publishAt'] = None
        st = {'privacyStatus': 'private' if m.get('publishAt') else os.environ.get('YT_PRIVACY', 'public' if os.environ.get('YT_DANG_NGAY') == '1' else 'private'),
              'selfDeclaredMadeForKids': bool(m.get('madeForKids', True)), 'containsSyntheticMedia': True}
        if m.get('publishAt'):
            st['publishAt'] = m['publishAt']
        body = {'snippet': {'title': m['title'][:100], 'description': m['description'][:5000], 'tags': m.get('tags', [])[:30],
                            'categoryId': str(m.get('categoryId', '10')), 'defaultLanguage': m.get('lang', 'en'),
                            'defaultAudioLanguage': m.get('lang', 'en')}, 'status': st}
        r = yt.videos().insert(part='snippet,status', body=body,
                               media_body=MediaFileUpload(f, chunksize=-1, resumable=True)).execute()
        vid = r['id']; print('Đã tải:', vid, m['title'])
        th = m.get('thumbnail') and (glob.glob(os.path.join(kq, m['thumbnail'])) or [None])[0]
        if th:
            try: yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(th)).execute()
            except Exception as e: print('Thumbnail lỗi:', e)
        out.append({'file': m['file'], 'videoId': vid, 'url': f'https://youtu.be/{vid}', 'publishAt': m.get('publishAt')})
    json.dump(out, open(os.path.join(bai, 'youtube_ket_qua.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
