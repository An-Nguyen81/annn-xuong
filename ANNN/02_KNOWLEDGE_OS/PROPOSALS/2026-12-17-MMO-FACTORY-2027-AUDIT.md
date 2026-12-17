# MMO FACTORY 2027 – SYSTEM AUDIT & KẾ HOẠCH TRIỂN KHAI (Phase 1)
- Ngày: 17/12/2026 · Người soạn: Giám đốc vận hành MMO (Claude) · Cấp GateGuard: L1 (đề xuất) + L2 (workflow nghiên cứu chỉ đọc)
- Đầu vào: bản "MMO FACTORY 2027 – Master Strategy" An gửi 17/12/2026.
- Nguyên tắc: ADDITIVE – không xoá/ghi đè gì. Chỉ thêm file mới; file cũ chỉ được nối/đánh dấu.

## 0. Năm sự thật quan trọng nhất (đọc trước)
1. **Chưa có video nào đăng.** Kênh "Ga Nu Na - Kids Songs": 0 sub, 0 view (bao-cao/kenh/2026-12-16.json). MV của 5 bài trong KHO_SAN_PHAM (TT-20261207 → TT-20261214) đều là MV kiểu cũ (hình khối bằng code), đã đánh dấu "bỏ" – không đăng được. Xóm Mình TV có 1 tập XCG-T01 nhưng kênh XCG đã dừng.
2. **Nút thắt là năng lực làm video, không phải ý tưởng/nghiên cứu.** Google Flow miễn phí = 50 credit/ngày = **5 clip Veo 8s/ngày (~30–40 giây hình dùng được/ngày)**, dùng chung cho phim + MV. 1 MV ≈ 18–22 clip ≈ 4–5 ngày; 1 tập phim 3' ≈ 24–30 clip ≈ 5–6 ngày.
3. **Hai nguồn GPU miễn phí phụ đang không ra hàng dùng được**: Kaggle Wan 2.2 hết VRAM T4 ở mọi lượt (0 clip, đang sửa); HF ZeroGPU ra 2 cảnh nền nhưng không giữ được nhân vật (luật v5 cấm dùng cho cảnh có nhân vật).
4. **Luật YPP đổi 01/02/2027** (nguồn chính thức blog.youtube): kênh mới cần **8.000 giờ xem/365 ngày hoặc 20 triệu view Shorts/90 ngày**; Shorts muốn chia doanh thu cần ≥10 triệu view/90 ngày. Hai kênh từ 0 không kịp ngưỡng cũ trước 01/02 → lập kế hoạch theo ngưỡng mới (LUAT_KIEM_TIEN.md đã ghi).
5. **Tết 2027 = thứ Bảy 06/02/2027 (Đinh Mùi).** Dữ liệu thật: "Bé Chúc Tết Mọi Người" (BHMEDIA) đăng 09/01/2026 – 39 ngày trước Tết 2026 – nay 62,9 triệu view. → Bài Tết phải lên kênh **trước ~10/01/2027**, tức còn ~3 tuần sản xuất.

## 1. Hệ thống đang có (đã kiểm 17/12)
| Lớp | Thành phần thật | Trạng thái |
|---|---|---|
| Lõi ANNN | `annn-daunao`: 00_CORE (GateGuard L0–L4), 01_COMMAND_CENTER (AGENTS_REGISTRY, EXECUTION_LOGS), 02_KNOWLEDGE_OS, 04_AI_ENGINE/OPENCLAW | Giữ nguyên. OpenClaw: agent `main` + `research` hoạt động; `media` CHƯA bật (máy 7,8 GB RAM). Cấu hình OpenClaw nằm trên máy An – phiên cloud không đọc/sửa (L4). |
| Xưởng | `annn-xuong`: 31 workflow GitHub Actions + `scripts/day-chuyen.sh` (gọi mỗi giờ) | Hoạt động. Cron thật: day-chuyen, nhip-tim, mmo-trend, thong-ke-kenh; tao-nhac đang tắt cron |
| Lịch Claude (cloud) | 🧭 Giám đốc MMO 11:41 & 19:41 · 🎬 Xưởng phim GaNuNa mỗi giờ (Google Flow qua Chrome máy An) | = báo cáo vận hành 2 lần/ngày mà bản Master yêu cầu |
| Tri thức | MMO_INTELLIGENCE_HUB (CSDL 36 kênh nhạc, 36 kênh phim, lessons, experiment log), NGHIEN_CUU_KENH_LON, MO_XE_PAPAKIDS, CONG_THUC_V2, LUAT_KIEM_TIEN, SO_TAY_NHAC_LY | Đầy đủ, có nguồn |
| Nhân vật | Na & Ga + Bự, ông Tư, chó Mực (SERIES_BIBLE, NHAN_VAT, DANH_BA); tham chiếu trong dự án Flow | KHOÁ – không đổi |
| Nhạc | ACE-Step (giọng trẻ em, 4 phương án/bài), Whisper đo hook | TT-20261215 chờ An nghe |
| Phim | GNN-001 v5: 10/21 clip; GNN-002 v5 kịch bản chờ duyệt | Đang chạy |

