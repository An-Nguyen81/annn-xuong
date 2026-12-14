# QUY TRÌNH MV 3D – Kênh nhạc Ga Nu Na (An chốt 14/12/2026)
MV phải là **nhân vật 3D chuyển động thật như phim GaNuNa** (bé Na & Ga). CẤM: nhân vật dựng hình khối bằng code (nv3d.py, đã tắt), hoạt hình 2D, ảnh tĩnh kéo zoom (slideshow → YouTube coi là "inauthentic", mất kiếm tiền), cảnh 2 giây.

## Công cụ (miễn phí, cùng chuẩn với phim)
- **Google Flow**, dự án GaNuNa (cùng ảnh tham chiếu nhân vật): Nano Banana tạo khung đầu → Veo 3.1 Lite 8s làm chuyển động.
- Ngân sách Flow miễn phí: 50 credit/ngày = 5 clip Veo (làm mới 21:33 giờ VN); ảnh Nano Banana 3 ≈ 20/ngày. **Chia chung với phim:** phim được ưu tiên cho tới khi xong tập đang làm, sau đó xen kẽ ngày phim / ngày MV.
- Dựng: ffmpeg (GitHub Actions hoặc máy An), cắt theo phách nhạc.

## Các bước (mỗi bài, chỉ bắt đầu khi bài nhạc đã có DUYET.md)
1. **Storyboard** (storyboard.md của bài): 18–22 cảnh, mỗi cảnh 6–8 giây = 1 clip; mỗi cảnh ghi: câu hát, bối cảnh làng + đạo cụ riêng bài, tối đa 2 nhân vật, 1 động tác trẻ làm theo được, góc máy ngang tầm mắt trẻ. Điệp khúc lặp → dùng lại clip điệp khúc ở góc khác (cận/toàn) để tiết kiệm credit nhưng không lặp y hệt.
2. **Khung đầu**: Nano Banana, prompt = khoá nhân vật (GNN-001_V5_LAM_LAI.md) + cảnh. Ghép bảng lưới gửi Telegram "duyet khung TT-xxxx". Khung sai mặt/áo/bối cảnh → làm lại.
3. **Clip**: Veo 3.1 Lite 8s từ khung đã duyệt, prompt có "dancing/singing along to a children's song, mouth moving as if singing, clear gestures"; không lời nói, chỉ tiếng nền nhỏ. QC từng clip ≥ 9/10 (đúng nhân vật, không biến dạng tay/mặt).
4. **Dựng**: nhạc bản An chọn; cắt clip theo phách (mỗi cảnh 4–8 giây, đổi cảnh đúng đầu câu); jingle "Ga Nu Na!" + logo 3s đầu; phụ đề karaoke tiếng Việt (chữ to, dễ đọc); loudnorm −14 LUFS; xuất 16:9 1080p.
5. **Shorts 9:16 dọc gốc**: 20–45 giây điệp khúc + động tác; khung dọc tạo riêng (Nano Banana 9:16 + Veo 9:16), không crop từ bản ngang.
6. **QC + gửi An**: lưới khung tại mỗi câu hát; Telegram "duyet TT-xxxx" → An xem → đăng tay qua YouTube Studio (Made for Kids = CÓ, ghi "Có sử dụng AI hỗ trợ").

## Thời gian ước tính
1 MV ≈ 18–22 clip ≈ 4–5 ngày credit Flow miễn phí. Kết hợp lịch 2 bài nhạc/tuần → thực tế ~1 MV/tuần khi phim không chiếm credit. Muốn nhanh hơn cần thêm nguồn miễn phí giữ được nhân vật (đánh giá Wan 2.2 trên Kaggle từ cùng khung Flow – chỉ dùng nếu QC ≥ 9/10).
