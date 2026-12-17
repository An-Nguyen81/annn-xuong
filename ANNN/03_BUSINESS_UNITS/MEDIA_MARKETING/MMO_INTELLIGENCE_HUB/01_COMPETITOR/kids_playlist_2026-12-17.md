# KIDS MUSIC COMPETITOR REPORT – Playlist An gửi (17/12/2026)
Nguồn: mix YouTube `RD1ifVQ7CWCEs` (mở từ "Chú Voi To Rất Cừ", kênh Nhạc Thiếu Nhi). Mix là "radio" – mỗi lần mở ra danh sách khác → gộp 3 lần lấy (yt-dlp) được **64 video, 30+ kênh**. Số liệu: YouTube Data API (videos.list, channels.list) lúc 05:04 UTC 17/12/2026 – file `data/kids_mix_1ifVQ7CWCEs.json`. Phân tích hình/nhạc/thumbnail: Gemini xem 90 giây đầu + thumbnail của 12 video – `data/xem_kids.json` (máy mô tả, có thể sai chi tiết; BPM do Gemini ước KHÔNG dùng làm số liệu).
KHÔNG có: CTR, retention của đối thủ (không truy cập được, không giả định). Không tải được audio để đo BPM thật (YouTube chặn máy Actions).

## 1. Phát hiện chính (có số)
1. **Bài đơn 1:30–4:00 có TÌNH HUỐNG thắng áp đảo liên khúc dài.** 34 video đăng 2026 có ≥10 tr view: trung vị **168 giây** (85–814 s). Ngược lại 6 liên khúc remix 30 phút đăng 2026 của kênh "Nhạc Thiếu Nhi" (3,38 tr sub) chỉ 0,18–1,1 tr view = **0,1–0,3 lần** view trung bình/video của chính kênh đó.
2. **Kênh nhỏ/mới vẫn nổ trong 2026**: Bang Bang Monkey Song (0,30 tr sub) có 4 video 27–269 tr view trong 1–3 tháng; Lily and Bunny (0,05 tr sub) 188,8 tr; Little Wiggles (~0,02 tr) 62,3 tr; Zelli & Zuno (~0,01 tr) 34,5 tr; Vo Ve TV (VN, ~0,02 tr) 27,7 tr trong 2 tháng. → Sub thấp không cản; **thuật toán đẩy video, không đẩy kênh**.
3. **"Funny situation song" là định dạng nóng nhất**: Kids Funny Songs (8,19 tr sub) có 9 video trong mix, mỗi video 35–280 tr view trong 1–4 tháng, dài 85–161 s, tiêu đề = 1 tình huống đời thường của bé (bình sữa, bị kẹt, kẹo cao su, muỗi đốt, nói dối).
4. **Bài Tết có nhu cầu thật**: "Bé Chúc Tết Mọi Người" (BHMEDIA) đăng 09/01/2026 → 62,9 tr view (27 lần TB kênh). → TET_2027.md.
5. **Kỹ năng an toàn/sinh hoạt** tiếp tục thắng ở VN: "Alo! Biệt Đội Cứu Hộ 113–114–115 | Bé Học Cách Gọi Trợ Giúp" (Vo Ve TV) 27,7 tr; "Bé Tập Đánh Răng | Vịt Con Đánh Răng" (Than Kids Music, kênh rất nhỏ) 19,3 tr.
6. **Nhân vật xuất hiện ở giây 0–1** ở 11/12 video Gemini xem; nhịp cảnh **~2,5–3,5 giây** (khớp CONG_THUC_V2).
7. **Giai điệu công cộng + tình huống mới**: Bang Bang Monkey dùng giai điệu dân ca công cộng ("Wheels on the Bus", "Shoo Fly") đặt lời/tình huống mới → 198–269 tr. Với Ga Nu Na = đồng dao Việt (Nu na nu nống, Chi chi chành chành…) + tình huống Na–Ga mới – đúng hướng TT-20261215.
8. Toàn bộ 64 video đều **Made for Kids = true**; tương tác rất thấp (like/view trung vị 0,04%) → không dùng like/comment làm thước đo cho kênh thiếu nhi; đo bằng view/ngày và % xem.

