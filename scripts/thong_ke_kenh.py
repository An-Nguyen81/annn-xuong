#!/usr/bin/env python3
"""Bao cao tang truong kenh YouTube hang ngay qua Telegram (chi doc, khong ton quota dang).
Moi kenh co khoa (YT_REFRESH_TOKEN = Ga Nu Na, YT_REFRESH_TOKEN_PHIM = Xom Minh TV) -> so nguoi dang ky, tong view,
so video, 5 video moi nhat (view/like). Luu lich su vao bao-cao/kenh/<ngay>.json de so sanh hom truoc."""
import json, os, glob, urllib.request, urllib.parse
from datetime import datetime, timezone, timedelta
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

VN = datetime.now(timezone.utc) + timedelta(hours=7)
os.makedirs('bao-cao/kenh', exist_ok=True)
cu = sorted(glob.glob('bao-cao/kenh/*.json'))
truoc = json.load(open(cu[-1])) if cu else {}
nay, dong = {}, [f'📊 Kênh YouTube – {VN:%d/%m %H:%M}']
KENH = (('Ga Nu Na', 'YT_REFRESH_TOKEN', 'YT_CLIENT_ID', 'YT_CLIENT_SECRET'),
        ('Xóm Mình TV', 'YT_REFRESH_TOKEN_PHIM', 'YT_CLIENT_ID', 'YT_CLIENT_SECRET'),
        ('GaNa Toons', 'YT_REFRESH_TOKEN_GANA_TOONS', 'YT_GANA_CLIENT_ID', 'YT_GANA_CLIENT_SECRET'),
        ('GaNa Music', 'YT_REFRESH_TOKEN_GANA_MUSIC', 'YT_GANA_CLIENT_ID', 'YT_GANA_CLIENT_SECRET'))
for ten, bien, cid, csec in KENH:
    tok = os.environ.get(bien, '').strip()
    if not tok:
        dong.append(f'• {ten}: chưa có khoá đọc ({bien})'); continue
    try:
        cr = Credentials(None, refresh_token=tok, client_id=os.environ.get(cid, ''), client_secret=os.environ.get(csec, ''),
                         token_uri='https://oauth2.googleapis.com/token')
        yt = build('youtube', 'v3', credentials=cr, cache_discovery=False)
        ch = yt.channels().list(part='statistics,contentDetails', mine=True).execute()['items'][0]
        st = ch['statistics']; up = ch['contentDetails']['relatedPlaylists']['uploads']
        ids = [i['contentDetails']['videoId'] for i in yt.playlistItems().list(part='contentDetails', playlistId=up, maxResults=5).execute().get('items', [])]
        vs = yt.videos().list(part='snippet,statistics', id=','.join(ids)).execute().get('items', []) if ids else []
        sub, view = int(st.get('subscriberCount', 0)), int(st.get('viewCount', 0))
        t = truoc.get(ten, {})
        dong.append(f"• {ten}: {sub} đăng ký ({sub - t.get('sub', sub):+d}), {view} view ({view - t.get('view', view):+d}), {st.get('videoCount')} video")
        for v in vs:
            s = v['statistics']; dong.append(f"   – {v['snippet']['title'][:45]}: {s.get('viewCount', 0)} view, {s.get('likeCount', 0)} like")
        nay[ten] = {'sub': sub, 'view': view}
    except Exception as e:
        dong.append(f'• {ten}: lỗi đọc ({str(e)[:80]})')
json.dump(nay, open(f'bao-cao/kenh/{VN:%Y-%m-%d}.json', 'w'))
msg = '\n'.join(dong); print(msg)
tk, chat = os.environ.get('TELEGRAM_BOT_TOKEN', '').strip(), os.environ.get('TELEGRAM_CHAT_ID', '').strip()
if tk:
    urllib.request.urlopen(f'https://api.telegram.org/bot{tk}/sendMessage', data=urllib.parse.urlencode({'chat_id': chat, 'text': msg}).encode(), timeout=30)
