# Runbook: Sổ tay vận hành Shop Mini

> Thay `<subdomain>`, `<domain>` bằng giá trị của bạn. Mọi lệnh chạy trong thư mục `web/` hoặc `api/` như ghi chú.

## 1. Kiểm tra nhanh sức khoẻ hệ thống

```bash
curl -s https://api.<domain>/api/health            # {"status":"ok","products":N}
cd api && BASE_URL=https://api.<domain>/api npm run smoke
```

## 2. Xem log realtime

```bash
cd api && npx wrangler tail shop-api --format pretty   # Ctrl+C để dừng
cd web && npx wrangler tail shop-web --format pretty
```
Dashboard: Workers & Pages → chọn Worker → **Logs** (lọc theo `outcome`, xem `cpuTime`).

## 3. Rollback khi bản mới lỗi

```bash
cd api && npx wrangler deployments list                 # xem các bản đã deploy
cd api && npx wrangler rollback                          # quay về bản ngay trước (sẽ hỏi xác nhận)
```
⚠️ Rollback **không** hoàn tác migration D1. Nếu migration mới làm hỏng dữ liệu, xem mục 5.

## 4. Lỗi thường gặp

| Triệu chứng | Nguyên nhân có thể | Xử lý |
|---|---|---|
| Error 1102 | Vượt CPU 10 ms (gói Free) | Xem `cpuTime` trong Logs; bật cache; giảm log; xem ADR-0002. |
| Web báo "Đã có lỗi xảy ra" ở trang sản phẩm | API sập hoặc Service Binding sai tên | `wrangler tail shop-web`; kiểm tra `services[].service == "shop-api"`. |
| Trình duyệt báo lỗi CORS khi đặt hàng | Origin web chưa có trong `ALLOWED_ORIGINS` | Sửa `vars.ALLOWED_ORIGINS` trong `api/wrangler.jsonc`, deploy lại API. |
| 403 "Thiếu xác minh chống bot" | Thiếu/sai Turnstile token hoặc secret | Kiểm tra sitekey (web) khớp secret (`wrangler secret list` ở api). |
| 401 ở `/api/admin` | Sai `ADMIN_TOKEN` | `npx wrangler secret put ADMIN_TOKEN` để đặt lại. |
| Giá mới không hiện | Cache còn hạn (60 giây) hoặc purge lỗi | Đợi 60 giây; xem log "Purge cache". |

## 5. Sao lưu & khôi phục D1

```bash
cd api && npx wrangler d1 export shop-db --remote --output=backup-$(date +%F).sql
# Khôi phục về một thời điểm (Time Travel):
cd api && npx wrangler d1 time-travel info shop-db
cd api && npx wrangler d1 time-travel restore shop-db --timestamp=<ISO-8601>
```
⚠️ `restore` ghi đè toàn bộ database. Chỉ chạy khi chắc chắn và đã export bản hiện tại.

## 6. Xoay vòng (rotate) bí mật

```bash
cd api && openssl rand -hex 32 | npx wrangler secret put ADMIN_TOKEN
```
Cập nhật token mới vào trình quản lý mật khẩu của bạn; token cũ hết hiệu lực ngay.

## 7. Khi bị tấn công / spam

1. Security → Events: xem IP/đường dẫn bị nhắm.
2. Tạm thời bật **Under Attack Mode** (Overview → Quick Actions) nếu cả domain bị dồn dập.
3. Thêm custom rule chặn IP/ASN/quốc gia cụ thể (CF-003).
