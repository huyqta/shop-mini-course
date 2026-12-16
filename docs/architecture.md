# Kiến trúc Shop Mini

## Bức tranh tổng thể (sau Giai đoạn 3)

```text
                    Internet (khách hàng, bot, kẻ tấn công)
                                   │
                 ┌─────────────────▼──────────────────┐
                 │  Cloudflare (zone example.com)     │
                 │  DNS · TLS · DDoS · WAF            │
                 │  Rate limiting · Bot Fight Mode    │
                 └──────┬──────────────────────┬──────┘
        shop.example.com│                      │api.example.com
                 ┌──────▼───────┐       ┌──────▼──────────────┐
  HTML/RSC ◄─────│  shop-web    │       │  Workers Cache      │◄── GET /api/products (HIT: không chạy Worker)
                 │  (Worker)    │       └──────┬──────────────┘
                 │  Next.js 16  │ Service      │
                 │  + OpenNext  │ Binding ┌────▼──────────────┐
                 │              ├────────►│  shop-api (Worker)│
                 │  Static      │ env.API │  NestJS 12        │──► Turnstile siteverify
                 │  Assets      │         │  (Express trong   │
                 └──────────────┘         │   httpServerHandler)
       Trình duyệt ── POST /api/orders ──►│                   │
       (CORS + header X-Turnstile-Token)  └────┬──────────────┘
                                               │ env.DB
                                          ┌────▼─────┐
                                          │ D1       │ (SQLite)
                                          └──────────┘
```

## Luồng dữ liệu chính

1. **Xem sản phẩm:** Trình duyệt → `shop-web` (Server Component) → `env.API.fetch()` (Service Binding, nội bộ) → `shop-api` → D1. Kết quả `GET /api/products` có `Cache-Control: public, max-age=60` và `Cache-Tag: products`, nên Workers Cache trả luôn ở lần sau.
2. **Giỏ hàng:** chỉ ở trình duyệt (`localStorage`), không gọi server.
3. **Đặt hàng:** Trình duyệt (Client Component) → `POST https://api.../api/orders` kèm `X-Turnstile-Token` → `TurnstileGuard` gọi `siteverify` → `ValidationPipe` kiểm tra DTO → `OrdersService` lấy giá thật từ D1 → `db.batch()` ghi đơn, trừ kho (transaction). `CHECK (stock >= 0)` chặn bán quá số lượng.
4. **Quản trị:** `curl` với `Authorization: Bearer <ADMIN_TOKEN>` → `AdminGuard` → thêm/sửa sản phẩm → purge cache tag `products`.

## Vì sao đọc sản phẩm qua Service Binding còn đặt hàng qua URL public?

| Đường đi | Lý do |
|---|---|
| Web server → API: **Service Binding** | Nhanh, không qua Internet, không bị chính WAF/Bot Fight Mode của mình chặn nhầm, không lộ thêm bề mặt tấn công. |
| Trình duyệt → API: **URL public** | Trình duyệt không thể dùng binding. Đây cũng là đường mà bot tấn công, nên đặt WAF, rate limit và Turnstile ở đây (Giai đoạn 3). |

## Cấu trúc mã nguồn

```text
web/src/
├── app/                    # App Router: mỗi thư mục là 1 route
│   ├── layout.tsx          # Header, Footer, CartProvider
│   ├── page.tsx            # /
│   ├── products/page.tsx   # /products?q=&category=
│   ├── products/[slug]/    # /products/:slug
│   ├── cart/ checkout/     # giỏ hàng, thanh toán, trang thành công
│   ├── error.tsx not-found.tsx
├── components/             # ProductCard, CartView, CheckoutForm, TurnstileWidget...
├── context/CartContext.tsx # state giỏ hàng toàn app
└── lib/                    # types, products (truy cập dữ liệu), cart (reducer), checkout (validate), api

api/src/
├── worker.ts               # entry: NestFactory + httpServerHandler
├── app.module.ts app.setup.ts
├── database/               # D1 provider + kiểu
├── products/ orders/ admin/ turnstile/ health/
└── common/text.ts
api/migrations/             # 0001_init.sql, 0002_seed.sql
```

## Các quyết định kiến trúc

Xem `docs/adr/`:

- [ADR-0001](adr/0001-nextjs-opennext.md): Next.js + OpenNext (thay vì vinext hay static export)
- [ADR-0002](adr/0002-nestjs-on-workers.md): NestJS chạy thẳng trên Worker, và tiêu chí đạt/không đạt
- [ADR-0003](adr/0003-d1-raw-sql.md): D1 + SQL thuần
- [ADR-0004](adr/0004-service-binding.md): Service Binding cho luồng server-to-server
- [ADR-0005](adr/0005-free-plan-guardrails.md): Các chốt chặn để luôn ở trong gói miễn phí
