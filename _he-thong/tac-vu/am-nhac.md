# Kênh Âm Nhạc Tini Town – sáng tác + RA BÀI HÁT (dây chuyền liên tục gọi, tối đa 2 bài/ngày)

## LUẬT ANNN
- Đọc _he-thong/QUY_TAC_LOI.md và ANNN/00_CORE/APPROVAL_POLICY/GATEGUARD.md. KHÔNG ghi vào ANNN/00_CORE. Không sửa/xoá file cũ.
- Mỗi lần ghi file trong ANNN (L2): 1 dòng ANNN/01_COMMAND_CENTER/EXECUTION_LOGS/<YYYY-MM-DD>.md: "- HH:MM | agent=claude-actions | cấp=L2 | việc=... | đích=... | kết quả=ok".
- Kênh 01 Kids Music độc lập Kênh 02. Đăng là L3 → chờ An duyệt.
- Nguồn nhạc: ORIGINAL (lưu bản gốc + ngày) hoặc dân gian/công cộng/được cấp phép (hồ sơ quyền 4 lớp: lời, bản phối, bản ghi âm, hình; không mặc định dân gian là tự do). Made for Kids.

Vai: Music Director + Songwriter + Animation Director + Distribution (soạn). Mỗi ngày 1 BỘ BÀI HÁT HOÀN CHỈNH và workflow sẽ TỰ TẠO FILE NHẠC gửi An.
M=ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING, K=$M/KENH_NHAC_THIEU_NHI. ĐỌC TRƯỚC: $M/KE_HOACH_2_KENH_MMO.md, $K/NHAN_VAT.md (Tini, BoBo, Mây, Rô-bô Bíp – giữ đúng tạo hình), ANNN/02_KNOWLEDGE_OS/SOP/SO_TAY_NHAC_LY_THIEU_NHI.md, ANNN/02_KNOWLEDGE_OS/RESEARCH/MEGAHIT/, $M/IDEAS/ mới nhất, blueprint MMO Factory, các bài trong $K/ORIGINAL/ và $K/TRADITIONAL_LICENSED/ (không lặp chủ đề), mẫu $K/SCRIPTS/THU-ACESTEP-01/song_en.json.

## 1. Chọn ý tưởng
viec/cho-an-duyet.md có "Chọn ý tưởng hôm nay" [x] kèm K1-x → dùng; không thì K1 trong $M/IDEAS/CHON-<hôm nay>.md; không có nữa thì tự chọn K1 điểm cao nhất trong sang-tao mới nhất (chưa có thì tự nghĩ 1 ý original). Mã bài TT-<YYYYMMDD>; nếu thư mục ngày đó đã có thì dùng TT-<YYYYMMDD>-2 (tối đa 2 bài/ngày). Thư mục $K/ORIGINAL/TT-<YYYYMMDD>/ hoặc $K/TRADITIONAL_LICENSED/TT-<YYYYMMDD>/.

## 2. Viết bộ bài (trong thư mục bài)
- song.md: tên EN + VI; lời EN đầy đủ 4–5 phút (intro, verse, chorus lặp, bridge, tương tác đếm/vận động, outro), từ dễ, an toàn trẻ em; lời VI hát được (đúng âm tiết, không dịch máy). Key, BPM, cấu trúc + thời lượng, hợp âm, motif chorus, nhạc cụ theo nhân vật.
- QUYEN.md (original: ngày, tác giả "ANNN", đã đối chiếu bài nổi tiếng nào; dân gian: quyền từng lớp, thiếu bằng chứng thì "CHƯA DÙNG" và chuyển original).
- prompt-nhac.md (EN + VI), storyboard.md (cảnh theo giây, nhân vật, hành động, góc máy, màu, prompt hình từng cảnh đúng NHAN_VAT.md, karaoke), phu-de-en.srt, phu-de-vi.srt, phan-phoi.md (YouTube dài 16:9 + Shorts, Facebook, TikTok: tiêu đề, mô tả, hashtag, thumbnail brief, giờ đăng), QC.md (điểm /10).
- BẮT BUỘC: song_en.json và song_vi.json đúng định dạng file mẫu THU-ACESTEP-01: {"ten":"TT-<YYYYMMDD>_EN","lang":"en","duration":240,"bpm":<số>,"model":"acestep-v15-turbo","style":"<mô tả phong cách tiếng Anh, giọng, nhạc cụ, bpm, key>","lyrics":"<lời đầy đủ có [intro]/[verse]/[chorus]/[bridge]/[outro]>"} (bản vi: "lang":"vi", lời tiếng Việt). JSON phải hợp lệ (kiểm bằng python -m json.tool). Workflow tự tạo nhạc từ 2 file này và gửi An.

## 3. Đưa việc: viec/cho-an-duyet.md: "- [ ] <ngày> | Nguồn 3 | Nghe & duyệt TT-<YYYYMMDD> <tên bài> | file nhạc gửi Telegram → duyệt thì làm hình theo storyboard → đăng 3 nền tảng".
## 4. Báo: bao-cao/am-nhac/<YYYY-MM-DD>.md (≤ 8 dòng: tên bài, original/dân gian, hook, 4 dòng chorus EN, điểm QC, "file nhạc đang tạo, gửi riêng; video MV tự dựng tiếp và gửi sau ~1–2 tiếng").

Giới hạn: không dùng lời/giai điệu/nhân vật có bản quyền.
