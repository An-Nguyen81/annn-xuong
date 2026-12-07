"""Nguồn nhạc 1 (ổn định, trả phí rất rẻ): ACE-Step 1.5 trên fal.ai (~0,0003 USD/giây nhạc → bài 4 phút ≈ 0,07 USD).
Cần biến môi trường FAL_KEY. Dùng: python nhac_fal.py song.json out_dir
Đầu vào giống acestep_space.py: {"ten","lang","duration","bpm","style","lyrics"}. Ra: <ten>_1.mp3
"""
import json, os, subprocess, sys, urllib.request


def main():
    song, out = sys.argv[1], sys.argv[2]
    if not os.environ.get('FAL_KEY'):
        print('Không có FAL_KEY – bỏ qua nguồn fal.ai'); sys.exit(4)
    import fal_client
    s = json.load(open(song, encoding='utf-8'))
    args = {'prompt': s['style'][:512], 'lyrics': s['lyrics'][:4096], 'duration': float(min(600, s.get('duration', 180))),
            'vocal_language': s.get('lang', 'unknown'), 'num_outputs': 1, 'thinking': True}
    if s.get('bpm'):
        args['bpm'] = int(s['bpm'])
    r = fal_client.subscribe('fal-ai/ace-step-1.5', arguments=args, with_logs=False)
    url = (r.get('audios') or [{}])[0].get('audio', {}).get('url') or r.get('audio', {}).get('url')
    if not url:
        print('fal.ai không trả file:', str(r)[:500]); sys.exit(3)
    raw = os.path.join(out, f"{s['ten']}_fal.src")
    urllib.request.urlretrieve(url, raw)
    dst = os.path.join(out, f"{s['ten']}_1.mp3")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-b:a', '192k', dst], check=True)
    os.remove(raw); print('ra:', dst)


if __name__ == '__main__':
    main()
