# ADR-0004: Service Binding cho web → API, URL public cho trình duyệt → API

- **Trạng thái:** Chấp nhận — 16/12/2026

## Bối cảnh

Server của Next.js cần đọc sản phẩm từ API. Có 2 cách: `fetch("https://api.example.com/...")` qua Internet, hoặc **Service Binding** `env.API.fetch(...)`.

## Quyết định

- Server-to-server dùng **Service Binding**: không ra Internet, không tốn request public, không bị WAF/Bot Fight Mode của chính zone challenge nhầm (Bot Fight Mode không thể bỏ qua bằng custom rule).
- Trình duyệt gửi đơn hàng tới **URL public** của API (cần CORS). Đây là bề mặt bị bot nhắm tới, nên Giai đoạn 3 đặt Turnstile + rate limit + WAF ở đây.
- `next dev` và `npm run preview` đều nối được binding tới `wrangler dev` của API đang chạy trên máy (dev registry). Đã kiểm chứng.

## Hệ quả

- Phải deploy `shop-api` **trước** `shop-web` (binding cần Worker đích đã tồn tại).
- Workers Cache của API cũng áp dụng cho lời gọi qua Service Binding.
