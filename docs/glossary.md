# Bảng thuật ngữ (Glossary)

Tra cứu khi gặp từ lạ trong các issue. Mỗi từ viết tắt có **tên tiếng Anh đầy đủ**, nghĩa tiếng Việt, giải thích ngắn và ví dụ trong dự án Shop Mini.

> Quy ước trong các issue: lần đầu một từ viết tắt xuất hiện sẽ được viết dạng `SSR (Server-Side Rendering — kết xuất phía máy chủ)` và có link về trang này.

## 1. Web cơ bản

| Viết tắt / Thuật ngữ | Tên đầy đủ (EN) | Nghĩa tiếng Việt | Giải thích & ví dụ |
|---|---|---|---|
| HTML | HyperText Markup Language | Ngôn ngữ đánh dấu siêu văn bản | Khung nội dung của trang: `<h1>`, `<p>`, `<a>`. |
| CSS | Cascading Style Sheets | Bảng định kiểu xếp tầng | Quy định màu sắc, bố cục. Dự án dùng Tailwind CSS (viết class như `p-4`, `text-brand`). |
| JS | JavaScript | — | Ngôn ngữ lập trình chạy trong trình duyệt và trên server (Node.js, Workers). |
| TS | TypeScript | — | JavaScript + kiểu dữ liệu. `price: number` giúp phát hiện lỗi khi build thay vì khi khách dùng. |
| JSX / TSX | JavaScript XML / TypeScript XML | — | Cú pháp viết "HTML trong JS" của React: `return <h1>{product.name}</h1>`. |
| DOM | Document Object Model | Mô hình đối tượng tài liệu | Cây phần tử của trang mà JS có thể đọc/sửa. React cập nhật DOM giúp bạn. |
| HTTP / HTTPS | HyperText Transfer Protocol (Secure) | Giao thức truyền siêu văn bản (bảo mật) | Cách trình duyệt và server nói chuyện. HTTPS = HTTP được mã hoá bằng TLS. |
| URL | Uniform Resource Locator | Địa chỉ tài nguyên | `https://shop.example.com/products?q=but` gồm scheme, host, path, query string. |
| Query string | — | Chuỗi truy vấn | Phần sau dấu `?` trong URL: `q=but&category=but`. Next.js gọi là `searchParams`. |
| Status code | HTTP status code | Mã trạng thái HTTP | 200 OK, 201 Created, 400 dữ liệu sai, 401 chưa xác thực, 403 bị cấm, 404 không có, 409 xung đột, 429 quá nhiều request, 500 lỗi server. |
| JSON | JavaScript Object Notation | Ký pháp đối tượng JavaScript | Định dạng dữ liệu API trả về: `{"code":"ORD-1A2B3C4D","total":130000}`. |
| API | Application Programming Interface | Giao diện lập trình ứng dụng | "Cửa" để chương trình khác gọi vào. Backend Shop Mini có `GET /api/products`. |
| REST | Representational State Transfer | Chuyển giao trạng thái biểu diễn | Phong cách thiết kế API theo tài nguyên + động từ HTTP: `GET /products`, `POST /orders`. |
| Origin | — | Nguồn gốc | Bộ ba scheme + host + port. `http://localhost:3000` và `http://localhost:8787` là 2 origin khác nhau. |
| CORS | Cross-Origin Resource Sharing | Chia sẻ tài nguyên khác nguồn gốc | Cơ chế trình duyệt chỉ cho trang ở origin A gọi API ở origin B khi B đồng ý (header `Access-Control-Allow-Origin`). |
| SPA | Single-Page Application | Ứng dụng một trang | Trang tải 1 lần, chuyển trang bằng JS. Next.js kết hợp SPA với render phía server. |
| SEO | Search Engine Optimization | Tối ưu cho công cụ tìm kiếm | Có `<title>`, `<meta description>`, HTML đầy đủ nội dung để Google đọc được. |
| LCP | Largest Contentful Paint | Thời điểm vẽ nội dung lớn nhất | Chỉ số tốc độ (Core Web Vitals). Ảnh sản phẩm chính dùng `priority` để LCP tốt hơn. |
| CLS | Cumulative Layout Shift | Tổng độ xê dịch bố cục | Trang "nhảy" khi ảnh tải xong. Khai báo `width/height` cho ảnh để tránh. |
| UI / UX | User Interface / User Experience | Giao diện / Trải nghiệm người dùng | — |
| E2E | End-to-End | Đầu-cuối | Kiểm thử cả luồng như người thật: mở trang → thêm giỏ → đặt hàng. |

