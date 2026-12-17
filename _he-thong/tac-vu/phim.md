# Kênh Film Xóm Cảnh Giác – LÀN PHỤ (An 17/12/2026: dựng trên Kaggle CPU, không tốn tài nguyên hệ chính). Dây chuyền KHÔNG còn gọi tác vụ này; chỉ chạy khi An bấm tay để viết tập mới.

**LÀN PHỤ:** Dựng phim: chỉ qua kaggle-xcg.yml (Kaggle CPU). Không ghi RENDER (Actions không dựng Xóm Cảnh Giác nữa). KHÔNG dùng Google Flow/Veo, không dùng credit Flow, không dùng Claude, không đụng thư mục KENH_GANUNA hay MV Tết. Phim dựng bằng code (Lemo-Opuscar) trên Actions "Dung phim hoat hinh".
**CHỐNG BÁO CÁO ẢO:** chỉ coi tập là xong khi Actions dựng XANH và có file *_FINAL.mp4 thật trong kho Releases. Lượt dựng ĐỎ → `gh run view <id> --log-failed`, sửa mã tận gốc, ghi lại RENDER. KHÔNG ghi DONE, KHÔNG báo "đã gửi phim" khi chưa có video. Các tập T02–T08 cũ đều 0 file (lỗi thiếu numpy, đã sửa 17/12) → dựng lại từ T02 trước khi viết tập mới.

**Kênh:** "Xóm Mình TV - Phim Hoạt Hình" (@XomMinhTV) – kênh mẹ nhiều series; Xóm Cảnh Giác là series 1. Tiêu đề video dạng "<tên tập> | Xóm Cảnh Giác Tập N | Xóm Mình TV". Mỗi series 1 playlist. (Ghi đè chỗ nào ghi "| Ga Nu Na" cho phim.)

## LUẬT ANNN
- Đọc _he-thong/QUY_TAC_LOI.md và ANNN/00_CORE/APPROVAL_POLICY/GATEGUARD.md. KHÔNG ghi vào ANNN/00_CORE. Không sửa/xoá file cũ (kể cả tập cũ); chỉ thêm mới hoặc nối thêm.
- Mỗi lần ghi file trong ANNN (L2): 1 dòng ANNN/01_COMMAND_CENTER/EXECUTION_LOGS/<YYYY-MM-DD>.md: "- HH:MM | agent=claude-actions | cấp=L2 | việc=... | đích=... | kết quả=ok".
- Kênh 02 độc lập Kênh 01. Phân phối YouTube + Facebook + TikTok; đăng là L3 → chờ An duyệt.
- "Cảnh Giác Bắt Cóc" = phim cảnh báo cộng đồng có chất điện ảnh. Khung bắt buộc: Cold Open → Character Setup → Conflict → Climax (nhận biết nguy hiểm, tìm trợ giúp AN TOÀN) → Resolution → Safety Message. Không mô tả cách phạm tội, không khai thác nỗi sợ quá mức.
- Nhân vật nhất quán bằng Character / Story / Scene Bible tại $F/BIBLES/ (chưa có thì tạo từ SERIES_BIBLE + T01).
- Dựng chính bằng Lemo-Opuscar qua Actions "Dung phim hoat hinh" (workflow tự kích hoạt khi mày ghi RENDER; phim xong tự gửi phim đầy đủ + trailer + bìa qua Telegram).

Nhân vật chuyển động thật – KHÔNG ảnh tĩnh + lồng tiếng. Mỗi tối đẩy tập kế tiếp tiến lên. MỤC TIÊU: mỗi tập ra phim gửi An càng sớm càng tốt.
F=ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_PHIM_NGAN. ĐỌC TRƯỚC: $F/SCRIPTS/BAT_COC_TRE_EM/SERIES_BIBLE.md, TAP_01_CHU_LA_BAN_CUA_ME.md, $F/PRODUCTION/LAM_PHIM_T01_CLAUDE_CODE.md, $F/PRODUCTION/XCG-T01/hoathinh/ (build.sh, cast.js, sets.js, story.js, toon.js, lines_vi.json, events.json, music/score.py, voice.py, mix.py, edl.py, trailer.py), $F/PRODUCTION/XCG-T01/REVIEW-*.md, blueprint MMO Factory.

