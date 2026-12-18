# Máy ảo Xưởng phim 24/7 – hướng dẫn cho An (làm 1 lần, ~30 phút)

PC ngủ → tác vụ "🎬 Xưởng phim – MÁY ẢO" tự làm tiếp Google Flow trên máy ảo (máy ảo chạy 24/7, 0đ).
PC thức → PC làm như cũ, máy ảo đứng yên (tránh làm trùng, tránh đốt trùng credit).

## Bước 1 – Đăng ký Oracle Cloud (Bro tự làm, Claude không làm thay được)
1. Vào https://signup.cloud.oracle.com → Free Tier. Home region: **Singapore** (gần VN; chọn rồi không đổi được).
2. Xác minh thẻ (Oracle giữ tạm ~1 USD rồi trả lại; gói Always Free không trừ tiền). KHÔNG bấm "Upgrade to Pay As You Go".

## Bước 2 – Tạo máy
1. Menu ☰ → Compute → Instances → **Create instance**.
2. Image: **Canonical Ubuntu 24.04** (aarch64). Shape: **Ampere → VM.Standard.A1.Flex, 4 OCPU, 24 GB RAM** (báo hết chỗ → thử 2 OCPU / 12 GB, hoặc thử lại sau vài giờ).
3. SSH keys: **Generate a key pair for me → Save private key** (lưu file `.key` vào `C:\Users\An Nguyen\.ssh\oracle.key`).
4. Show advanced options → Management → **Paste cloud-init script** → dán toàn bộ file `ha-tang/may-ao/cloud-init.yaml`.
5. Create. Đợi ~10–15 phút cho máy cài xong. Ghi lại **Public IP**.

## Bước 3 – Vào màn hình máy ảo (qua đường hầm SSH, an toàn)
PowerShell trên PC:
```
ssh -i "$HOME\.ssh\oracle.key" -L 6080:localhost:6080 ubuntu@<PUBLIC_IP>
cat ~/MAT_KHAU_VNC.txt
```
Giữ cửa sổ đó mở → trình duyệt mở `http://localhost:6080/vnc.html` → Connect → nhập mật khẩu vừa hiện.

## Bước 4 – Đăng nhập 1 lần trong máy ảo
1. Chromium tự mở Flow → **đăng nhập Google** (đúng tài khoản đang dùng Flow trên PC).
2. Cài extension **Claude** từ Chrome Web Store → đăng nhập claude.ai (đúng tài khoản Claude này).
3. Mở dự án Flow 1 lần cho chắc đã vào được.

## Bước 5 – Token đẩy clip (để clip từ máy ảo về kho)
1. GitHub → Settings → Developer settings → Fine-grained tokens → Generate: Repository access **chỉ An-Nguyen81/annn-xuong**, Permissions → **Contents: Read and write**. Hạn 1 năm.
2. Trong cửa sổ SSH: `echo 'DÁN_TOKEN_VÀO_ĐÂY' > /etc/annn/gh_token` (không gửi token cho ai, không dán vào chat).

## Xong
Nhắn Claude "máy ảo xong". Tác vụ máy ảo tự nhận ra trình duyệt mới (không phải Chrome PC, không phải Brave) và bắt đầu thay ca khi PC ngủ.
Clip làm trên máy ảo → GitHub Release `flow-may-ao` của repo annn-xuong.