## 2. React & Next.js

| Thuật ngữ | Tên đầy đủ (EN) | Nghĩa tiếng Việt | Giải thích & ví dụ |
|---|---|---|---|
| Component | — | Thành phần | Hàm trả về giao diện: `function ProductCard({ product }) { ... }`. |
| Props | Properties | Thuộc tính | Dữ liệu cha truyền cho con: `<ProductCard product={p} />`. |
| State | — | Trạng thái | Dữ liệu thay đổi theo thời gian trong component (`useState`, `useReducer`). |
| Hook | — | "Móc" | Hàm đặc biệt bắt đầu bằng `use`: `useState`, `useEffect`, `useContext`. Chỉ gọi ở top-level của component. |
| Reducer | — | Bộ rút gọn | Hàm `(state, action) => newState`. Giỏ hàng dùng `cartReducer`. |
| Context | — | Ngữ cảnh | Chia sẻ state cho cả cây component mà không phải truyền props qua từng tầng (`CartProvider`). |
| Immutability | — | Tính bất biến | Không sửa object cũ mà tạo object mới (`{ ...item, quantity }`), để React biết có thay đổi. |
| RSC | React Server Components | Component chạy phía server | Mặc định trong App Router: render ở server, không gửi JS của nó xuống trình duyệt. |
| Client Component | — | Component phía client | File có dòng `"use client"`: chạy được `onClick`, `useState`, `localStorage`. |
| Hydration | — | "Bơm nước"/kích hoạt | Trình duyệt gắn sự kiện JS vào HTML server đã render sẵn. |
| App Router | — | Bộ định tuyến App | Cách Next.js biến thư mục `src/app/products/[slug]/page.tsx` thành URL `/products/:slug`. |
| Layout | — | Bố cục | `layout.tsx` bọc nhiều trang (Header/Footer dùng chung). |
| Dynamic route | — | Route động | Thư mục `[slug]`: một file phục vụ mọi URL `/products/<bất-kỳ>`. |
| CSR | Client-Side Rendering | Kết xuất phía client | Trình duyệt tự dựng giao diện bằng JS (ví dụ trang giỏ hàng đọc `localStorage`). |
| SSR | Server-Side Rendering | Kết xuất phía máy chủ | Server dựng HTML **mỗi lần có request**. |
| SSG | Static Site Generation | Sinh trang tĩnh | HTML dựng sẵn **lúc build**, phục vụ cực nhanh. |
| ISR | Incremental Static Regeneration | Tái tạo tĩnh tăng dần | Trang tĩnh được dựng lại định kỳ. Dự án KHÔNG dùng (cần R2, xem ADR-0001). |
| PPR | Partial Prerendering | Prerender một phần | Phần tĩnh của trang (khung) gửi ngay, phần động "stream" vào sau trong `<Suspense>`. Bật mặc định khi có `cacheComponents`. |
| Cache Components | — | — | Chế độ của Next.js 16: dữ liệu mặc định là động; muốn cache thì ghi `"use cache"`. |
| Suspense | — | Tạm hoãn | `<Suspense fallback={...}>` hiển thị nội dung tạm trong khi phần bên trong đang chờ dữ liệu. |
| Streaming | — | Truyền dòng | Server gửi HTML từng phần thay vì đợi xong toàn bộ. |
| Soft 404 | — | 404 "mềm" | Trang báo "không tìm thấy" nhưng mã HTTP là 200 (vì đã stream). Next.js thêm `<meta name="robots" content="noindex">`. |

## 3. Backend: Node.js, NestJS, database

