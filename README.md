# 🛒 Shop Mini: Khoá học Frontend React/Next.js qua dự án website bán hàng trên Cloudflare Workers

Khoá học **học bằng cách làm** dành cho **Fresher/Junior**. Bạn tự xây một website bán đồ dùng văn phòng từ con số 0, rồi deploy lên **Cloudflare Workers gói miễn phí**, theo 3 giai đoạn:

| Giai đoạn | Bạn xây gì | Công nghệ | Kết quả quan sát được |
|---|---|---|---|
| **1. Frontend** | Danh sách, tìm kiếm, chi tiết, giỏ hàng, thanh toán | Next.js 16, React 19, TypeScript, Tailwind v4, Vitest, OpenNext | `https://shop-web.<subdomain>.workers.dev` + CI/CD |
| **2. Backend** | API sản phẩm, đơn hàng (transaction, tồn kho), admin | NestJS 12 chạy **bên trong** Worker, Cloudflare D1 (SQLite) | Đơn hàng thật lưu trong D1; smoke test sau deploy |
| **3. Domain & bảo mật** | Tên miền riêng, cache, firewall, chống bot | Workers Cache, WAF, Rate limiting, Bot Fight Mode, Turnstile, CSP/HSTS | `https://shop.<domain>` chịu được spam và bot |

Mỗi issue là một bài lab **guided_complete**: lệnh chạy chính xác, **toàn bộ nội dung file** kèm comment tiếng Việt, kết quả mong đợi, cách sửa lỗi, và một bài tập tự làm.

## Lộ trình (26 issue · ~115 giờ · ~6 tuần với 20 giờ/tuần)

```text
M0 Khởi động   FND-001 → ENV-001                                              (8 h)
M1 Giai đoạn 1 WEB-001 → 002 → 003 → 004 → 005 → 006 → 007 → 008 → 009        (36 h)
M2 Giai đoạn 2 API-001 → 002 → 003 → 004 → 005 → 006 → 007 → 008              (41 h)
M3 Giai đoạn 3 CF-001 → 002 → 003 → 004 → 005 → 006                           (24 h)
M4 Tốt nghiệp  CAP-001                                                         (6 h)
```

| ID | Bài | Giờ |
|---|---|---|
| [FND-001](issues/FND-001.md) | Nền tảng & thuật ngữ trước khi code | 4 |
| [ENV-001](issues/ENV-001.md) | Chuẩn bị môi trường & smoke test Worker đầu tiên | 4 |
| [WEB-001](issues/WEB-001.md) | Khởi tạo Next.js 16 + OpenNext, deploy lần đầu | 4 |
| [WEB-002](issues/WEB-002.md) | Layout, font tiếng Việt, theme Tailwind v4 | 4 |
| [WEB-003](issues/WEB-003.md) | Dữ liệu sản phẩm, TypeScript types, trang danh sách | 4 |
| [WEB-004](issues/WEB-004.md) | Trang chi tiết: route động, SEO, 404 | 3 |
| [WEB-005](issues/WEB-005.md) | Giỏ hàng: useReducer, Context, localStorage | 5 |
| [WEB-006](issues/WEB-006.md) | Trang giỏ hàng, form thanh toán, trang cảm ơn | 5 |
| [WEB-007](issues/WEB-007.md) | Tìm kiếm không dấu & lọc bằng URL | 3 |
| [WEB-008](issues/WEB-008.md) | Unit test Vitest, test component, error boundary | 4 |
| [WEB-009](issues/WEB-009.md) | CI/CD GitHub Actions, deploy production | 4 |
| [API-001](issues/API-001.md) | NestJS chạy trong Worker (spike đạt/không đạt) | 6 |
| [API-002](issues/API-002.md) | D1: schema, migration, seed, DI | 4 |
| [API-003](issues/API-003.md) | Module Products: Controller/Service/Repository, DTO | 5 |
| [API-004](issues/API-004.md) | Đặt hàng: tính tiền server, transaction, tồn kho | 6 |
| [API-005](issues/API-005.md) | Admin: Guard, secret, cập nhật sản phẩm | 5 |
| [API-006](issues/API-006.md) | Unit test với test double, smoke test | 4 |
| [API-007](issues/API-007.md) | Nối web với API: Service Binding, đặt hàng thật | 6 |
| [API-008](issues/API-008.md) | CI/CD API, log, rollback, chốt ADR-0002 | 5 |
| [CF-001](issues/CF-001.md) | Tên miền, Custom Domains, SSL/TLS | 4 |
| [CF-002](issues/CF-002.md) | Workers Cache, Cache-Control, Cache-Tag, purge | 5 |
| [CF-003](issues/CF-003.md) | WAF custom rules | 3 |
| [CF-004](issues/CF-004.md) | Rate limiting chống spam | 2 |
| [CF-005](issues/CF-005.md) | Turnstile + Bot Fight Mode | 6 |
| [CF-006](issues/CF-006.md) | CSP, HSTS, rà soát bảo mật | 4 |
| [CAP-001](issues/CAP-001.md) | Nghiệm thu, diễn tập sự cố, portfolio | 6 |

