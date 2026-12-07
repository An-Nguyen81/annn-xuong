# LÀM PHIM HOẠT HÌNH "XÓM CẢNH GIÁC – TẬP 1" BẰNG CLAUDE CODE + LEMO-OPUSCAR

## Bro làm 3 bước

1. Mở **PowerShell**, chạy:
```powershell
cd "D:\AI - Agent\n8n-Monica-Roadmap\ANNN\03_BUSINESS_UNITS\MEDIA_MARKETING\KENH_PHIM_NGAN\PRODUCTION"
claude
```
2. Trong Claude Code gõ:
```
/effort high
```
3. Dán nguyên prompt dưới đây rồi Enter. Claude Code tự hỏi vài câu đầu (chọn **có storyboard trước**), rồi tự dựng phim trong khoảng 30–60 phút.

---

## PROMPT (dán nguyên khối)

```
Dùng skill lemo-opuscar làm một phim hoạt hình, phong cách Sci-Fi Sitcom Toon (scifi-toon), dài khoảng 6 phút, khung 1920x1080, toàn bộ lời thoại và chữ trên hình bằng TIẾNG VIỆT.

Nội dung: đọc kỹ 2 file sau và làm đúng theo đó:
- ..\SCRIPTS\BAT_COC_TRE_EM\SERIES_BIBLE.md  (nhân vật, luật nội dung, cấu trúc tập)
- ..\SCRIPTS\BAT_COC_TRE_EM\TAP_01_CHU_LA_BAN_CUA_ME.md  (kịch bản tập 1, 9 cảnh, lời thoại)
Lời thoại đã tách sẵn ở XCG-T01\lines.json (40 câu, có mã nhân vật).

Yêu cầu bắt buộc:
- Đây là HOẠT HÌNH CHUYỂN ĐỘNG THẬT: nhân vật nhép miệng theo lời, chớp mắt, đi lại, rượt đuổi, trượt vỏ chuối, chó Lu ngoạm ống quần, Bà 4 cầm chổi chặn đường. KHÔNG làm ảnh tĩnh có giọng đọc.
- Nhân vật nhất quán xuyên suốt: Bé Nu (7 tuổi, tóc 2 bím, áo trắng váy xanh, cặp hồng), Mẹ, Ba, Hai Mập (mập, áo bông hoa cam, kính đen, nón đỏ), Ba Gầy (gầy, tai to, áo xanh lá, kính đen), Bà 4 (nón lá, áo bà ba tím, xe nước mía), Cô Lan (áo dài), chú bảo vệ, Quân Triều Đình (công an, quân phục xanh), chó Lu. Bối cảnh Sài Gòn: hẻm, cổng trường tiểu học, ngã tư.
- Giọng: dùng edge-tts tiếng Việt (giống đường tts_zh.py nhưng đổi voice): nữ vi-VN-HoaiMyNeural, nam vi-VN-NamMinhNeural; chỉnh rate/pitch để mỗi nhân vật khác nhau (Nu cao +45Hz, Bà 4 trầm -30Hz, Hai Mập trầm -25Hz chậm, Ba Gầy cao +30Hz nhanh). Kiểm tra lời bằng faster-whisper tiếng Việt.
- Nhạc gốc vui kiểu sitcom, đổi sang nhạc hề khi bọn gian bị lộ; hiệu ứng: chó sủa, trượt ngã, còi.
- Phụ đề tiếng Việt gắn cứng, tên nhân vật có màu.
- Mở đầu có thẻ "XÓM CẢNH GIÁC – Tập 1: Chú là bạn của mẹ" và dòng "Phim hoạt hình mô phỏng nhằm mục đích cảnh báo". Kết có 3 điều cần nhớ, Ba mẹ nên dạy con, số 113 và 111.
- Tuân thủ luật nội dung trong SERIES_BIBLE (không bạo lực, không cảnh trẻ bị hại, người dân giữ chứ không đánh).
- Xuất file cuối vào XCG-T01\XOM_CANH_GIAC_T01_HOATHINH.mp4 và cắt thêm trailer dọc 60 giây XCG-T01\TRAILER_DOC_60S.mp4.
```

---

## Ghi chú
- Plugin `lemo-opuscar@lemolab` đã cài và vừa cập nhật lên bản mới nhất (2026-12-03). Nếu Claude Code đang mở thì tắt đi mở lại để nhận bản mới.
- Máy đủ điều kiện: Node 24, ffmpeg 9, Python 3.13. Lần đầu chạy, plugin tự tải thư viện về `~/lemo-opuscar` và cài gói giọng nói/nhạc.
- Phong cách khác nên thử cho kênh: `midcentury-toon` (hoạt hình phẳng thập niên 50), `rubber-hose` (hoạt hình hài rượt đuổi thập niên 30), `crayon-book` (sáp màu thiếu nhi, hợp kênh nhạc thiếu nhi), `paper-popup`.
- Phim tốn nhiều lượt dùng Claude (khoảng 30–60 phút làm việc liên tục). Gói Pro có thể chạm giới hạn giữa chừng; khi đó gõ "làm tiếp" sau khi hạn mức hồi.