| Thuật ngữ | Tên đầy đủ (EN) | Nghĩa tiếng Việt | Giải thích & ví dụ |
|---|---|---|---|
| Node.js | — | — | Môi trường chạy JavaScript ngoài trình duyệt. Dùng để chạy công cụ build (npm, Next.js, Nest CLI). |
| npm | Node Package Manager | Trình quản lý gói của Node | `npm install`, `npm run dev`. File `package-lock.json` khoá phiên bản chính xác. |
| LTS | Long-Term Support | Hỗ trợ dài hạn | Phiên bản Node được vá lỗi lâu dài (khoá học dùng Node 24 LTS). |
| CLI | Command-Line Interface | Giao diện dòng lệnh | `wrangler`, `nest`, `git` là các CLI. |
| NestJS | — | — | Framework backend TypeScript, tổ chức code theo Module/Controller/Service. |
| Module | — | Mô-đun | Nhóm các phần liên quan: `ProductsModule` gồm controller, service, repository. |
| Controller | — | Bộ điều khiển | Nhận request HTTP, gọi service, trả response. `@Get(':slug')`. |
| Provider / Service | — | Nhà cung cấp / Dịch vụ | Class chứa nghiệp vụ, được NestJS tạo và "tiêm" vào nơi cần. |
| DI | Dependency Injection | Tiêm phụ thuộc | NestJS tự tạo `ProductsRepository` rồi đưa vào constructor của `ProductsService`. |
| Decorator | — | Bộ trang trí | Cú pháp `@Controller()`, `@Get()`: gắn thông tin cho class/hàm. |
| Decorator metadata | — | Siêu dữ liệu của decorator | Thông tin kiểu mà `tsc` sinh ra (`emitDecoratorMetadata`), NestJS dựa vào để làm DI tự động. |
| DTO | Data Transfer Object | Đối tượng truyền dữ liệu | Class mô tả dữ liệu vào, kèm luật kiểm tra: `CreateOrderDto`. |
| Pipe | — | Ống | Biến đổi/kiểm tra dữ liệu trước khi vào controller: `ValidationPipe`, `ParseIntPipe`. |
| Guard | — | Người gác cổng | Quyết định request có được đi tiếp: `AdminGuard`, `TurnstileGuard`. |
| Repository | — | Kho dữ liệu | Lớp duy nhất viết SQL cho một bảng. |
| SQL | Structured Query Language | Ngôn ngữ truy vấn có cấu trúc | `SELECT ... FROM products WHERE slug = ?`. |
| SQLite | — | — | Database nhỏ gọn lưu trong 1 file. D1 dùng SQLite bên dưới. |
| D1 | Cloudflare D1 | — | Database SQL serverless của Cloudflare (SQLite), có gói miễn phí. |
| Migration | — | Di trú schema | File SQL đánh số (`0001_init.sql`) thay đổi cấu trúc DB theo thứ tự, chạy đúng 1 lần. |
| Seed | — | Dữ liệu mồi | Dữ liệu mẫu ban đầu (`0002_seed.sql`). |
| CRUD | Create, Read, Update, Delete | Tạo, Đọc, Sửa, Xoá | 4 thao tác cơ bản với dữ liệu. |
| Transaction | — | Giao dịch | Nhiều câu SQL "cùng thành công hoặc cùng huỷ". D1 làm qua `db.batch()`. |
| Constraint | — | Ràng buộc | Luật DB tự kiểm tra: `CHECK (stock >= 0)`, `UNIQUE`. |
| SQL Injection | — | Tấn công chèn SQL | Kẻ xấu nhét SQL vào input. Chống bằng `prepare(...).bind(...)` (tham số `?`). |
| ORM | Object-Relational Mapping | Ánh xạ đối tượng–quan hệ | Thư viện như Prisma/Drizzle. Dự án dùng SQL thuần để bạn hiểu rõ (có bài tập mở rộng). |
| Pagination | — | Phân trang | `page`, `limit`, `offset` để không trả toàn bộ dữ liệu một lúc. |
| Unit test | — | Kiểm thử đơn vị | Test 1 hàm/class riêng lẻ (Vitest). |
| Smoke test | — | Kiểm thử "khói" | Gọi nhanh các endpoint chính để biết hệ thống còn sống (`npm run smoke`). |
| Mock / Test double | — | Đối tượng giả | Thay database/mạng bằng bản giả khi test. |

## 4. Cloudflare

