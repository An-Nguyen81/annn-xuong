#!/usr/bin/env python3
"""TAO NHAC ACE-Step 1.5 bang Python API (khong qua Gradio) – dung cho thu nghiem phuong an giong (thu-giong-nhac.yml).
Khac acestep_space.py: dieu khien day du bpm / keyscale / timesignature / vocal_language / seed / thinking (LM) / model DiT,
nap model 1 lan roi tao nhieu ban (khong nap lai moi ban).
Chay TRONG moi truong ACE-Step (vd: cd /tmp/ace && uv run python <duong_dan>/acestep_local.py ...).

Dung: python acestep_local.py <song_vi.json> <thu_muc_ra> --ma A [--pa phuong_an.json] [--caption "..."] [--model acestep-v15-turbo]
         [--lm none|acestep-5Hz-lm-0.6B|acestep-5Hz-lm-1.7B] [--so-ban 4] [--ngan-sach-phut 150] [--ace /tmp/ace]
Ra: <thu_muc_ra>/<ten>_<MA>_<i>.mp3 + <thu_muc_ra>/tao_<MA>.json (seed, thoi gian, cau hinh tung ban).
Caption ACE-Step nen < 512 ky tu (GenerationParams docstring) – script canh bao neu dai hon.
Giay phep: ACE-Step 1.5 MIT. Mien phi, chay CPU GitHub Actions.
"""
import argparse, json, os, random, shutil, sys, time


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('song'); ap.add_argument('ra')
    ap.add_argument('--ma', required=True, help='ma phuong an (A, B, D, E...) – dua vao ten file')
    ap.add_argument('--caption', default='', help='style/caption; bo trong = "style" trong song json')
    ap.add_argument('--model', default='acestep-v15-turbo')
    ap.add_argument('--lm', default='none', help='none = khong dung LM (thinking tat)')
    ap.add_argument('--so-ban', type=int, default=4)
    ap.add_argument('--ngan-sach-phut', type=float, default=150, help='dung tao ban moi khi vuot ngan sach (tinh tu luc bat dau)')
    ap.add_argument('--phut-moi-ban', type=float, default=15, help='uoc luong de khong bat dau ban moi khi khong kip')
    ap.add_argument('--ace', default='/tmp/ace')
    ap.add_argument('--steps', type=int, default=0, help='0 = tu chon (turbo 8, base/sft 50)')
    ap.add_argument('--pa', default='', help='phuong_an.json: lay caption/model/lm cua --ma tu file nay (ghi de tham so dong lenh)')
    a = ap.parse_args()
    if a.pa:
        c = json.load(open(a.pa, encoding='utf-8'))[a.ma]
        a.caption = c.get('caption', a.caption); a.model = c.get('model', a.model); a.lm = c.get('lm', a.lm)
    t0 = time.time()
    sys.path.insert(0, a.ace)
    s = json.load(open(a.song, encoding='utf-8'))
    cap = a.caption or s['style']
    if len(cap) >= 512: print(f'CANH BAO: caption {len(cap)} ky tu >= 512 – ACE-Step co the cat bot', flush=True)
    os.makedirs(a.ra, exist_ok=True)
    tam = os.path.join(a.ra, f'_tam_{a.ma}'); os.makedirs(tam, exist_ok=True)

    import torch
    from acestep.handler import AceStepHandler
    from acestep.llm_inference import LLMHandler
    from acestep.inference import GenerationParams, GenerationConfig, generate_music
    dev = 'cuda' if torch.cuda.is_available() else 'cpu'
    torch.set_num_threads(os.cpu_count() or 4)

    dit = AceStepHandler()
    msg, ok = dit.initialize_service(project_root=a.ace, config_path=a.model, device=dev,
                                     quantization='int8_weight_only' if dev == 'cpu' else None)
    print('DiT', a.model, ok, str(msg)[:300], flush=True)
    if not ok: sys.exit(2)
    llm = LLMHandler()
    if a.lm != 'none':
        try:
            from acestep.model_downloader import ensure_lm_model
            ensure_lm_model(model_name=a.lm, checkpoints_dir=os.path.join(a.ace, 'checkpoints'))
        except Exception as e:
            print('ensure_lm_model:', e, flush=True)
        msg, ok = llm.initialize(checkpoint_dir=os.path.join(a.ace, 'checkpoints'), lm_model_path=a.lm,
                                 backend='pt', device=dev, offload_to_cpu=False, dtype=None)
        print('LM', a.lm, ok, str(msg)[:300], flush=True)
        if not ok: sys.exit(3)
    print(f'Nap model xong sau {(time.time() - t0) / 60:.1f} phut', flush=True)

    steps = a.steps or (8 if 'turbo' in a.model else 50)
    log = {'ma': a.ma, 'model': a.model, 'lm': a.lm, 'caption': cap, 'bpm': s.get('bpm'), 'keyscale': s.get('keyscale', ''),
           'timesignature': str(s.get('timesignature', '4')), 'duration': s.get('duration'), 'steps': steps, 'ban': []}
    try:
        import subprocess
        log['acestep_commit'] = subprocess.run(['git', '-C', a.ace, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    except Exception:
        pass
    for i in range(1, a.so_ban + 1):
        da = (time.time() - t0) / 60
        if da + a.phut_moi_ban > a.ngan_sach_phut:
            print(f'Het ngan sach ({da:.0f} phut) – dung o {i - 1} ban', flush=True); break
        seed = random.randint(1, 2 ** 31 - 1)
        p = GenerationParams(task_type='text2music', caption=cap, lyrics=s['lyrics'], vocal_language=s.get('lang', 'vi'),
                             bpm=s.get('bpm'), keyscale=s.get('keyscale', ''), timesignature=str(s.get('timesignature', '4')),
                             duration=float(s.get('duration', 120)), inference_steps=steps, seed=seed,
                             thinking=a.lm != 'none', use_cot_metas=False, use_cot_caption=False, use_cot_language=False)
        c = GenerationConfig(batch_size=1, use_random_seed=False, seeds=[seed], audio_format='mp3', mp3_bitrate='192k')
        t1 = time.time()
        r = generate_music(dit, llm, p, c, save_dir=tam)
        dt = round((time.time() - t1) / 60, 1)
        ra = [x.get('path') for x in (r.audios or []) if x.get('path') and os.path.isfile(x.get('path'))]
        if not r.success or not ra:
            print(f'Ban {i} LOI sau {dt} phut: {r.error or r.status_message}', flush=True)
            log['ban'].append({'i': i, 'seed': seed, 'loi': str(r.error or r.status_message)[:300], 'phut': dt}); continue
        dst = os.path.join(a.ra, f"{s['ten']}_{a.ma}_{i}.mp3"); shutil.move(ra[0], dst)
        print(f'ra: {dst} (seed {seed}, {dt} phut)', flush=True)
        log['ban'].append({'i': i, 'file': os.path.basename(dst), 'seed': seed, 'phut': dt})
        json.dump(log, open(os.path.join(a.ra, f'tao_{a.ma}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    log['tong_phut'] = round((time.time() - t0) / 60, 1)
    json.dump(log, open(os.path.join(a.ra, f'tao_{a.ma}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    shutil.rmtree(tam, ignore_errors=True)


if __name__ == '__main__':
    main()