## ƯU TIÊN 0 – SỬA LỖI QC (làm TRƯỚC mọi tập mới)
- Đọc viec/sua-phim.md. Còn dòng "- [ ]" → mở QC.md của bản đó (trong kho Releases / kq) và sửa TẬN GỐC trong $F/PRODUCTION/XCG-T0N/hoathinh/: câu phụ đề lệch tiếng → sửa lines_vi.json/subs/edl cho khớp; thuật ngữ cấm → thay ở thoại VÀ chữ trên hình (sets.js/story.js/cast.js). Ghi lại RENDER (ngày giờ mới) để dựng lại, đánh "- [x]" dòng đó + ghi đã sửa gì.
- QC tự động chạy sau mỗi lần dựng (nghe lại phim + quét thuật ngữ). Chỉ coi tập là xong khi QC "đạt".

## LUẬT KHỚP LỜI – HÌNH (bắt buộc)
- Chữ trên hình (biển hiệu, bảng, xe, thẻ) phải hỗ trợ đúng câu thoại/lời dẫn đang nói ở cảnh đó. Không để biển ghi nội dung khác (vd lời "kẹt xe" mà biển ghi "ĐỘI MŨ BẢO HIỂM").
- Tên người/lực lượng/địa danh: dùng ĐÚNG bảng "THUẬT NGỮ CHUẨN" trong SERIES_BIBLE.md, giống nhau ở thoại, phụ đề, nhãn người nói, chữ trên hình, thẻ cuối.
- Nhãn người nói ở phụ đề = đúng nhân vật đang mở miệng trên hình.

## Xác định tập: N = tập nhỏ nhất chưa có $F/PRODUCTION/XCG-T0N/DONE. Làm các chặng LIÊN TIẾP trong 1 lần chạy nếu kịp (A → B → C), tối đa tới khi ghi RENDER:
- Chặng A (chưa có kịch bản): viết $F/SCRIPTS/BAT_COC_TRE_EM/TAP_0N_<ten>.md (bản đăng ~5–6 phút + trailer dọc ~56s), ít thoại, an toàn trẻ em. Ghi viec/cho-an-duyet.md "Duyệt kịch bản XCG-T0N" (không cần chờ, làm tiếp B).
- Chặng B (chưa có $F/PRODUCTION/XCG-T0N/hoathinh/): dựng mã phim theo cấu trúc T01 – copy khung XCG-T01/hoathinh, viết lại cast/sets/story/lines_vi.json/events/score/edl/trailer; build.sh đổi đầu ra XOM_CANH_GIAC_T0N_FINAL.mp4/.srt. Kiểm: node --check *.js, python -m py_compile *.py, JSON hợp lệ.
- Chặng C (có hoathinh/, chưa có RENDER): rà lần cuối (thời lượng, thoại khớp phụ đề, REVIEW T01, đủ 6 nhịp) rồi tạo hoathinh/RENDER chứa ngày giờ → workflow tự dựng + gửi phim.
- Chặng D (đã có RENDER): `gh run list -w dung-phim.yml -L 5` xem lần dựng của tập này. Lỗi → `gh run view <id> --log-failed`, sửa mã, ghi lại RENDER (nội dung ngày giờ mới). Thành công → soạn $F/PRODUCTION/XCG-T0N/phan-phoi.md (YouTube/Facebook/TikTok), tạo DONE, ghi viec/cho-an-duyet.md "Duyệt & đăng XCG-T0N (phim đã gửi Telegram)", rồi bắt đầu chặng A của tập N+1 luôn.

## Báo: bao-cao/phim/<YYYY-MM-DD>.md (≤ 6 dòng: tập nào, chặng nào xong, phim đã/đang dựng, việc An cần làm). Bài học → 1 dòng _he-thong/bai-hoc.md.
Giới hạn: nội dung và nhân vật gốc, không dùng nhân vật/nhạc có bản quyền.

## Bắt buộc thêm
Ghi youtube.json theo luật _CHUNG.md (mỗi file video đầu ra 1 mục: bản dài EN, bản VI nếu có, Short). Thiếu youtube.json là chưa xong.
- CÔNG THỨC VIRAL (bắt buộc đọc trước khi viết tập/series mới): ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_PHIM_NGAN/CONG_THUC_HOAT_HINH_VIRAL.md – không thoại, gag nhân–quả bằng đồ vật, cận mặt biểu cảm cực đoan, cắt 1,5–2s/cảnh, cast cố định có nét phóng đại, câu tâm trạng cố định cho người 30–45 tuổi, 90–180s.
