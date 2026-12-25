# CHECKPOINT GIÁM ĐỐC MMO (tiết kiệm quota Claude – An 18/12/2026 14:14)
Đọc file này ĐẦU lượt; chỉ mở file đổi từ "commit_cuoi" (git diff --name-only <commit_cuoi>..HEAD). Cuối lượt ghi đè.

commit_cuoi: HEAD_SAU_PUSH
cap_nhat: 2026-12-25 11:55 VN

## Trạng thái
- Xưởng PC không chạy 20–25/12 (Claude in Chrome chưa nối; máy ảo không có trình duyệt). Đã báo An 24/12 (2 lần) → lượt này không báo lại.
- T1 (bản D): 17/18 clip, thiếu C13 (Veo). Khoá dựng (CHO_NHAC.md) tới khi An chọn nhạc V3. C21–C26 chưa khung.
- T2: clip C01–C06, C08, C09, C11 + C14 ảnh, OUTRO. Khung C19 ĐẠT 9/10 (FLUX.2 klein) đã chép clip-mv/khung 25/12 → mv-hf-wan tự làm clip (đã gọi chạy 11:5x). Thiếu: C07, C10 (Veo, khung có), C12, C15 (khung đang làm lại trên HF), C13, C16, C17 (cần khung, Veo).
- hf_khung: FLUX.2 klein chạy được, giờ đứng đầu; Qwen-Fast luôn RuntimeError, Qwen gốc đòi 360s GPU. C15 v1 bỏ → "lan":2 ra tên T2_C15_v2. C12 prompt mới (bản cũ bị content filter).
- Kaggle Wan: kernel QUEUED 86 giờ (từ ~21/12). Không có việc mới cho Kaggle (3 cảnh đầu giao HF). Nếu còn QUEUED khi có việc → push mới sẽ thay.
- Nhịp tim 24/7 đứt 24/12 19:14Z (bước gh workflow run lỗi), đã dispatch lại 25/12 ~04:50Z. Cron '41 */6' không tự mở lại → nếu lại đứt, xem lỗi bước "gh workflow run".
- GNN-001: 21/21, đã dựng, chưa đăng. Credit sổ tới 25/12: T1 45, T2 45, GNN 60; 20–25/12 dùng 0.
- Viral: không có báo cáo mới từ 24/12. XCG: không dựng. BĐS: NGOÀI PHẠM VI.

## Việc lượt kế (25/12 19:41)
- Log mv-hf-wan (lượt dispatch 11:5x + 19:53): clip T2_C19 → chấm ≥ 8 → clip-mv; khung T2_C12, T2_C15_v2 → chấm ≥ 9 → chép clip-mv/khung/T2_C12.png, T2_C15.png.
- Nhịp tim còn chạy không (runs nhip-tim.yml).
- Sổ xưởng: Chrome đã nối chưa.
- Báo cáo Tết 25/12 (bao-cao/tet-2027/2026-12-25.md) + thông báo.
- Chờ An (viec/cho-an-duyet.md): nhạc V3 · dấu Veo/✦ · TT-20261215 giọng · GNN-002 · 3 concept hài · AGNES_API_KEY · Flashloop · XCG.
