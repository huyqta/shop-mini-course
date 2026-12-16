# ADR-0001: Next.js 16 + OpenNext adapter để chạy frontend trên Cloudflare Workers

- **Trạng thái:** Chấp nhận — 16/12/2026
- **Bối cảnh:** Khoá học dạy Next.js cho Fresher/Junior, deploy miễn phí lên Cloudflare Workers.

## Các lựa chọn đã xem xét

| Lựa chọn | Ưu điểm | Nhược điểm |
|---|---|---|
| **Next.js + `@opennextjs/cloudflare` (chọn)** | Next.js "thật" (kiến thức dùng được ở Vercel/Node/mọi công ty); có SSR, Server Components, streaming; được Cloudflare và cộng đồng OpenNext duy trì. | Bundle khá lớn (≈1 MB gzip, vẫn dưới 3 MB); Windows thuần không được đảm bảo; một số tính năng cache cần R2. |
| vinext (Cloudflare khuyến nghị mặc định từ 2026) | Build nhanh, bundle nhỏ, 1 lệnh deploy. | Là bản **viết lại** API Next.js trên Vite, còn khoảng trống tương thích; kiến thức "toolchain" khác Next.js gốc. |
| `output: "export"` (static export) | Đơn giản nhất, 0 rủi ro CPU. | Mất SSR/Server Components động → không phù hợp Giai đoạn 2 (dữ liệu từ API). |

## Quyết định

- Dùng Next.js 16.5 với mặc định của `create-next-app` (App Router, TypeScript, Tailwind v4, **Cache Components** bật).
- Cấu hình OpenNext **thủ công** (không chạy `opennextjs-cloudflare migrate`) vì lệnh migrate cố tạo R2 bucket (cần bật R2 trong tài khoản).
- Incremental cache: `static-assets-incremental-cache` (chỉ đọc, miễn phí). Hệ quả: **không dùng ISR/revalidate** của Next.js; việc cache dữ liệu do Workers Cache ở API đảm nhiệm (CF-002).
- `images.unoptimized: true` để không cần binding Cloudflare Images.

## Hệ quả

- Lệnh: `npm run dev` (Node, nhanh), `npm run preview` (runtime Workers thật trên máy), `npm run deploy`.
- Với Cache Components, mọi phần đọc `params`/`searchParams`/dữ liệu động phải nằm trong `<Suspense>`; trang 404 của route động là "soft 404" (HTTP 200 + `noindex`): đây là hành vi đã được Next.js ghi trong tài liệu.
