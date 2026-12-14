#!/usr/bin/env bash
# DÂY CHUYỀN SẢN XUẤT LIÊN TỤC – chạy 1 giờ/lần (Actions "Day chuyen san xuat").
# Không theo giờ cố định: xem trạng thái thật trong repo + các lượt Actions đang chạy, việc nào tới lượt thì đẩy đi.
# KPI (_he-thong/KPI.md): 1–2 sản phẩm/ngày. Mỗi làn chỉ 1 việc cùng lúc để không giẫm nhau.
set -uo pipefail
R=An-Nguyen81/annn-xuong
K=ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_NHAC_THIEU_NHI
F=ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_PHIM_NGAN
KHO=ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KHO_SAN_PHAM.md
HOM_NAY=$(TZ=Asia/Ho_Chi_Minh date +%F)
NOW=$(date +%s)
log() { echo "[day-chuyen] $*"; }

RUNS=$(gh run list -R $R -L 60 --json workflowName,displayTitle,status,createdAt,conclusion 2>/dev/null || echo '[]')
dang_chay() {  # $1 = chuỗi cần có trong displayTitle hoặc workflowName
  echo "$RUNS" | jq -e --arg k "$1" '[.[] | select(.status!="completed") | select((.displayTitle|contains($k)) or (.workflowName|contains($k)))] | length > 0' >/dev/null
}
gio_tu_lan_cuoi() {  # số giờ kể từ lượt gần nhất có $1 trong displayTitle (999 nếu chưa có)
  t=$(echo "$RUNS" | jq -r --arg k "$1" '[.[] | select(.displayTitle|contains($k))][0].createdAt // empty')
  [ -n "$t" ] && echo $(( (NOW - $(date -d "$t" +%s)) / 3600 )) || echo 999
}
chay() { log "→ $*"; gh workflow run "$@" -R $R; }

SP_HOM_NAY=$(grep -c "^| $HOM_NAY |" "$KHO" 2>/dev/null || echo 0)
log "Sản phẩm hôm nay trong kho: $SP_HOM_NAY"

# ===== LÀN NHẠC: viết bài → tạo nhạc → dựng MV =====
if [ -f "$K/DUNG_KENH.md" ]; then
  log "Kênh nhạc Ga Nu Na ĐÃ DỪNG theo lệnh An (DUNG_KENH.md) – bỏ qua"
elif dang_chay "tao-nhac" || dang_chay "Tao nhac" || dang_chay "am-nhac" || dang_chay "Dung MV" || dang_chay "MV3D"; then
  log "Làn nhạc đang có việc chạy – chờ"
else
  viec=""
  for d in $(ls -d $K/*/TT-* 2>/dev/null | sort -r); do
    ls "$d"/song_*.json >/dev/null 2>&1 || continue
    [ -f "$d/BO_QUA.md" ] && continue
    if ! ls "$d"/audio/*.mp3 >/dev/null 2>&1; then
      if [ "$(gio_tu_lan_cuoi 'Tao nhac')" -ge 3 ]; then viec="nhac:$d"; else viec="cho"; fi; break
    fi
    ma=$(basename "$d")
    if grep "| $ma |" "$KHO" 2>/dev/null | grep -qv "bản cũ"; then continue; fi      # đã có MV trong kho
    if dang_chay "Dung MV"; then viec="cho"
    elif [ "$(gio_tu_lan_cuoi "Dung MV: $d")" -ge 3 ]; then viec="mv:$d"
    else viec="cho"; fi
    break
  done
  case "$viec" in
    nhac:*) chay tao-nhac.yml -f bai="${viec#nhac:}";;
    mv:*)   chay dung-mv-3d.yml -f bai="${viec#mv:}";;
    cho)    log "Bài đang dở (chờ nhạc/MV) – chờ";;
    *)      # không còn bài dở → viết bài mới nếu chưa đủ KPI hôm nay (tối đa 2 bài/ngày)
            n=$(ls -d $K/*/TT-$(TZ=Asia/Ho_Chi_Minh date +%Y%m%d)* 2>/dev/null | wc -l)
            if [ "$n" -lt "${BAI_MOI_NGAY:-1}" ]; then chay dau-nao.yml -f tac_vu=am-nhac; else log "Đủ bài hôm nay"; fi;;
  esac
fi

# ===== LÀN PHIM (Xóm Cảnh Giác): mỗi lượt đẩy tập kế tiếp đi hết chặng có thể =====
if [ -f "$F/DUNG_KENH.md" ]; then
  log "Xóm Cảnh Giác ĐÃ DỪNG theo lệnh An (KENH_PHIM_NGAN/DUNG_KENH.md) – bỏ qua"
elif dang_chay "phim" || dang_chay "Dung phim"; then
  log "Làn phim đang có việc chạy – chờ"
elif [ "$(gio_tu_lan_cuoi 'Xuong: phim')" -lt "${GIO_GIUA_2_LUOT_PHIM:-12}" ]; then
  log "Làn phim vừa chạy gần đây – chờ"
else
  chay dau-nao.yml -f tac_vu=phim
fi


# ===== LÀN GANUNA (cloud GPU miễn phí): Kaggle Wan 2.2 mỗi 6h, HF ZeroGPU mỗi 3h =====
G=ANNN/03_BUSINESS_UNITS/MEDIA_MARKETING/KENH_GANUNA
if [ -f "$G/DUNG_KENH.md" ]; then log "GaNuNa dừng"
else
  if dang_chay "Kaggle GPU"; then log "Kaggle đang chạy – chờ"
  elif [ "$(gio_tu_lan_cuoi 'Kaggle GPU')" -ge "${GIO_KAGGLE:-6}" ]; then chay phim-kaggle-ganuna.yml; fi
  if dang_chay "HF ZeroGPU"; then log "HF đang chạy – chờ"
  elif [ "$(gio_tu_lan_cuoi 'HF ZeroGPU')" -ge "${GIO_HF:-3}" ]; then chay hf-wan-ganuna.yml; fi
fi

# ===== BÁO CÁO TĂNG TRƯỞNG: 1 lần/ngày khoảng 8h sáng VN =====
if [ "$(TZ=Asia/Ho_Chi_Minh date +%H)" = "08" ] && [ "$(gio_tu_lan_cuoi 'Thong ke kenh')" -ge 20 ]; then chay thong-ke-kenh.yml; fi

# ===== TỔNG HỢP: Chủ nhật ~10h VN, mỗi tuần 1 lần (tự bỏ qua nếu chưa đủ 5 bài) =====
if [ "$(TZ=Asia/Ho_Chi_Minh date +%u%H)" = "710" ] && [ "$(gio_tu_lan_cuoi 'Tong hop')" -ge 100 ]; then chay tong-hop.yml -f lang=EN; chay tong-hop.yml -f lang=VI; fi