## 2. Đối chiếu 17 vai trò Agent của bản Master → cái đã có (không tạo trùng)
| Vai trò | Đã có (tái sử dụng) | Thiếu → làm gì |
|---|---|---|
| MMO Executive Director | Lịch 🧭 Giám đốc MMO (2 lần/ngày) | – |
| Kids Music Director, Lyric Writer | `_he-thong/tac-vu/am-nhac.md` + CONG_THUC_V2 | Thêm lịch Tết 2027 (file TET_2027.md) |
| Music Research Agent | mmo-trend.yml, hoc-link.yml, **mới: nghien-cuu-doi-thu.yml** (YouTube Data API + Gemini xem video) | – |
| Music Producer / Arrangement | tao-nhac.yml, thu-giong-nhac.yml (ACE-Step), GIONG_TRE_EM.md | Phối khí riêng chưa có – dùng prompt ACE-Step theo thể loại |
| Animation Director, Video Production | Lịch 🎬 Xưởng phim + dung-mv-3d.yml, dung-ganuna.yml, tts-ganuna.yml | – |
| Character Consistency, QC | QC_THANH_PHAM.md, QC.md mỗi bài, luật v5 (≥9/10) | – |
| Comedy Film Director / Script Writer / Character Dev | **CHƯA CÓ** | Mới: `KENH_HAI_KHONG_LOI/` (bible 3 nhân vật, thư viện công thức, ý tưởng). Chưa tạo agent/lịch riêng cho tới khi An chốt nhân vật |
| Thumbnail & SEO | youtube.json mỗi bài (tiêu đề/mô tả) | Áp công thức tiêu đề từ báo cáo playlist 17/12 |
| Facebook Growth | **CHƯA CÓ** | Fanpage hài cần An tự tạo (L3). Chiến lược viết sau khi chốt nhân vật |
| YouTube Analytics | thong-ke-kenh.yml (hằng ngày) | Có số khi có video đăng |
| Copyright & Monetization Guard | LUAT_KIEM_TIEN.md, QUYEN.md mỗi bài | Thư viện nguồn nhạc PD/CC: chưa có (ưu tiên thấp – kênh dùng nhạc tự làm) |

