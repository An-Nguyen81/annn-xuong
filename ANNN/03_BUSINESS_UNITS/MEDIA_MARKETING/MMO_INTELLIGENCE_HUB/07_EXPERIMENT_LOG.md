# Experiment Log
| Ngày | Mảng | Giả thuyết | Cách làm | Kết quả đo | Kết luận | Nguồn |
|---|---|---|---|---|---|---|
| 2026-12-14 | Film | Một công cụ (Flow) + khung trước → nhân vật nhất quán hơn ghép 7 nguồn | GNN-001 v5: 21 khung Nano Banana → Veo 3.1 Lite | 10/10 clip đầu QC đạt (mặt/áo/bối cảnh) vs v4 nhiều cảnh lệch | GIỮ – chuẩn mới | TAP/GNN-001_V5_LAM_LAI.md |
| 2026-12-14 | Music | ACE-Step turbo 2B, prompt VN cũ | TT-20261214 2 bản | Whisper khớp lời 54% (bản 1) / 30% (bản 2); An: giọng người lớn, giai điệu chưa hay | CHƯA ĐẠT | ORIGINAL/TT-20261214/audio/CHAM_RO_LOI.md |
| 2026-12-14 | Voice | Giọng "người lớn" do âm sắc, không do cao độ | demucs tách vocal → Praat đổi formant ×1.18 | F0 trung vị gốc 293 Hz (đã ở vùng trẻ em); formant đo ×1.17; độ rõ chữ không đổi đáng kể (Whisper nhiễu) | CHỜ An nghe A/B | KENH_NHAC_THIEU_NHI/GIONG_TRE_EM.md, run 49325449957 |
| 2026-12-14 | Hệ thống | Gemini CLI agent cho trend | dau-nao.yml mmo-trend | 3/3 lần treo 150 phút | BỎ → script API có timeout | scripts/mmo_trend.py |
