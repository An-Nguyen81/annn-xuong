# TT-20261215 – Nu Na Nu Nong v2 / Nu Na Nu Nống cùng Na và Ga (v2)
Khuôn: Đồng dao dân gian, giai điệu + phối mới – bản viết lại theo MO_XE_PAPAKIDS_NHOMNHOM_AI_2026-12.md mục F (An chê v1 TT-20261214: giai điệu chưa cuốn, giọng như người lớn)
Danh sách: #1
Viết bởi Claude (Bộ phận Sản xuất Nhạc + Voice R&D), 14/12/2026. Đây là bản DEMO để so sánh giọng – chưa duyệt, không đăng.

Key D trưởng (điệp khúc cuối nâng ½ cung lên E♭ – ghi trong prompt, ACE-Step không bảo đảm) · 112 BPM · 4/4 nảy · ~2:05 (duration 125 s) · Hợp âm I–IV–V–I
Giọng: Na hát chính (bé gái 5–6 tuổi, giọng đầu nhẹ, không vibrato); Ga hô/đếm; nhóm trẻ hô điệp khúc. Quãng D4–B4, nốt nhấn F#4–A4.

## Khác v1 (TT-20261214)
| | v1 | v2 |
|---|---|---|
| BPM / key | 100 / C trưởng | 112 / D trưởng (mục B) |
| Hook | sau intro + verse 1 (~0:20) | câu đầu tiên "Nu na nu nống!" ở intro, điệp khúc vào ngay |
| Điệp khúc | 4 dòng | 8 dòng × 4 tiếng, lặp y hệt 4 lần |
| Prompt giọng | "bright cheerful child vocal" (bị tao-nhac lọc bớt) | thẻ giọng trẻ đặt ĐẦU chuỗi, "no vibrato, straight tone, no adult vocals"; thử 5 phương án (xem audio/SO_SANH.md) |
| Tham số ACE-Step | chỉ BPM | BPM + keyscale "D Major" + nhịp 4 + ngôn ngữ vi + seed (acestep_local.py) |

## Vai trong lời (không ghi vào song_vi.json để model không hát chữ "Ga", "kids")
- Intro: nhóm trẻ hô "Nu na nu nống!"; Ga: "Sẵn sàng chưa?" – nhóm trẻ: "Rồi!"
- Verse 1: Na hỏi "Anh Ga ơi, chân đâu?" / Ga đáp "Đây nè! Một, hai!" / Na "Chân Na đâu nè?" / Ga "Ba, bốn! Đủ rồi!"
- Verse 2: Na hát, hiệu ứng ếch "ộp ộp", gà "ò ó o" đúng phách
- Bridge: thì thầm "Rụt chân, rụt chân / Chân ai còn đây?" – Ga: "Nào, lần nữa nào!" (1 ô break, nâng tông)
- Outro: nhóm trẻ "Tay xoè chân rụt!" ×2 – Na: "Bye bye! Ga Nu Na!"

## Khớp thanh điệu (giai điệu gợi ý mục F, D trưởng)
| Lời | Thanh | Nốt |
|---|---|---|
| Nu na nu NỐNG | ngang-ngang-ngang-sắc | A A A **B** |
| Cái cống nằm TRONG | sắc-sắc-huyền-ngang | B B F# **A** |
| Cái ong nằm NGOÀI | sắc-ngang-huyền-huyền | B A F# **F#** |
| Củ khoai chấm MẬT | hỏi-ngang-sắc-nặng | E A B **E** (ngắn) |
| Na với anh GA | ngang-sắc-ngang-ngang | A B A **A** |
| Duỗi chân ra NÀO | ngã-ngang-ngang-huyền | E A A **F#** |
| Tay xoè chân RỤT | ngang-huyền-ngang-nặng | A F# A **D** (ngắn, về chủ âm) |
Ngoại lệ có chủ đích: "mật", "rụt" (đồng dao gốc) và "ộp ộp" (tiếng ếch) mang thanh nặng – hát ngắn, không ngân.

## Động tác (trẻ làm theo)
- Điệp khúc: ngồi duỗi chân; "nu na nu nống" chỉ lần lượt từng bàn chân; "cái ong" ngón tay bay vo ve; "tay xoè chân rụt" xoè 2 tay, co chân.
- Verse 1: đếm 1–2–3–4 bằng ngón tay. Verse 2: ngồi xổm bật nhảy (cóc), vỗ cánh (gà). Bridge: rụt chân, nhìn camera chờ 1 phách. Outro: vẫy tay.

## Câu chuyện
Trưa nắng, Na và Ga ngồi trên chiếu cói giữa sân chơi nu na; cóc nhảy ra, gà ú ụ; chơi lần nữa thật nhanh; cuối bài vẫy tay chào.
Bài học: trò chơi dân gian, đếm 1–4, chờ lượt.
