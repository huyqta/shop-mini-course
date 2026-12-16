# Yêu cầu sản phẩm: Shop Mini

## Người dùng & kịch bản

| Vai trò | Kịch bản |
|---|---|
| Khách hàng | Xem danh sách, tìm kiếm không dấu, lọc theo danh mục, xem chi tiết, thêm vào giỏ, sửa số lượng, đặt hàng (COD, không thanh toán online), xem mã đơn. |
| Quản trị viên | Xem đơn mới nhất, thêm sản phẩm, sửa giá/tồn kho (qua API có token). |
| Kẻ tấn công / bot | Spam đặt hàng, dò trang admin, cào dữ liệu → phải bị chặn hoặc làm chậm (Giai đoạn 3). |

## Phải có (MVP theo giai đoạn)

| Giai đoạn | Kết quả quan sát được |
|---|---|
| 1. Frontend | URL `https://shop-web.<subdomain>.workers.dev`: duyệt 8 sản phẩm mock, giỏ hàng lưu `localStorage`, form thanh toán có kiểm tra dữ liệu, CI xanh. |
| 2. Backend | URL `https://shop-api.<subdomain>.workers.dev/api/health` trả `{"status":"ok"}`; web lấy dữ liệu từ D1; đặt hàng thật trừ tồn kho; admin API có token; smoke test xanh sau deploy. |
| 3. Domain & bảo mật | `https://shop.<domain>` và `https://api.<domain>`; `cf-cache-status: HIT` cho danh sách sản phẩm; `/api/admin` bị WAF chặn với IP lạ; spam `POST /api/orders` nhận 429; đặt hàng không có Turnstile nhận 403; header CSP/HSTS có mặt. |

## Ngoài phạm vi

Thanh toán online, đăng ký/đăng nhập khách hàng, upload ảnh, email, đa ngôn ngữ, trang admin có giao diện (bài tập mở rộng).

## Tiêu chí nghiệm thu cuối khoá (CAP-001)

1. Người lạ mở domain trên điện thoại, đặt được 1 đơn, nhận mã `ORD-XXXXXXXX`.
2. `npm test` + `npm run lint` + `npm run typecheck` xanh ở cả `web/` và `api/`; GitHub Actions xanh trên `main`.
3. `npm run smoke` với `BASE_URL` production: tất cả PASS.
4. Thực hiện được 1 lần rollback theo `docs/runbook.md`.
5. Tự giải thích được (ghi trong `notes/`) vì sao giá không lấy từ client, vì sao cần `CHECK (stock >= 0)`, và Workers Cache khác Cache Rules thế nào.
