# BÁO CÁO DEMO – TT-20261217-2 "Múa Lân Tùng Tùng Cheng cùng Na và Ga" (17/12/2026)
**Trạng thái: DEMO chờ An nghe. Chưa có DUYET.md → chưa làm MV.**

## File gửi An
`audio/TT-20261217-2_VI_A_be_gai.mp3` – phương án A (bé gái, không LM).
Lý do chọn: Sai chữ thấp nhất: small **71%**, medium 77% (D: 99%/98% – gần như không nghe ra lời). Giọng vào giây 0,6.

## Thông số đo thật
125,0 s (2:05) · BPM đo 123,0 (đặt 124) · key đặt A trưởng (chưa đo) · LUFS −15,9 · MP3 192 kbps 48 kHz stereo · F0 trung vị 333 Hz

## Lời hoàn chỉnh (song_vi.json)
```
[intro]
Tùng tùng cheng!
Tùng tùng cheng!
Lân ra rồi!

[chorus]
Tùng tùng cheng, tùng tùng cheng
Lân con nhảy múa
Tùng tùng cheng, tùng tùng cheng
Bé múa cùng lân!

[verse]
Lân lắc cái đầu
Lắc lắc, lắc lắc
Bé lắc cái đầu
Lắc lắc, lắc lắc!

[chorus]
Tùng tùng cheng, tùng tùng cheng
Lân con nhảy múa
Tùng tùng cheng, tùng tùng cheng
Bé múa cùng lân!

[verse]
Lân nháy con mắt
Nháy nháy, nháy nháy
Lân vẫy cái đuôi
Vẫy vẫy, vẫy vẫy!

[chorus]
Tùng tùng cheng, tùng tùng cheng
Lân con nhảy múa
Tùng tùng cheng, tùng tùng cheng
Bé múa cùng lân!

[bridge]
Lân ngồi xuống thấp
Thấp, thấp, thấp
Rồi nhảy lên cao!
Cao! Cao! Cao!

[chorus]
Tùng tùng cheng, tùng tùng cheng
Lân con nhảy múa
Tùng tùng cheng, tùng tùng cheng
Bé múa cùng lân!

[outro]
Tùng tùng cheng!
Chúc mừng năm mới!
Bye bye! Ga Nu Na!
```

## Báo cáo phát âm tiếng Việt (Whisper nghe lại giọng đã tách nhạc)
"Sai chữ" = tỷ lệ chữ máy nghe khác lời gốc (WER). Whisper nghe giọng trẻ hát kém hơn tai người, nên con số này **khắt khe hơn thực tế**, nhưng dòng nào máy nghe sai thường là dòng trẻ cũng khó nghe.
| Lời đúng | Máy nghe được | Đánh giá |
|---|---|---|
| Tùng tùng cheng! | Tùng tung trinh / tung tung chén / tung chanh | ❌ "cheng" không rõ |
| Lân ra rồi! | Lanh ra rồi | ⚠️ |
| Lân con nhảy múa | tung con nhảy mua / lẫn con ngày mua | ❌ "Lân"→"tung/lẫn", "múa"→"mua" |
| Bé múa cùng lân! | bé mua cùng lần / bế mua cùng lần | ⚠️ sai dấu "múa", "lân" |
| Lân lắc cái đầu / Lắc lắc, lắc lắc | Lần lắc cái đầu, lắc lắc lắc lắc | ✅ gần rõ |
| Bé lắc cái đầu | Bề lắc cái đầu | ⚠️ |
| Lân nháy con mắt / Nháy nháy | Lần ngày con mắt nháy ngay ngay | ❌ |
| Lân vẫy cái đuôi | rắn phởi cái đuôi | ❌ |
| (phần sau) | máy chỉ lưu ~400 ký tự đầu | chưa chấm |
Tóm tắt: **lời KHÔNG đủ rõ** – hook "Tùng tùng cheng" bị nghe thành "trinh/chén/chanh", chữ "lân" và "múa" sai dấu. Chỉ khổ "lắc cái đầu" nghe được.

## Công cụ & nguồn
- Nhạc + giọng: **ACE-Step 1.5** (giấy phép MIT – dùng thương mại được), model `acestep-v15-turbo` (8 bước), chạy CPU trên GitHub Actions (workflow `thu-giong-nhac.yml`, run 49985995816). Không dùng Suno/Udio hay dịch vụ trả phí. Chi phí: 0 đ.
- Tạo 3 bản (seed ngẫu nhiên) mỗi phương án → đo bằng `_tools/do_giong.py` (demucs tách giọng, faster-whisper small + medium chấm lời, librosa đo BPM/F0, pyloudnorm đo LUFS) → máy chọn bản sai chữ thấp nhất. Seed bản chọn: **978695455 (bản số 3)**.
- Prompt phong cách (style): xem song_vi.json / prompt-nhac.md – không nêu tên nghệ sĩ, kênh hay bài hát nào.

## Bản quyền & quyền thương mại
- Lời: ANNN viết mới 17/12/2026 (xem QUYEN.md). Câu chúc/tượng thanh là cách nói thông dụng, không thuộc tác giả nào. Đã đối chiếu tránh các bài Tết có tác giả (Ngày Tết quê em, Sắp đến Tết rồi, Múa lân…).
- Giai điệu + phối + giọng: do ACE-Step 1.5 tạo mới. Giấy phép MIT của ACE-Step cho phép dùng thương mại; đầu ra không thuộc bên thứ ba. Không clone giọng ca sĩ/trẻ em thật.
- Rủi ro còn lại: nhạc AI có thể vô tình giống giai điệu có sẵn → khi đăng: để RIÊNG TƯ 24h chờ kiểm Content ID, khai "nội dung tổng hợp/AI", Made for Kids = CÓ.
- Không phải tư vấn pháp lý.
