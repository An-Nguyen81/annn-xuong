# CHECKPOINT GIÁM ĐỐC MMO (tiết kiệm quota Claude – An 18/12/2026 14:14)
Đọc file này ĐẦU lượt; chỉ mở file đổi từ "commit_cuoi" (git diff --name-only <commit_cuoi>..HEAD). Cuối lượt ghi đè.
Lưu ý: repo clone ở /home/claude/annn-xuong; KHÔNG git add thư mục annn-xuong lồng bên trong (đã exclude).

commit_cuoi: b0c6b26
cap_nhat: 2026-12-26 19:50 VN

## Trạng thái
- 26/12: 0 credit, 0 sản phẩm mới (sáng Flow treo do RAM máy An; chiều xưởng không chạy). Sổ credit không đổi: T1 55, T2 85, GNN 60. Phân bổ cộng dồn 500 tới 27/12.
- T1: 18/18 bản D, khoá dựng chờ nhạc V3. Khung V3 C22/23/25/26 trong Flow, C24 ở clip-mv/khung (đi Wan HF).
- T2: thiếu C12 (Veo) và C17 (khung lần 4).
- HF ZeroGPU 09:00Z thiếu quota (63/105 s). Tối ưu: hf_mv.py tự chờ ≤ 30 phút rồi thử lại 1 lần; timeout 75 phút. Cron 02:41Z, 12:53Z, 14:41Z (GH trễ tới ~6 giờ).
- Actions 12h: xanh hết. Kaggle Wan: không có việc.
- Lệnh xưởng 19:50 (hiệu lực tới 27/12 13:41): Veo T2 C12 → Veo T1 C22/23/25/26 từ ảnh trong Flow → tải → khung T2 C17.
- Báo cáo Tết 26/12 đã viết. Viral: không có báo cáo mới. XCG: không dựng. BĐS: NGOÀI PHẠM VI.

## Việc lượt kế (27/12 11:41)
- Sổ xưởng ca 21:33/sáng 27/12: Veo T2 C12, T1 C22–C26 → chấm (Veo ≥ 9).
- Log mv-hf-wan: có "cho HF mo lai quota" + XONG T1_C24_wan? → chấm clip + khung T2_C17 HF.
- Nếu 27/12 sáng vẫn 0 ca → báo An lần 2 (máy/RAM).
- Chờ An (viec/cho-an-duyet.md): nhạc V3 · dấu Veo/✦ · TT-20261215 giọng · GNN-002 · 3 concept hài · AGNES_API_KEY · Flashloop · XCG.
