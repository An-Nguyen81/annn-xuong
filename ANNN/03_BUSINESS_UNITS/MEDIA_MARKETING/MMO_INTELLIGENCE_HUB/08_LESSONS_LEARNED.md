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
