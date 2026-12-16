# Môi trường phát triển

Tài liệu này là phần tham chiếu cho issue **ENV-001**. Các phiên bản dưới đây là những phiên bản mà mã mẫu của khoá học **đã thực sự chạy thử** (xem `evidence/`).

## Phiên bản đã kiểm chứng

| Công cụ | Phiên bản đã chạy thử | Ghi chú |
|---|---|---|
| Node.js | 24.22.3 (LTS); mã tham chiếu cũng chạy trên 22.23.5 | Khuyến nghị **Node 24 LTS**. |
| npm | 11.19.1 | npm 10.9 (đi kèm Node 22) bị lỗi `Cannot read properties of null (reading 'edgesOut')` khi cài dự án NestJS 12 → nâng cấp bằng `npm install -g npm@11`. |
| Next.js | 16.5.2 | Tạo bằng `create-next-app@16.5.2`. React 19.3.1. |
| @opennextjs/cloudflare | 1.21.0 | Adapter Next.js → Workers. |
| Wrangler | 4.173.1 | CLI của Cloudflare. |
| NestJS | 12.x (`@nestjs/cli` 12.0.15) | Dự án ESM, TypeScript 6. |
| Vitest | 5.1.2 (web), 4.1.x (api) | Do scaffold của mỗi framework chọn. |
| Hệ điều hành | Ubuntu 24.04 (Linux x64) | macOS tương tự. **Windows: dùng WSL 2** (OpenNext không đảm bảo hỗ trợ đầy đủ Windows thuần). |

> Phiên bản mới hơn thường vẫn chạy, nhưng nếu gặp lỗi lạ, hãy cài **đúng** phiên bản trong bảng (ví dụ `npx create-next-app@16.5.2`).

## Tài khoản cần có (đều miễn phí)

| Tài khoản | Dùng để | Lưu ý chi phí |
|---|---|---|
| GitHub | Lưu code, chạy CI/CD | Miễn phí cho repo cá nhân. |
| Cloudflare | Workers, D1, Turnstile, WAF | Gói **Workers Free** + **Cloudflare Free**. Không cần thẻ thanh toán cho phần chính của khoá học. |
| Nhà đăng ký tên miền (Giai đoạn 3) | Mua domain | **Phần DUY NHẤT tốn tiền** (khoảng vài USD đến vài chục USD/năm tuỳ đuôi). Có thể bỏ qua: xem phương án thay thế trong CF-001. |

## Giới hạn của gói miễn phí cần nhớ

| Giới hạn (Workers Free) | Giá trị | Ảnh hưởng đến dự án |
|---|---|---|
| Request | 100.000/ngày | Đủ cho học tập. Request vào static assets không bị tính. |
| CPU time | 10 ms/request | Rủi ro chính của NestJS (xem ADR-0002). Theo dõi trong Workers Logs. |
| Kích thước Worker | 3 MB (sau nén gzip) | `npm run check:size` chặn nếu vượt 2,8 MB. Web ≈ 0,99 MB, API ≈ 0,7 MB. |
| Startup time | 1 giây | NestJS khởi động ở top-level. |
| Subrequest | 50/request | Mỗi request web gọi API 1–2 lần. |

Nguồn: [Workers limits](https://developers.cloudflare.com/workers/platform/limits/) (truy cập 16/12/2026). Giới hạn có thể thay đổi, hãy kiểm tra lại trên trang chính thức.

## Cấu trúc thư mục của bạn

```text
shop-mini/              ← repo GitHub của bạn (tạo ở ENV-001)
├── .github/workflows/  ← CI/CD (WEB-009, API-008)
├── web/                ← Next.js (Giai đoạn 1)
├── api/                ← NestJS (Giai đoạn 2)
└── notes/              ← nhật ký học tập của bạn
```

## Ảnh chụp môi trường (điền vào `notes/environment-snapshot.md`)

```text
Ngày:
Hệ điều hành:
node -v:
npm -v:
git --version:
npx wrangler --version:
npx wrangler whoami (tên tài khoản, KHÔNG dán token):
```

## Cổng (port) dùng khi chạy local

| Ứng dụng | Lệnh | Địa chỉ |
|---|---|---|
| API NestJS (wrangler dev) | `cd api && npm run dev` | http://localhost:8787/api |
| Web (Next.js dev) | `cd web && npm run dev` | http://localhost:3000 |
| Web (chạy trong runtime Workers) | `cd web && npm run preview` | http://localhost:8788 |