## 2. 20 video tham chiếu (12 đăng 2026 tăng nhanh nhất + 8 video tiếng Việt lớn nhất)
| # | Video | Kênh (sub) | Đăng | Dài | View | View/ngày | ×TB kênh |
|---|---|---|---|---|---|---|---|
| 1 | [The Shapes Song / Which Wheel Will Roll? / Bang Bang Monkey #learnshapes](https://youtu.be/ciPk1z0DGNs) | Bang Bang Monkey Song (0.30 tr) | 2026-11-03 | 1:56 | 198.3 tr | 4,507k | 5.2 |
| 2 | [Beauty Salon at Home / Funny Hairstyles, Makeup and Daddy Becomes a Princess / K](https://youtu.be/luiIkCtQIVY) | Kids Funny Songs (8.19 tr) | 2026-12-02 | 2:09 | 60.2 tr | 4,012k | 5.7 |
| 3 | [Shoo Fly, Don’t Bother Me! / Spot the Mosquito / Bang Bang Monkey #LookAndListen](https://youtu.be/A-NyypqyU60) | Bang Bang Monkey Song (0.30 tr) | 2026-09-28 | 2:26 | 269.1 tr | 3,364k | 7.0 |
| 4 | [Who's in the Egg? / Surprise Eggs Song with Baby Animals / Kids Funny Songs](https://youtu.be/IVLuBGIL1N4) | Kids Funny Songs (8.19 tr) | 2026-11-11 | 2:41 | 112.6 tr | 3,129k | 10.7 |
| 5 | [Hot or Cold? / Discover Opposites / Bang Bang Monkey #firstwords](https://youtu.be/AIOXj4fCdxw) | Bang Bang Monkey Song (0.30 tr) | 2026-11-18 | 2:18 | 70.9 tr | 2,446k | 1.8 |
| 6 | [Funny Bottle Milk Song 🍼 / Kids Funny Songs](https://youtu.be/dO7W9_PQLMc) | Kids Funny Songs (8.19 tr) | 2026-08-09 | 1:51 | 279.9 tr | 2,153k | 26.6 |
| 7 | [Baby's First Words! 👶 Diaper Change Song / Mama & Dada / Kids Funny Songs](https://youtu.be/jatFokXolD4) | Kids Funny Songs (8.19 tr) | 2026-10-08 | 1:28 | 150.1 tr | 2,144k | 14.2 |
| 8 | [Johny Johny Yes Papa (Sharing is Caring) + Wheels On The Bus - Kids Songs LooLoo](https://youtu.be/sQCJYpMFTJI) | LooLoo Kids - Nursery  (62.90 tr) | 2026-11-05 | 5:37 | 86.1 tr | 2,051k | 1.9 |
| 9 | [I Want It! / Bananas, Apples & Strawberries Counting Song / Kids Funny Songs](https://youtu.be/S0BEfGAknkE) | Kids Funny Songs (8.19 tr) | 2026-11-30 | 1:25 | 34.8 tr | 2,044k | 3.3 |
| 10 | [Bubble Gum Song 🫧 / Kids Funny Songs](https://youtu.be/qjjxIBBe_ec) | Kids Funny Songs (8.19 tr) | 2026-10-23 | 1:39 | 106.7 tr | 1,939k | 10.1 |
| 11 | [E-I-E-I-O أغنية الجزر في المزرعة / أناشيد أطفال / Momoral - Nursery Rhymes](https://youtu.be/KyjJrZIb9Fg) | MoMoral - Nursery Rhym (0.38 tr) | 2026-09-06 | 3:38 | 195.4 tr | 1,915k | 4.1 |
| 12 | [محل مومو للآيس كريم الصحي / أناشيد أطفال / Momoral - Nursery Rhymes](https://youtu.be/KnSuib8W8-I) | MoMoral - Nursery Rhym (0.38 tr) | 2026-09-09 | 3:27 | 181.1 tr | 1,829k | 3.8 |
| 13 | [Bé tập nói tiếng anh qua con vật, Hình ảnh và tiếng kêu con vật cho bé, nhạc thi](https://youtu.be/d0Zd5ij-NGU) | VnKids - Nursery Rhyme (6.72 tr) | 2018-02-17 | 7:06 | 436.6 tr | 135k | 24.5 |
| 14 | [Hai Bàn Tay Của Em - Nhạc Thiếu Nhi 3D Cho Bé Yêu - Heo Con TV](https://youtu.be/dX9FeimCeWk) | Heo Con (7.10 tr) | 2018-08-20 | 2:18 | 402.6 tr | 132k | 4.9 |
| 15 | [Quả Gì - Cái Bống Bang - Nhạc Thiếu Nhi Vui Nhộn Hay Nhất Cho Bé](https://youtu.be/tp8j52RJfxU) | BoMi Kittens (0.20 tr) | 2021-02-17 | 5:17 | 210.7 tr | 99k | 50.5 |
| 16 | [Bài Hát Về Con Khỉ, Con Bò, Con Lợn, Con Ếch, Con Cá Sấu / Phim Hoạt Hình Cùng K](https://youtu.be/B-hfrF2zabE) | Bon Bon Music (1.58 tr) | 2023-07-12 | 9:23 | 140.7 tr | 112k | 66.4 |
| 17 | [Bài Hát Thiếu Nhi: Phương Tiện Giao Thông Remix, Sôi Động / Phim Hoạt Hình Vui N](https://youtu.be/eoI18s6fl1c) | Nhạc Thiếu Nhi (3.38 tr) | 2023-08-11 | 5:33 | 123.4 tr | 101k | 36.9 |
| 18 | [Con Hà Mã Nhạc Thiếu Nhi 💙 Một Con Vịt - Bé Đi Chơi Công Viên 🎶 Nhạc Thiếu Nhi C](https://youtu.be/KyPq3i2wK68) | Kênh Bé Yêu (0.27 tr) | 2021-07-11 | 10:16 | 115.4 tr | 58k | 39.1 |
| 19 | [Cá mập , Cá sấu, Cá heo, Hà mã -  Nhạc Thiếu Nhi Remix - Phim Hoạt Hình Cho Bé H](https://youtu.be/PAJjLSOfkEo) | Cartoon - Nhạc Thiếu N (0.70 tr) | 2023-10-13 | 10:46 | 97.4 tr | 84k | 20.3 |
| 20 | [Bài Hát Có Con Chim Vành Khuyên, Con Gà Remix / Phim Hoạt Hình Về Con Gà, Con Ch](https://youtu.be/6Nit9-6vfz0) | Bon Bon Music (1.58 tr) | 2023-08-01 | 6:21 | 90.5 tr | 73k | 42.7 |
(×TB kênh = view video ÷ view trung bình/video của kênh – đo video "vượt trội" so với chính kênh)

## 3. 10 công thức tiêu đề
| # | Công thức | Ví dụ thật | Áp cho Ga Nu Na |
|---|---|---|---|
| 1 | `<Tình huống của bé>! <emoji> \| <Tên series>` | "Funny Bottle Milk Song 🍼 \| Kids Funny Songs" | "Na Không Chịu Đánh Răng! 🪥 \| Ga Nu Na" |
| 2 | `<Tên bài> \| <Câu hỏi tương tác> \| <Kênh> #hashtag` | "The Shapes Song \| Which Wheel Will Roll?" | "Màu Gì Đây? \| Quả Nào Màu Đỏ? \| Ga Nu Na" |
| 3 | `<Lời gọi> + <con số/từ khoá học>` | "Alo! Biệt Đội Cứu Hộ 113 – 114 – 115" | "Alo Anh Ga! Đếm 1 2 3 4 5" |
| 4 | `<Tên bài> \| Bé học <kỹ năng> \| Nhạc Thiếu Nhi` | "… \| Bé Học Cách Gọi Trợ Giúp \| Nhạc Thiếu Nhi" | "Rửa Tay Cùng Na \| Bé Học Rửa Tay \| Nhạc Thiếu Nhi" |
| 5 | `<Nhân vật> + <hành động> + <đồ vật>` | "Bé Tập Đánh Răng \| Vịt Con Đánh Răng" | "Ga Gõ Trống, Na Múa Lân" |
| 6 | `<Bài cũ> (<phiên bản/tình huống mới>)` | "Johny Johny Yes Papa (Sharing is Caring)" | "Nu Na Nu Nống (Na Giấu Chân)" |
| 7 | `<Lễ hội> + <hành động bé>` | "Bé Chúc Tết Mọi Người" | "Chúc Tết Ông Bà 🧧" |
| 8 | `<Vấn đề bất ngờ>! 😱 \| <bối cảnh>` | "School Bus Lost a Wheel! 😱🚌" | "Diều Của Anh Ga Bay Mất! 😱" |
| 9 | `<Câu hỏi đối lập>?` | "Hot or Cold? \| Discover Opposites" | "To Hay Nhỏ? \| Na và Ga" |
| 10 | Tổng hợp: `<Chủ đề> + Nhiều Bài Hát Thiếu Nhi \| <Kênh>` | "Bánh Xe Hình Khối & Nhiều Bài Hát Thiếu Nhi Vui Nhộn" | Khi có ≥ 5 bài |
Không dùng: tiêu đề nhồi từ khoá dài ("Liên Khúc Ca Nhạc Thiếu Nhi Remix Vui Nhộn - …") – các video kiểu này của 2026 đang có view thấp nhất trong mix.

## 4. 10 công thức thumbnail (từ mô tả Gemini 12 thumbnail + quan sát tiêu đề)
1. 1–2 nhân vật cận, **cảm xúc cực đại** (khóc, giật mình, cười to) chiếm ≥ 50% khung.
2. **1 đồ vật chính to** gắn với tình huống (bình sữa, quả trứng, đầu lân, bao lì xì).
3. Kênh EN lớn **không dùng chữ** (Kids Funny Songs, Bang Bang Monkey: chỉ logo nhỏ); kênh VN dùng 3–5 chữ to viền đậm → Ga Nu Na: ≤ 3 chữ to.
4. Đối lập trái/phải + "VS" (Hot or Cold: canh nóng vs kem lạnh).
5. Nền 1 màu/gradient sáng (hồng tím, xanh trời) để nhân vật nổi trên màn hình nhỏ.
6. Ánh sáng ấm, chất liệu 3D mềm kiểu phim chiếu rạp.
7. Khoảnh khắc "ngay trước hậu quả" (trứng đang nứt, bé sắp khóc) → tò mò.
8. Logo cùng vị trí mọi video (góc trên trái).
9. Màu lễ hội rõ (đỏ–vàng Tết, cam Halloween).
10. Ảnh là khung CÓ THẬT trong video (không câu view sai sự thật – luật kiếm tiền).

## 5. 10 kiểu hook (0–10 giây)
1. Cảm xúc cực đại ngay giây 0 (bé khóc to – Bottle Milk).
2. Vấn đề xuất hiện ở giây 3–10 (muỗi đốt tay, xe mất bánh).
3. Đếm/hô "1, 2, 3" + chỉ vào đồ vật (Who's in the Egg).
4. Câu hỏi đoán (Which wheel will roll? Hot or cold?).
5. Nhân vật nhô ra/xuất hiện bất ngờ (chuột nhô khỏi hang – Bé Chúc Tết).
6. Nghi thức mở series cố định 2–3 s (Bang Bang Monkey bay trên quả chuối) – chỉ khi đã có khán giả quen.
7. Tiếng động đặc trưng (gõ cửa "knock knock", chuông điện thoại).
8. Bé được giao nhiệm vụ ("ở nhà một mình").
9. Màu/khung lễ hội ngay khung đầu.
10. Hook lời là câu hát đầu tiên (Nu na nu nống!, Chúc Tết!).
Tránh: logo/intro kênh dài (Vo Ve TV mở bằng logo 5 s – nhân vật xuất hiện giây 5).

## 6. 10 cấu trúc âm nhạc
1. Kể chuyện tình huống: verse (vấn đề) → điệp khúc (giải pháp) ×3 → kết vui.
2. Hỏi–đáp (Hot or cold? / I love hot…).
3. Giai điệu công cộng + lời/tình huống mới (Wheels on the Bus → hình khối).
4. Tích luỹ (thêm 1 con vật/đồ vật mỗi khổ – Old MacDonald, Who's in the Egg).
5. Đếm lên/đếm xuống (Ten Little Fruits).
6. Bài nhảy: mỗi khổ 1 động tác (Dudi Dudi Dam Dam Dance) → TT-20261217-2.
7. Gọi tên – trả lời (Alo! 113…).
8. Đối lập (to/nhỏ, nóng/lạnh).
9. Ru/ngủ (Bé Yêu Ngủ Thôi Nào) – nhịp chậm, cho playlist buổi tối.
10. Lễ hội: điệp khúc hô chúc + nhạc cụ đặc trưng (chuông, sáo) → TT-20261217.
Chung: điệp khúc lặp 2–4 lần (Gemini đếm), bài 1:30–2:40.

## 7. 5 mô hình nội dung tiềm năng cho Ga Nu Na
1. **"Na quậy – Ga gỡ" situation songs** (giống động cơ Kids Funny Songs nhưng nhân vật/bối cảnh Việt): 1 tình huống sinh hoạt / bài, 1:30–2:30.
2. **Đồng dao + tình huống mới** (giai điệu/lời công cộng, phối mới, Na–Ga diễn).
3. **Kỹ năng an toàn & sinh hoạt** (gọi 113–114–115 đã có người làm → chọn chủ đề chưa ai làm: qua đường, nắm tay mẹ ở chợ, không chạm ổ điện).
4. **Lễ hội theo lịch** (Tết 06/02, Trung thu, Noel) – đăng ≥ 4 tuần trước.
5. **Bài nhảy/vận động** + Shorts "thử thách làm theo".

## 8. Học – cải tiến – không được chép
- **Học:** nhân vật ở giây 0–1; tình huống đời thường; 1:30–2:40; điệp khúc lặp; tiêu đề = tình huống/câu hỏi; thumbnail cảm xúc + đồ vật; đăng bài lễ trước 4 tuần.
- **Cải tiến:** bản sắc Việt (làng ven biển, đồ vật Việt, đồng dao) – kênh dịch toàn cầu yếu ở VN (kids_music.md nguyên lý 8); phát âm tiếng Việt rõ (điểm yếu hiện tại của giọng AI: sai chữ 57–75%); nhân vật nhất quán hơn các kênh AI hàng loạt.
- **Không chép:** nhân vật (khỉ + quả chuối bay của Bang Bang Monkey, bé tóc đỏ/tóc tím Kids Funny Songs, mèo–chuột BHMEDIA), intro, tên series, lời/giai điệu có tác giả ("Cả nhà thương nhau", "Năm mới đến rồi"…), thumbnail.
