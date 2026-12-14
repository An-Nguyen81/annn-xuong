"""Sáng tác 1 bài nhạc bằng ACE-Step 1.5 qua Hugging Face Space chính thức (ZeroGPU) – không cần GPU riêng.
Đầu vào: file JSON {"ten": "...", "style": "mô tả phong cách (tiếng Anh)", "lyrics": "lời có [verse]/[chorus]", "duration": 60}
Dùng: python acestep_space.py bai.json out_dir [--space ACE-Step/Ace-Step-v1.5] [--start 1]
Biến môi trường: ACESTEP_BATCH = số bản mỗi lần gọi (mặc định "batch" trong JSON, hoặc 1);
ACESTEP_MODEL = ép model (ưu tiên hơn "model" trong JSON). --start = số thứ tự file đầu ra đầu tiên (gọi nhiều lần không ghi đè).
Có HF_TOKEN trong môi trường thì dùng (quota ZeroGPU cao hơn); không có thì chạy ẩn danh.
Script tự đọc API của Space và điền tham số theo tên (lyrics / caption-prompt-tags / duration), các tham số khác để mặc định.
"""
import argparse, json, os, shutil, sys


def gen_wrapper_kwargs(ep, s):
    """Space chính thức ACE-Step 1.5: endpoint /generation_wrapper (49 tham số, đa số không tên) -> điền theo nhãn."""
    kw = {}
    for p in ep['parameters']:
        n, lab = p.get('parameter_name'), (p.get('label') or '').strip().lower()
        if n == 'selected_model' and (s.get('model') or os.environ.get('ACESTEP_MODEL')): v = os.environ.get('ACESTEP_MODEL') or s['model']
        elif n == 'generation_mode': v = 'custom'
        elif lab == 'song description': v = ''
        elif lab == 'prompt': v = s['style']
        elif lab == 'lyrics': v = s['lyrics']
        elif lab.startswith('bpm'): v = s.get('bpm', 0)
        elif lab == 'vocal language': v = s.get('lang', 'unknown')
        elif lab.startswith('audio duration'): v = s.get('duration', 60)
        elif lab == 'batch size': v = int(os.environ.get('ACESTEP_BATCH') or s.get('batch', 1))
        elif lab == 'audio format': v = 'mp3'
        elif p.get('parameter_has_default'): v = p.get('parameter_default')
        else: v = '' if p.get('component') == 'Textbox' else None
        kw[n] = v
    return kw


def pick(api):
    eps = api.get('named_endpoints', {})
    if '/generation_wrapper' in eps: return (99, '/generation_wrapper', eps['/generation_wrapper'])
    best = None
    for name, ep in eps.items():
        ps = ep.get('parameters', [])
        keys = ' '.join((p.get('parameter_name') or '') + ' ' + (p.get('label') or '') for p in ps).lower()
        score = ('lyric' in keys) * 3 + any(k in keys for k in ('caption', 'prompt', 'tags', 'style')) * 2 + ('duration' in keys)
        score += ('generate' in name.lower()) * 2
        if score >= 5 and (not best or score > best[0]): best = (score, name, ep)
    return best


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('song'); ap.add_argument('out_dir')
    ap.add_argument('--space', default=os.environ.get('ACESTEP_SPACE', 'ACE-Step/Ace-Step-v1.5'))
    ap.add_argument('--start', type=int, default=1)
    a = ap.parse_args()
    from gradio_client import Client
    s = json.load(open(a.song, encoding='utf-8'))
    c = Client(a.space, token=os.environ.get('HF_TOKEN') or None)
    api = c.view_api(return_format='dict', print_info=False)
    json.dump(api, open(os.path.join(a.out_dir, 'space_api.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
    got = pick(api)
    if not got:
        print('Không tìm thấy endpoint sinh nhạc. Các endpoint:', list(api.get('named_endpoints', {}))); sys.exit(2)
    _, name, ep = got
    kw, missing = {}, []
    if name == '/generation_wrapper':
        kw = gen_wrapper_kwargs(ep, s)
    else:
        for p in ep['parameters']:
            n = p.get('parameter_name'); lab = ((n or '') + ' ' + (p.get('label') or '')).lower()
            if 'lyric' in lab: kw[n] = s['lyrics']
            elif any(k in lab for k in ('caption', 'prompt', 'tags', 'style')) and 'negative' not in lab: kw[n] = s['style']
            elif 'duration' in lab: kw[n] = s.get('duration', 60)
            elif 'language' in lab: kw[n] = s.get('lang', 'en')
            elif not p.get('parameter_has_default'): missing.append(n)
    print('Endpoint:', name, '| điền:', {k: (str(v)[:30]) for k, v in kw.items() if k in ('param_4', 'param_5', 'param_9', 'param_15', 'param_16') or 'lyric' in str(k)}, '| thiếu:', missing)
    res = c.predict(api_name=name, **kw)
    files = []
    def walk(x):
        if isinstance(x, str) and os.path.isfile(x): files.append(x)
        elif isinstance(x, dict): [walk(v) for v in x.values()]
        elif isinstance(x, (list, tuple)): [walk(v) for v in x]
    walk(res)
    audio = [f for f in files if f.lower().endswith(('.mp3', '.wav', '.flac', '.ogg', '.m4a'))]
    if not audio: print('Không nhận được file âm thanh. Kết quả:', str(res)[:800]); sys.exit(3)
    for i, f in enumerate(audio):
        dst = os.path.join(a.out_dir, f"{s['ten']}_{a.start + i}{os.path.splitext(f)[1]}"); shutil.copy(f, dst); print('ra:', dst)


if __name__ == '__main__':
    main()
