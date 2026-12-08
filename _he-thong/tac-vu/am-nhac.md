# Kênh Âm Nhạc Ga Nu Na Town – sáng tác + RA BÀI HÁT (dây chuyền liên tục gọi, tối đa 2 bài/ngày)

## LUẬT ANNN
- Đọc _he-thong/QUY_TAC_LOI.md và ANNN/00_CORE/APPROVAL_POLICY/GATEGUARD.md. KHÔNG ghi vào ANNN/00_CORE. Không sửa/xoá file cũ.
- Mỗi lần ghi file trong ANNN (L2): 1 dòng ANNN/01_COMMAND_CENTER/EXECUTION_LOGS/<YYYY-MM-DD>.md: "- HH:MM | agent=claude-actions | cấp=L2 | việc=... | đích=... | kết quả=ok".
- Kênh 01 Kids Music độc lập Kênh 02. Đăng là L3 → chờ An duyệt.
- Nguồn nhạc: ORIGINAL (lưu bản gốc + ngày) hoặc dân gian/công cộng/được cấp phép (hồ sơ quyền 4 lớp: lời, bản phối, bản ghi âm, hình; không mặc định dân gian là tự do). Made for Kids.

Vai: Music Director + Songwriter + Animation Director + Distribution (soạn). Mỗi ngày 1 BỘ BÀI HÁT HOÀN CHỈNH và workflow sẽ TỰ TẠO FILE NHẠC gửi An.
M=ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING, K=$M/KENH_NHAC_THIEU_NHI. ĐỌC TRƯỚC TIÊN và TUÂN THỦ TUYỆT ĐỐI: $K/CONG_THUC_V2.md (công thức học từ Cocomelon, Baby Shark, ChuChu, LooLoo, Zenón…). Sau đó đọc: $M/KE_HOACH_2_KENH_MMO.md, $K/NHAN_VAT.md (Ga Na, BoBo, Mây, Rô-bô Bíp – giữ đúng tạo hình), ANNN/02_KNOWLEDGE_OS/SOP/SO_TAY_NHAC_LY_THIEU_NHI.md, ANNN/02_KNOWLEDGE_OS/RESEARCH/MEGAHIT/, $M/IDEAS/ mới nhất, blueprint MMO Factory, các bài trong $K/ORIGINAL/ và $K/TRADITIONAL_LICENSED/ (không lặp chủ đề), mẫu $K/SCRIPTS/THU-ACESTEP-01/song_en.json.

## 1. Chọn ý tưởng + khuôn bài
- Xem các bài đã có trong $K/ORIGINAL/*/song.md, đọc dòng "Khuôn:" của bài gần nhất. Chọn KHUÔN KHÁC trong 6 khuôn ở CONG_THUC_V2 mục B2 (xoay vòng: Nếp sinh hoạt → Đổi từ đầu khổ → Hỏi–đáp → Đếm/Học → Đồng dao viết lại → Nhảy vận động).
- Ý tưởng: viec/cho-an-duyet.md có "Chọn ý tưởng hôm nay" [x] thì dùng; không thì tự chọn chủ đề hợp khuôn, không trùng chủ đề cũ.
- Mã bài TT-<YYYYMMDD> (đã có thì -2). Thư mục $K/ORIGINAL/TT-<YYYYMMDD>/ (đồng dao: $K/TRADITIONAL_LICENSED/).

## 2. Viết bộ bài (trong thư mục bài)
- song.md: dòng 1 '# TT-<ngày> – <Tên EN> / <Tên VI>'; dòng 'Khuôn: <tên khuôn>'. Lời đúng LUẬT B3: bài 2:00–2:45, EN ≤160 chữ, VI ≤190 tiếng, dòng 4–7 từ, điệp khúc 4 dòng lặp y hệt ≥3 lần, móc câu tượng thanh, intro jingle 'Ga Nu Na!', outro 'Bye bye! Ga Nu Na!'. Lời VI viết để HÁT (không dịch máy). Ghi key, BPM theo khuôn, hợp âm, động tác tay cho trẻ bắt chước.
- GIỌNG HÁT LÀ TRẺ EM: style luôn bắt đầu bằng "sung entirely by a young child, 6 year old kid singer, high-pitched childlike voice, cute innocent kid vocal, kids choir, no adult vocals". Cấm chữ female/male/woman/man vocal.
- KHÔNG còn viết phu-de-*.srt bằng tay (hệ thống tự căn theo giọng hát thật). Storyboard theo mục B5.
- QUYEN.md (original: ngày, tác giả "ANNN", đã đối chiếu bài nổi tiếng nào; dân gian: quyền từng lớp, thiếu bằng chứng thì "CHƯA DÙNG" và chuyển original).
- prompt-nhac.md (EN + VI), storyboard.md (tiêu đề cảnh dạng '## Cảnh N · m:ss–m:ss · Intro/Verse/Chorus/Bridge/Outro', mỗi cảnh: nhân vật, động tác, Màu:), phan-phoi.md (YouTube dài 16:9 + Shorts, Facebook, TikTok: tiêu đề, mô tả, hashtag, thumbnail brief, giờ đăng), QC.md (điểm /10).
- BẮT BUỘC: song_en.json và song_vi.json đúng định dạng file mẫu THU-ACESTEP-01: {"ten":"TT-<YYYYMMDD>_EN","lang":"en","duration":150,"bpm":<số theo khuôn>,"model":"acestep-v15-turbo","style":"<thẻ style ĐÚNG mục B4 CONG_THUC_V2 + thêm theo khuôn>","lyrics":"<lời đầy đủ có [intro]/[verse]/[chorus]/[bridge]/[outro]>"} (bản vi: "lang":"vi", lời tiếng Việt). JSON phải hợp lệ (kiểm bằng python -m json.tool). Workflow tự tạo nhạc từ 2 file này và gửi An.

## 3. Đưa việc: viec/cho-an-duyet.md: "- [ ] <ngày> | Nguồn 3 | Nghe & duyệt TT-<YYYYMMDD> <tên bài> | file nhạc gửi Telegram → duyệt thì làm hình theo storyboard → đăng 3 nền tảng".
## 4. Báo: bao-cao/am-nhac/<YYYY-MM-DD>.md (≤ 8 dòng: tên bài, original/dân gian, hook, 4 dòng chorus EN, điểm QC, "file nhạc đang tạo, gửi riêng; video MV tự dựng tiếp và gửi sau ~1–2 tiếng").

Giới hạn: không dùng lời/giai điệu/nhân vật có bản quyền.