| Thuật ngữ | Tên đầy đủ (EN) | Nghĩa tiếng Việt | Giải thích & ví dụ |
|---|---|---|---|
| Worker | Cloudflare Workers | — | Code serverless chạy trên mạng lưới hơn 300 thành phố của Cloudflare. Cả `shop-web` và `shop-api` đều là Worker. |
| workerd | — | — | Runtime mã nguồn mở của Workers. `wrangler dev` chạy workerd trên máy bạn. |
| Isolate | V8 isolate | Vùng cô lập V8 | "Hộp" chạy Worker, khởi động trong mili-giây. Mỗi isolate mới phải chạy lại code khởi tạo (NestJS bootstrap). |
| Edge | — | Biên mạng | Máy chủ gần người dùng nhất. |
| Serverless | — | Không máy chủ (tự quản lý) | Bạn không thuê/cài server; trả theo request. |
| Wrangler | — | — | CLI chính thức để chạy, deploy, quản lý Workers/D1. Cấu hình ở `wrangler.jsonc`. |
| OpenNext | — | — | Adapter biến output của `next build` thành Worker (`@opennextjs/cloudflare`). |
| Binding | — | Liên kết | Cách Worker truy cập tài nguyên: `env.DB` (D1), `env.API` (Worker khác), `env.ASSETS`. |
| Service Binding | — | Liên kết dịch vụ | Worker gọi Worker khác qua mạng nội bộ Cloudflare, không đi ra Internet: `env.API.fetch(...)`. |
| Static Assets | Workers Static Assets | Tài nguyên tĩnh | File JS/CSS/ảnh phục vụ thẳng, miễn phí, không chạy code Worker. |
| Compatibility date | — | Ngày tương thích | "Đóng băng" hành vi runtime theo một ngày để code không bị đổi bất ngờ. |
| `nodejs_compat` | — | Cờ tương thích Node.js | Cho phép dùng API Node (`node:http`, `Buffer`...) trong Worker. |
| CPU time | — | Thời gian CPU | Thời gian CPU thật sự tính toán (không tính chờ mạng/DB). Gói Free: **10 ms/request**. |
| Startup time | — | Thời gian khởi động | Thời gian chạy code top-level khi tạo isolate. Giới hạn **1 giây**. |
| Error 1102 | — | — | "Worker exceeded resource limits": vượt CPU/bộ nhớ. |
| Workers Logs | — | Nhật ký Workers | Log trên dashboard (bật bằng `observability.enabled`). `wrangler tail` xem log realtime. |
| Secret | — | Bí mật | Biến môi trường được mã hoá: `wrangler secret put ADMIN_TOKEN`. Không ghi vào code. |
| `.dev.vars` | — | — | File secret khi chạy local. Luôn nằm trong `.gitignore`. |
| Zone | — | Vùng | Một domain đã thêm vào Cloudflare (ví dụ `example.com`), nơi bật WAF, cache, DNS. |
| DNS | Domain Name System | Hệ thống tên miền | "Danh bạ" đổi `shop.example.com` thành địa chỉ IP. |
| Nameserver | — | Máy chủ tên | Máy chủ trả lời DNS cho domain. Chuyển nameserver về Cloudflare để Cloudflare quản lý domain. |
| Custom Domain | Workers Custom Domains | Tên miền riêng cho Worker | Gắn `shop.example.com` thẳng vào Worker, Cloudflare tự tạo DNS + chứng chỉ. |
| CDN | Content Delivery Network | Mạng phân phối nội dung | Lưu bản sao nội dung ở nhiều nơi để tải nhanh. |
| Cache | — | Bộ nhớ đệm | Lưu response để lần sau trả nhanh mà không phải tính lại. |
| TTL | Time To Live | Thời gian sống | Bao lâu bản cache còn "tươi": `max-age=60` = 60 giây. |
| Workers Cache | — | Cache của Worker | Cache đặt **trước** Worker; HIT thì Worker không chạy (không tốn CPU). Bật bằng `"cache": { "enabled": true }`. |
| Cache-Tag / Purge | — | Nhãn cache / Xoá cache | Gắn nhãn `products` vào response, sau đó `cache.purge({ tags: ["products"] })` xoá hàng loạt. |
| `cf-cache-status` | — | — | Header cho biết `HIT`, `MISS`, `EXPIRED`, `BYPASS`... |
| TLS / SSL | Transport Layer Security / Secure Sockets Layer | Bảo mật tầng truyền tải | Mã hoá HTTPS. SSL là tên cũ; chế độ nên dùng: **Full (strict)**. |
| HSTS | HTTP Strict Transport Security | Bắt buộc HTTPS nghiêm ngặt | Header bảo trình duyệt chỉ dùng HTTPS với domain trong một thời gian. Bật sai rất khó gỡ. |
| WAF | Web Application Firewall | Tường lửa ứng dụng web | Lọc request theo luật trước khi tới Worker. Gói Free có custom rules và Free Managed Ruleset. |
| Custom rule | WAF custom rule | Luật tuỳ chỉnh | Biểu thức như `http.request.uri.path contains "/api/admin"` + hành động Block/Managed Challenge. |
| Rate limiting | — | Giới hạn tần suất | Chặn IP gửi quá N request/khoảng thời gian. Gói Free: 1 rule, chu kỳ 10 giây. |
| DDoS | Distributed Denial of Service | Tấn công từ chối dịch vụ phân tán | Làm sập dịch vụ bằng lượng request khổng lồ. Cloudflare chống tự động cho mọi gói. |
| Bot Fight Mode | — | Chế độ chống bot | Tuỳ chọn gói Free: thách thức (challenge) các bot đã biết trên toàn domain. |
| Turnstile | Cloudflare Turnstile | — | "CAPTCHA không hình" miễn phí. Trình duyệt nhận token, server kiểm tra token qua API `siteverify`. |
| Managed Challenge | — | Thử thách được quản lý | Cloudflare tự chọn cách kiểm tra người thật (thường vô hình). |