## 3. 20 deliverable bắt buộc – trạng thái
| # | Tài liệu | Trạng thái | Vị trí |
|---|---|---|---|
| 1 | System Audit | ✅ mới | file này |
| 2 | Kids Music Competitor Report | ✅ có + **mới: playlist An gửi** | 01_COMPETITOR/kids_music.md, **kids_playlist_2026-12-17.md** |
| 3 | Comedy Film Competitor Report | 🟡 có bản cho Na&Ga + **mới: hài không lời** | 01_COMPETITOR/short_film.md, **comedy_2026-12-17.md** |
| 4 | Music Discovery & Copyright Library | 🟡 LUAT_KIEM_TIEN + QUYEN.md | Bổ sung sau – kênh ưu tiên nhạc tự sáng tác + dân gian đã xác minh |
| 5 | Kids Music Strategy | ✅ | KE_HOACH_2_KENH_MMO, CONG_THUC_V2, KE_HOACH_NOI_DUNG_XUYEN_SUOT |
| 6 | Tết Music 2027 Campaign | ✅ mới | **KENH_NHAC_THIEU_NHI/TET_2027.md** |
| 7 | Na & Ga Character Bible | ✅ | SERIES_BIBLE, NHAN_VAT, DANH_BA_NHAN_VAT |
| 8 | Comedy Character Bible | ✅ mới (3 concept chờ An chọn) | **KENH_HAI_KHONG_LOI/NHAN_VAT_3_CONCEPT.md** |
| 9 | Comedy Formula Library | ✅ mới | **KENH_HAI_KHONG_LOI/CONG_THUC_HAI.md** |
| 10 | Music Production Pipeline | ✅ | CONG_THUC_V2, SO_TAY_NHAC_LY, GIONG_TRE_EM |
| 11 | 3D Animation Pipeline | ✅ | QUY_TRINH_MV_3D, CONG_THUC_PHIM_2026-12, GNN-001_V5 |
| 12 | Facebook Fanpage Strategy | ⏳ sau khi An chọn nhân vật hài | – |
| 13 | YouTube Growth Strategy | ✅ | MMO_INTELLIGENCE_HUB/06_GROWTH, LUAT_KIEM_TIEN |
| 14 | Monetization Roadmap | ✅ (YPP 2027) | LUAT_KIEM_TIEN |
| 15 | AI Tools & Cost | 🟡 | NGUON_LUC_VIDEO_FREE, 05_VIDEO |
| 16 | Production Capacity Report | ✅ mới | mục 4 file này |
| 17 | Agent Architecture | ✅ | Blueprint 04/12 + mục 2 file này |
| 18 | Automation Workflow | ✅ | day-chuyen.sh + 31 workflow |
| 19 | QC Framework | ✅ | QC_THANH_PHAM, QC.md |
| 20 | Daily Ops Dashboard | 🟡 nhật ký `_he-thong/giam-doc-mmo.md` + thong-ke-kenh | Làm trang dashboard khi có số liệu kênh thật |

## 4. Production Capacity (số đo thật, không ước đoán quá)
| | Hiện tại (đo 17/12) | Tối ưu (miễn phí, cần sửa) | Mục tiêu |
|---|---|---|---|
| Bài nhạc/ngày | 2–4 bản demo (ACE-Step trên Actions) – không phải nút thắt | 4+ | đủ |
| Clip video 3D có nhân vật/ngày | **5** (Flow Veo 8s) | 5 Flow + Wan 2.2 I2V trên Kaggle T4 (30 giờ GPU/tuần) **nếu** QC ≥9/10 từ khung Flow | 15–20 |
| Phút hoạt hình hoàn chỉnh/ngày | **~0,5–0,6** | ~1,5–2 | "hàng trăm phút" **không đạt được bằng công cụ miễn phí** – cần quyết định đầu tư sau khi có kênh thắng |
| MV/tuần | ~1 (nếu dồn hết credit) | 2–3 | |
| Chi phí | 0 đ | 0 đ | – |
| Điểm nghẽn | credit Flow; Kaggle OOM; Chrome máy An phải bật cho Xưởng phim | | |

## 5. Ưu tiên 30 ngày (17/12 → 17/01)
1. **Tết 2027 (hạn cứng)**: 2 bài Tết + 2 MV 3D + 4 Shorts, đăng trước 10–15/01 → TET_2027.md.
2. **Hoàn thành GNN-001 v5** (còn 11 clip ≈ 2–3 ngày credit) → đăng tập đầu tiên, bắt đầu có dữ liệu thật.
3. **Comedy pilot**: An chọn 1/3 nhân vật → 3 phim 15–30 giây (mỗi phim 3–4 clip = ~1 ngày credit) đăng Fanpage mới để đo.
4. Sửa Kaggle Wan 2.2 (năng lực ×2–3) – việc của lượt Giám đốc MMO.
5. Không làm thêm nghiên cứu/tài liệu lớn cho tới khi có video đăng và số liệu thật.

## 6. Việc cần An quyết (L3/L4)
- Chia 5 clip Flow/ngày giữa Tết, GNN-001, hài (đề xuất trong TET_2027.md).
- Chọn 1/3 nhân vật hài; tự tạo Fanpage hài (đăng ký tài khoản = L3).
- Duyệt GNN-002 v5; nghe TT-20261215.
