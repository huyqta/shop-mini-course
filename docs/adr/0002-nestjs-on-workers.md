# ADR-0002: Chạy NestJS trực tiếp trên Cloudflare Workers (gói Free)

- **Trạng thái:** Chấp nhận có điều kiện. Cần xác nhận bằng số đo thật ở API-008.
- **Bối cảnh:** Người dùng yêu cầu backend NestJS deploy lên Worker. Tài liệu NestJS ghi rõ Nest **không hỗ trợ chính thức** Workers. Gói Free giới hạn 10 ms CPU/request và 1 giây khởi động.

## Cách làm (đã chạy thử với workerd local)

1. `nest build` (tsc) sinh JavaScript **có decorator metadata**, nên không phải thêm `@Inject()` cho mọi constructor như khi để esbuild biên dịch TypeScript.
2. Wrangler đóng gói `dist/worker.js`. Ba gói tuỳ chọn của Nest (`@nestjs/microservices`, `@nestjs/websockets`) được `alias` sang module rỗng.
3. `worker.ts` gọi `NestFactory.create()` + `app.listen(3000)` ở **top-level**, rồi `export default httpServerHandler({ port: 3000 })` từ `cloudflare:node`. Việc khởi động Nest diễn ra khi tạo isolate (thuộc giới hạn startup 1 giây), không lặp lại ở mỗi request.
4. Bundle đo được: ≈ 700 KB gzip (giới hạn 3 MB).

## Rủi ro & tiêu chí đạt/không đạt (đo ở API-008 sau khi deploy)

| Tiêu chí | Cách đo | Đạt khi |
|---|---|---|
| Startup | Dòng `Worker Startup Time` khi `wrangler deploy` | < 1000 ms |
| CPU mỗi request | Workers Logs → trường `cpuTime` (hoặc Metrics → CPU time p99) | Phần lớn request < 10 ms, không có lỗi 1102 trong 100 request thử |
| Lỗi | Metrics → Errors | 0 lỗi `exceededCpu` |

## Nếu không đạt

1. Giảm việc ở request: tắt log `'log'` (chỉ giữ `error`, `warn`), bật Workers Cache cho GET (CF-002, cache HIT không tốn CPU).
2. Nâng lên **Workers Paid ($5/tháng)**: CPU mặc định 30 giây/request (chỉ làm khi bạn đồng ý tự chi trả).
3. Chuyển sang framework viết riêng cho Workers (Hono) và giữ NestJS cho môi trường Node. Đây là khuyến nghị của chính tài liệu NestJS.

Nguồn: [NestJS FAQ: Cloudflare Workers](https://docs.nestjs.com/faq/cloudflare-workers), [Workers limits](https://developers.cloudflare.com/workers/platform/limits/), [Node.js HTTP trong Workers](https://developers.cloudflare.com/workers/runtime-apis/nodejs/http/).
