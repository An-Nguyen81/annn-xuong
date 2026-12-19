# annn-xuong – Xưởng sản xuất MMO (chạy 24/7 miễn phí)

Repo công khai để GitHub Actions chạy không giới hạn phút. Chỉ chứa nội dung 2 kênh:
- **Ga Nu Na Town** – nhạc thiếu nhi (EN + VI): `ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_NHAC_THIEU_NHI/`
- **Xóm Cảnh Giác** – phim hoạt hình ngắn an toàn trẻ em: `ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_PHIM_NGAN/`

## Dây chuyền
| Workflow | Làm gì |
|---|---|
| `day-chuyen.yml` (1 giờ/lần) | Xem trạng thái, đẩy việc kế tiếp: viết bài → tạo nhạc → MV; tập phim kế tiếp |
| `dau-nao.yml` | Gemini CLI (miễn phí) làm tác vụ trong `_he-thong/tac-vu/` |
| `tao-nhac.yml` | Nhạc ACE-Step miễn phí: Hugging Face Space → tự chạy ACE-Step 1.5 trên Actions |
| `dung-phim.yml` | Dựng phim/MV bằng Lemo-Opuscar → gửi Telegram → lưu Releases + `KHO_SAN_PHAM.md` |

Công cụ sản xuất (Flow, Wan, FFmpeg, ACE-Step, Flashloop): sổ đăng ký `_he-thong/cong-cu.json`, chọn bằng `scripts/chon_cong_cu.py`, luật `_he-thong/CONG_CU_FLASHLOOP.md`.

Kho sản phẩm (chưa đăng): `ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KHO_SAN_PHAM.md` + mục Releases.
Đăng bài lên kênh luôn chờ An duyệt. Không lưu bí mật/dữ liệu riêng trong repo này.
