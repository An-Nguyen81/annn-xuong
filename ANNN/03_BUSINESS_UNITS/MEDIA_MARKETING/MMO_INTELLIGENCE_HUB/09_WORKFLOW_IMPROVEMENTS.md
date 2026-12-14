# Workflow Improvements (đã triển khai)
| Ngày | Cải tiến | File / commit | Rollback |
|---|---|---|---|
| 2026-12-14 | Tắt Xóm Cảnh Giác (dây chuyền bỏ qua) | KENH_PHIM_NGAN/DUNG_KENH.md, scripts/day-chuyen.sh | xoá DUNG_KENH.md |
| 2026-12-14 | Tắt MV kiểu cũ (nv3d hình khối) | scripts/day-chuyen.sh | khôi phục dòng mv:* |
| 2026-12-14 | Bot Telegram học link (film/nhạc/hệ thống) + không mất tin | scripts/duyet.py, hoc_link.py, hoc-link.yml | revert commit d34423e |
| 2026-12-14 | Lệnh Telegram "nghe dat/bo TT-xxx" | scripts/duyet.py | revert e65ff87 |
| 2026-12-14 | Làn nhạc: 2 bài/tuần, chờ An duyệt, tiếng Việt, bỏ fal.ai, bỏ QC tự chấm | day-chuyen.sh, tao-nhac.yml, am-nhac.md | revert 7406bfc |
| 2026-12-14 | MMO trend: script API + Google Search, timeout 25', không gửi bản đoán | scripts/mmo_trend.py, mmo-trend.yml | khôi phục cron dau-nao.yml |
| 2026-12-14 | TTS push thử lại 5 lần; tắt sheet-nhan-vat lỗi thời | tts-ganuna.yml, sheet-nhan-vat.yml | revert 8fac9cd |
| 2026-12-14 | Giọng trẻ v2: demucs + Praat formant (tắt mặc định, GIONG_TRE=1) | _tools/giong_tre_v2.py, giong-tre.yml | biến GIONG_TRE=0 |
| 2026-12-14 | Chặn sản phẩm kém khỏi "duyet het" | KHO_SAN_PHAM.md | sửa trạng thái |
