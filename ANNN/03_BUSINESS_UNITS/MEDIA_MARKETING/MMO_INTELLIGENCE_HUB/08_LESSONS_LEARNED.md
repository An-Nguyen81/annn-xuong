# Lessons Learned (đã kiểm chứng)
| Ngày | Bài học | Bằng chứng | Áp dụng cho | Đã cập nhật ở |
|---|---|---|---|---|
| 2026-12-14 | Ghép clip từ nhiều công cụ AI → mỗi công cụ vẽ nhân vật một kiểu; chỉ dùng 1 công cụ + bộ tham chiếu cố định + duyệt khung trước | GNN-001 v4 vs v5 | Film + MV | GNN-001_V5_LAM_LAI.md, QUY_TRINH_MV_3D.md |
| 2026-12-14 | Cảnh AI chỉ nên ≤2 nhân vật, 1 hành động, ≤3 bối cảnh liền mạch | v4 lỗi leo vai/đua/đạp xe | Film + MV | GNN-001_V5 |
| 2026-12-14 | Giọng hát nghe "người lớn" chủ yếu do âm sắc/kiểu hát (vibrato), không do cao độ → nâng pitch (giong_tre.py) là sai chỗ | F0 293 Hz đo được | Music | GIONG_TRE_EM.md |
| 2026-12-14 | Trẻ 3–5 tuổi hát thoải mái trong quãng C–A; giai điệu gọn trong quãng 6, nốt nhấn F#–A; khớp thanh điệu tiếng Việt (sắc lên, huyền/nặng xuống) | MO_XE_PAPAKIDS_NHOMNHOM_AI_2026-12.md | Music | (đang áp dụng bài v2) |
| 2026-12-14 | Kênh thiếu nhi Việt thắng nhờ bài quen thuộc + làm nhiều phiên bản cho bài thắng; đồng dao dân gian = bài quen mà không vướng bản quyền | NhomNhom, PAPAKIDS (vidIQ) | Music + Growth | MO_XE… |
| 2026-12-14 | Tác vụ AI agent không timeout có thể treo và đốt quota Gemini cả ngày → mọi gọi AI phải có timeout + model dự phòng + báo lỗi | mmo-trend 3/3 treo | Hệ thống (mọi workflow Gemini) | mmo_trend.py, hoc_link.py |
| 2026-12-14 | Báo cáo/kho phải chỉ ghi sản phẩm có file thật; release 0 file = không phải sản phẩm | XCG-T02…T08 0 file | Hệ thống | KHO_SAN_PHAM.md |
| 2026-12-14 | Trend không tìm kiếm được → không gửi bản đoán | báo cáo 14/12 kém | Growth | mmo_trend.py |
| 2026-12-14 | Không đánh giá kênh bằng tổng sub; dùng "chỉ số sống" = view 28 ngày ÷ sub. Kids TV 31 tr sub chỉ 45 tr view/28 ngày (1,5) trong khi Toddler Zoo 4 tr sub có 565 tr (141) | vidIQ 25/11–06/12/2026, 01_COMPETITOR/kids_music.md | Growth + Music | 01_COMPETITOR/kids_music.md |
| 2026-12-14 | Đăng nhiều không tạo tăng trưởng; thư viện bài sống lâu mới tạo: Ms Rachel 0 video/28 ngày → 347 tr view, Super Simple 2 video → 532 tr, Kids TV 46 video → 45 tr | vidIQ 06–09/12/2026 | Music + Growth | 01_COMPETITOR/kids_music.md, 06_GROWTH/README.md |
| 2026-12-14 | Chủ đề kỹ năng xã hội/sinh hoạt ("chia sẻ", đi khám răng, an toàn, đi bô) đang thắng 2025–2026: NurSure Sharing 245 tr; BabyBus "Sharing is Caring 2" 59 tr (01/2026); VocaVoca Dentist 164 tr | vidIQ 23/11–08/12/2026 | Music | 01_COMPETITOR/kids_music.md |
| 2026-12-14 | Kênh dịch/lồng tiếng thương hiệu toàn cầu thua kênh Việt gốc: CoComelon Tiếng Việt 8,6 tr view/28 ngày vs BH Media 106 tr → giữ chiến lược tiếng Việt gốc | vidIQ 15/11 & 14/12/2026 | Music + Growth | 01_COMPETITOR/kids_music.md |
| 2026-12-14 | Gắn bài mới vào bài/nhân vật đã thắng của chính mình (crossover nội bộ) là cách nhanh nhất có hit: Bebefinn EP01 "Baby Shark and Bebefinn" 625 tr; FunForKids "Baby Shark Got A Boo Boo" 142 tr | vidIQ 18/11 & 08/12/2026 | Music + Growth | 01_COMPETITOR/kids_music.md |
| 2026-12-14 | Shorts thắng là Shorts có tình huống/cốt truyện mini, không phải đoạn cắt bài: Bearee VN 4/5 top là Shorts 129–258 tr; Short cắt bài cao nhất của SH kids chỉ 0,2 tr | vidIQ 08/11 & 09/12/2026 | Growth (+ Film tham khảo) | 06_GROWTH/README.md |
| 2026-12-14 | Kênh mới vẫn lên nhanh 2023–2026 (VocaVoca +400k sub/28 ngày, Toddler Zoo mở 7/2023 nay 565 tr view/28 ngày, NurSure mở 11/2025 nay 1,14 tỷ view/28 ngày) → không có "quá muộn" | vidIQ 23/11–08/12/2026 | Growth | 01_COMPETITOR/kids_music.md |
