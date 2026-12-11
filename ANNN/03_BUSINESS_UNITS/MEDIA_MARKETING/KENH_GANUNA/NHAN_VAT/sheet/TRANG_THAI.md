# Bộ thiết kế nhân vật GaNuNa (Bước 1 – quy trình studio)
Mọi shot video phải dùng ảnh trong thư mục này làm tham chiếu.

| Nhân vật | Toàn thân 4 góc | 6 biểu cảm | File | Trạng thái |
|---|---|---|---|---|
| Na | ✅ | ✅ | na_v1.png | Đạt – chờ An duyệt |
| Ga | ✅ | ⚠️ 3/6 (đè lên góc sau) | ga_v1.png | Làm thêm ga_bieucam |
| Bự | ❌ chưa | ✅ (thiếu thân) | bu_bieucam_v1.png | Làm thêm bu_than |
| Mực | ⚠️ 2 góc | ✅ | muc_bieucam_v1.png | Làm thêm muc_than |
| Ông Tư | ❌ | ❌ | – | Làm tu_than, tu_bieucam |

Tạo bằng: Na – Cloudinary (Nano Banana 2.1, hết 50 lượt/tháng); còn lại – HF FLUX.1 Kontext free (ZeroGPU 3 lượt/ngày).
Workflow `sheet-nhan-vat.yml` tự chạy 21:50 mỗi ngày, làm tiếp danh sách `_tools/sheet_viec.json`, gửi bảng mới qua Telegram.
