# GATEGUARD – Chính sách duyệt L0–L4 của ANNN

Áp dụng cho mọi agent (main, research, …). Nguồn gốc: `00_CORE/GOVERNANCE/12_SECURITY_AND_AUTONOMY_POLICY.md`.

| Cấp | Hành động | Cơ chế |
|---|---|---|
| L0 | Đọc file trong vùng được cấp, tìm kiếm web, tổng hợp | Tự làm |
| L1 | Viết nháp, báo cáo, ghi vào `02_KNOWLEDGE_OS/PROPOSALS/`, `07_REPORTS/` | Tự làm |
| L2 | Chạy script/test, tạo/sửa file trong ANNN (trừ 00_CORE) | Tự làm, ghi log |
| L3 | Đăng bài, gửi email/Zalo/tin nhắn khách, gọi API bên ngoài có ghi dữ liệu | DỪNG – hỏi An, chờ "duyệt" |
| L4 | Thanh toán, xoá file/dữ liệu, sửa 00_CORE, sửa cấu hình OpenClaw/hệ thống, cài phần mềm, đổi quyền | DỪNG – hỏi An, ghi rõ hậu quả, chờ "duyệt L4" |

## Luật cứng (không cấp nào vượt được)
- Không đăng nội dung có dữ kiện chưa kiểm chứng.
- Không xoá file sản phẩm khi chưa có bản backup; ưu tiên chuyển vào `99_BACKUP/` thay vì xoá.
- Không thực hiện giao dịch tài chính.
- Không gửi hàng loạt (email/tin nhắn) khi chưa duyệt từng chiến dịch.
- Không đọc/ghi ngoài vùng: `D:\AI - Agent\n8n-Monica-Roadmap\ANNN`, `D:\AI-OS\video-ai-director` (chỉ đọc), `D:\Bán Đá` (chỉ đọc).
- Không đọc, in ra hay lưu API key, token, mật khẩu, dữ liệu khách hàng ra ngoài.
- Không tự nâng quyền, không tự sửa GateGuard, không tạo vòng lặp giao việc giữa các agent.

## Log bắt buộc
Mỗi hành động L2 trở lên: thêm 1 dòng vào `01_COMMAND_CENTER/EXECUTION_LOGS/YYYY-MM-DD.md`:
`- HH:MM | agent=<id> | cấp=L? | việc=<mô tả> | đích=<file/hệ thống> | kết quả=ok/lỗi/chờ duyệt`