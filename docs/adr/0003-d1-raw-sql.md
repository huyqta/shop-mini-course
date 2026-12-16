# ADR-0003: Cloudflare D1 với SQL thuần (không ORM)

- **Trạng thái:** Chấp nhận — 16/12/2026

## Quyết định

- Database: **D1** (SQLite serverless, có gói Free). Khi chạy local, Wrangler dùng một file SQLite trong `.wrangler/state`, nên "SQLite local / D1 production" là cùng một engine.
- Truy cập bằng `db.prepare(sql).bind(...)`: tham số luôn đi qua `?` để chống SQL Injection.
- Dùng ràng buộc của DB (`CHECK (stock >= 0)`, `UNIQUE (slug)`) làm lớp bảo vệ cuối, và `db.batch()` cho transaction.
- Không dùng ORM (Prisma/Drizzle) để người học hiểu rõ SQL và để bundle nhỏ. Bài tập mở rộng có thể thử Drizzle.

## Hệ quả

- Viết tay interface `D1Database` tối giản (`src/database/d1.types.ts`) để dễ làm bản giả khi test.
- Migration quản lý bằng `wrangler d1 migrations` (bảng `d1_migrations` ghi lại migration đã chạy).
