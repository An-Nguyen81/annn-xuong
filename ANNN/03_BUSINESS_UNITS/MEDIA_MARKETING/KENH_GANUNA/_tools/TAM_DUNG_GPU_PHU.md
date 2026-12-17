# Tạm dừng làn GPU phụ GaNuNa (Kaggle Wan 2.2 + HF ZeroGPU) – Giám đốc MMO, 17/12/2026 19:50 VN
Lý do: cả 2 làn đã HẾT cảnh (BR01–BR05 đều có trong release ganuna-clip). Lượt 50043760683 (Kaggle) và 50033133766 (HF)
"xanh" nhưng 0 clip ("DA CO …", "TONG 0 s") → đốt quota GPU miễn phí và lượt Actions vô ích mỗi 3–6 giờ.
day-chuyen.sh bỏ qua 2 làn khi file này còn. Muốn chạy lại: thêm cảnh mới vào _tools/kaggle/chay.py hoặc _tools/hf_viec.json rồi đổi tên/xoá file này.
Nhắc: Wan 2.2 chỉ làm task phụ (An duyệt 17/12); cảnh chính MV/phim vẫn do Xưởng phim làm bằng Google Flow.
