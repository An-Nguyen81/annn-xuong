# BÁO CÁO DEMO – TT-20261217 "Chúc Tết Ông Bà cùng Na và Ga" (17/12/2026)
**Trạng thái: DEMO chờ An nghe. Chưa có DUYET.md → chưa làm MV.**

## File gửi An
`audio/TT-20261217_VI_D_be_gai_lm.mp3` – phương án D (bé gái + LM 1.7B).
Lý do chọn: Sai chữ thấp nhất: small 53% (bằng A), medium **46%** (A: 50%). Nhược điểm: giọng vào muộn ở giây **8,2** (A vào giây 2,7). Bản thay thế: TT-20261217_VI_A_be_gai.mp3.

## Thông số đo thật
130,0 s (2:10) · BPM đo 117,5 (đặt 116) · key đặt G trưởng (chưa đo) · LUFS −14,2 · MP3 192 kbps 48 kHz stereo · F0 giọng trung vị 440 Hz (cao, giọng trẻ)

## Lời hoàn chỉnh (song_vi.json)
```
[intro]
Chúc Tết! Chúc Tết!
Xuân về rồi! A!

[chorus]
Chúc Tết! Chúc Tết!
Khoanh tay, cúi đầu
Ông bà mạnh khoẻ
Sống lâu, sống lâu!

[verse]
Na ơi, đi đâu?
Đi chúc Tết ông!
Ga ơi, đi đâu?
Đi chúc Tết bà!

[chorus]
Chúc Tết! Chúc Tết!
Khoanh tay, cúi đầu
Ông bà mạnh khoẻ
Sống lâu, sống lâu!

[verse]
Bao lì xì đỏ
Hai tay nhận nè
Cháu cảm ơn ạ
Cảm ơn ông bà!

[chorus]
Chúc Tết! Chúc Tết!
Khoanh tay, cúi đầu
Ông bà mạnh khoẻ
Sống lâu, sống lâu!

[bridge]
Tùng tùng, tùng tùng
Trống Xuân vui ghê
Một, hai, ba nào
Cùng chúc thật to!

[chorus]
Chúc Tết! Chúc Tết!
Khoanh tay, cúi đầu
Ông bà mạnh khoẻ
Sống lâu, sống lâu!

[outro]
Chúc Tết! Chúc Tết!
Năm mới vui nha!
Bye bye! Ga Nu Na!
```

## Báo cáo phát âm tiếng Việt (Whisper nghe lại giọng đã tách nhạc)
"Sai chữ" = tỷ lệ chữ máy nghe khác lời gốc (WER). Whisper nghe giọng trẻ hát kém hơn tai người, nên con số này **khắt khe hơn thực tế**, nhưng dòng nào máy nghe sai thường là dòng trẻ cũng khó nghe.
| Lời đúng | Máy nghe được | Đánh giá |
|---|---|---|
| Chúc Tết! Chúc Tết! / Xuân về rồi! A! | Chúc Tết, Chúc Tết, xuân về rồi. Ah! | ✅ rõ |
| Khoanh tay, cúi đầu | hoành tay cuối đầu / khoảng tay cuối đầu / khoảnh tay cuối đầu | ⚠️ "khoanh"→"hoành/khoảng", "cúi"→"cuối" (sai dấu) |
| Ông bà mạnh khoẻ | Ông bà mạnh khuya / mạnh huê | ❌ "khoẻ" không rõ |
| Sống lâu, sống lâu! | sống lâu, sống lâu (1 lần "sông lâu") | ✅ gần rõ |
| Na ơi, đi đâu? / Đi chúc Tết ông! | Nà ơi đi đâu chúc tết ông | ⚠️ "Na"→"Nà", mất chữ "Đi" |
| Ga ơi, đi đâu? / Đi chúc Tết bà! | ca ơi đi đâu đi chúc tết bà | ⚠️ "Ga"→"ca" |
| Bao lì xì đỏ / Hai tay nhận nè | Báo ly xì đó hay nhận nè | ❌ "Bao"→"Báo", "đỏ"→"đó", "Hai tay"→"hay" |
| Cháu cảm ơn ạ / Cảm ơn ông bà! | Châu cảm ơn à, cảm ơn ông bà | ⚠️ "Cháu"→"Châu", "ạ"→"à" |
| Chúc Tết (điệp khúc 3) | Trúc tết, trúc tết | ⚠️ |
| Tùng tùng, tùng tùng (bridge) | Tung tung tung… | ✅ |
| (phần sau) | máy chỉ lưu ~400 ký tự đầu bản nghe | chưa chấm |
Tóm tắt: hook **"Chúc Tết" và "sống lâu" nghe rõ**; lỗi chủ yếu là **sai dấu thanh** (khoẻ, đỏ, cúi, cháu) và nuốt chữ "Hai tay".

## Công cụ & nguồn
- Nhạc + giọng: **ACE-Step 1.5** (giấy phép MIT – dùng thương mại được), model `acestep-v15-turbo` (8 bước) + LM `acestep-5Hz-lm-1.7B`, chạy CPU trên GitHub Actions (workflow `thu-giong-nhac.yml`, run 49981445852). Không dùng Suno/Udio hay dịch vụ trả phí. Chi phí: 0 đ.
- Tạo 3 bản (seed ngẫu nhiên) mỗi phương án → đo bằng `_tools/do_giong.py` (demucs tách giọng, faster-whisper small + medium chấm lời, librosa đo BPM/F0, pyloudnorm đo LUFS) → máy chọn bản sai chữ thấp nhất. Seed bản chọn: **1384452390 (bản số 3)**.
- Prompt phong cách (style): xem song_vi.json / prompt-nhac.md – không nêu tên nghệ sĩ, kênh hay bài hát nào.

## Bản quyền & quyền thương mại
- Lời: ANNN viết mới 17/12/2026 (xem QUYEN.md). Câu chúc/tượng thanh là cách nói thông dụng, không thuộc tác giả nào. Đã đối chiếu tránh các bài Tết có tác giả (Ngày Tết quê em, Sắp đến Tết rồi, Múa lân…).
- Giai điệu + phối + giọng: do ACE-Step 1.5 tạo mới. Giấy phép MIT của ACE-Step cho phép dùng thương mại; đầu ra không thuộc bên thứ ba. Không clone giọng ca sĩ/trẻ em thật.
- Rủi ro còn lại: nhạc AI có thể vô tình giống giai điệu có sẵn → khi đăng: để RIÊNG TƯ 24h chờ kiểm Content ID, khai "nội dung tổng hợp/AI", Made for Kids = CÓ.
- Không phải tư vấn pháp lý.
