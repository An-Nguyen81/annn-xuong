# Prompt nhạc – TT-20261215 (v2)
Thông số (song_vi.json): bpm 112, keyscale "D Major", timesignature 4, duration 125 s, vocal language vi, model acestep-v15-turbo.
Tạo bằng `.github/workflows/thu-giong-nhac.yml` + `_tools/acestep_local.py` (Python API ACE-Step, đủ tham số; KHÔNG qua bước lọc thẻ của tao-nhac.yml).

## Phương án giọng (phuong_an.json – caption < 512 ký tự)
- **A – bé gái** (mặc định trong song_vi.json):
  `cute little girl vocal, 6-year-old child singer, bright high-pitched childlike voice, light head voice, no vibrato, straight tone, crisp clear diction, no adult vocals, Vietnamese children's song, nursery rhyme, playful, bouncy, ukulele, xylophone, glockenspiel, hand claps, toy drums, bouncy bass, call and response, simple pentatonic melody, short catchy hook, D major, 112 bpm`
- **B – hợp xướng trẻ**:
  `children's choir, kids singing in unison, group of young children, no vibrato, straight tone, bright high voices, crisp clear diction, no adult vocals, no solo singer, Vietnamese children's song, nursery rhyme chant, playful, bouncy, ukulele, xylophone, glockenspiel, hand claps, toy drums, bouncy bass, simple pentatonic melody, short catchy hook, D major, 112 bpm`
- **C** – bản A tốt nhất + `giong_tre_v2.py --cach praat --formant 1.18`.
- **D** – caption A + LM `acestep-5Hz-lm-1.7B` (thinking: LM lên kế hoạch mã âm thanh trước DiT).
- **E** – caption A + DiT `acestep-v15-xl-turbo` (4B, int8 trên CPU – thử khả thi).

Mỗi phương án tạo nhiều bản (seed ngẫu nhiên, ghi trong audio/tao_*.json) → `_tools/do_giong.py` đo → chọn bản sai chữ (Whisper) thấp nhất của mỗi phương án.