## Bắt đầu

1. Đọc [`docs/glossary.md`](docs/glossary.md) (tra cứu khi gặp từ lạ) và [`docs/architecture.md`](docs/architecture.md).
2. Làm **FND-001** → **ENV-001** theo đúng thứ tự; mỗi issue liệt kê `Phụ thuộc`.
3. Tạo repo **riêng của bạn** tên `shop-mini` (ENV-001) và commit sau mỗi issue. Repo khoá học này chỉ để đọc.
4. Ghi nhật ký theo mẫu [`docs/learning-journal.md`](docs/learning-journal.md).

## Chi phí

Toàn bộ dùng **Workers Free + Cloudflare Free**. Khoản tiền **duy nhất** là tên miền ở Giai đoạn 3 (khoảng 10,44–10,46 USD/năm cho .com tại Cloudflare Registrar), và có phương án bỏ qua. Xem [ADR-0005](docs/adr/0005-free-plan-guardrails.md).

## Kiểm chứng: cái gì đã chạy thật, cái gì chưa

Toàn bộ code trong các issue được lấy từ một bản tham chiếu **đã chạy thật**, rồi được **chạy lại từ đầu trong thư mục mới** theo đúng nội dung issue đã xuất bản (Ubuntu 24.04, Node 24.22.3, npm 11.19.1, Wrangler 4.173.1). Kết quả: [`evidence/verification.json`](evidence/verification.json) và log trong `evidence/logs/`.

| Trạng thái | Nghĩa | Issue |
|---|---|---|
| `verified` | Mọi bước bắt buộc chạy thật thành công trên máy local | WEB-002…008, API-003, API-004, API-006 |
| `draft/unverified` (phần local đã chạy) | Phần code/local đã chạy thật; phần deploy/dashboard cần tài khoản Cloudflare/GitHub/domain của **bạn** | ENV-001, WEB-001, WEB-009, API-001, 002, 005, 007, 008, CF-002, CF-004, CF-005, CF-006 |
| `draft/unverified` | Thao tác dashboard/domain, chưa chạy | CF-001, CF-003, CAP-001 |
| `reviewed` | Bài lý thuyết | FND-001 |

**Những điều đã kiểm chứng đáng chú ý:**

- NestJS 12 chạy được trong workerd qua `httpServerHandler`, bundle khoảng 684 KiB gzip.
- Next.js khoảng 0,99 MB gzip, dưới giới hạn 3 MB của gói Free.
- Web gọi API qua Service Binding được ở cả `next dev` lẫn `npm run preview`.
- Turnstile được kiểm tra thật với khoá test chính thức của Cloudflare.
- Luồng đặt hàng chạy trên Chromium headless với CSP bật, không có lỗi console.

**Chưa kiểm chứng:**

- CPU time thật trên gói Free (rủi ro chính, xem [ADR-0002](docs/adr/0002-nestjs-on-workers.md)).
- Workers Cache HIT trên production.
- Toàn bộ quy tắc WAF, rate limit và Bot Fight Mode.

## Cấu trúc repo khoá học

```text
README.md            ← bạn đang đọc
issues/              ← 26 bài lab (cũng được đăng thành GitHub Issues)
docs/                ← glossary, environment, architecture, requirements, runbook, ADR
pla/                 ← project-spec.yaml, roadmap.json (DAG phụ thuộc), publication-state.json
evidence/            ← kết quả chạy lại (verification.json, logs, ảnh E2E)
```

## Tài liệu chính thức đã tham khảo (truy cập 16/12/2026)

- OpenNext Cloudflare: https://opennext.js.org/cloudflare
- Workers limits: https://developers.cloudflare.com/workers/platform/limits/
- NestJS on Cloudflare Workers (FAQ): https://docs.nestjs.com/faq/cloudflare-workers
- Node.js HTTP trong Workers: https://developers.cloudflare.com/workers/runtime-apis/nodejs/http/
- Workers Cache: https://developers.cloudflare.com/workers/cache/
- WAF custom rules / Rate limiting rules: https://developers.cloudflare.com/waf/
- Turnstile testing: https://developers.cloudflare.com/turnstile/troubleshooting/testing/
- Workers Custom Domains: https://developers.cloudflare.com/workers/configuration/routing/custom-domains/
- Next.js 16 docs đi kèm package: `node_modules/next/dist/docs/`