## 5. Bảo mật & vận hành

| Viết tắt | Tên đầy đủ (EN) | Nghĩa tiếng Việt | Giải thích & ví dụ |
|---|---|---|---|
| XSS | Cross-Site Scripting | Tấn công chèn script chéo trang | Kẻ xấu chèn `<script>` vào trang. React tự escape chuỗi; CSP là lớp phòng thủ thứ hai. |
| CSP | Content Security Policy | Chính sách bảo mật nội dung | Header liệt kê nguồn được tải script/ảnh/iframe. |
| Clickjacking | — | Tấn công lừa nhấp | Nhúng trang của bạn vào iframe ẩn để lừa nhấp. Chặn bằng `frame-ancestors 'none'`. |
| Timing attack | — | Tấn công đo thời gian | Đoán bí mật qua thời gian server phản hồi; chống bằng so sánh thời gian không đổi (`safeEqual`). |
| Fail closed | — | Lỗi thì đóng | Thiếu cấu hình bảo mật thì **chặn** thay vì cho qua. |
| CI | Continuous Integration | Tích hợp liên tục | Mỗi lần push, máy chủ tự chạy lint/test/build (GitHub Actions). |
| CD | Continuous Delivery / Continuous Deployment | Chuyển giao liên tục / Triển khai liên tục | *Delivery*: code luôn sẵn sàng để deploy, bấm là chạy. *Deployment*: tự deploy khi test xanh. Khoá học dùng **Continuous Deployment** (push vào `main` → tự deploy). |
| PR | Pull Request | Yêu cầu hợp nhất | Đề xuất gộp nhánh trên GitHub, nơi CI chạy và người khác review. |
| Rollback | — | Quay lui | Trở lại phiên bản trước khi bản mới lỗi: `wrangler rollback`. |
| Runbook | — | Sổ tay vận hành | Hướng dẫn xử lý sự cố từng bước (`docs/runbook.md`). |
| ADR | Architecture Decision Record | Bản ghi quyết định kiến trúc | Ghi lại *vì sao* chọn công nghệ (thư mục `docs/adr/`). |
| MVP | Minimum Viable Product | Sản phẩm khả dụng tối thiểu | Phiên bản nhỏ nhất vẫn dùng được thật. |
| OS | Operating System | Hệ điều hành | Windows, macOS, Linux. |
| WSL | Windows Subsystem for Linux | Hệ thống con Linux trên Windows | Khuyến nghị cho người dùng Windows (OpenNext không đảm bảo chạy đủ trên Windows thuần). |
| IDE | Integrated Development Environment | Môi trường phát triển tích hợp | VS Code. |
| VND | Vietnamese Đồng | Đồng Việt Nam | Lưu giá dạng số nguyên (65000), không dùng số thực. |
