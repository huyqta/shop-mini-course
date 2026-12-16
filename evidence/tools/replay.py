#!/usr/bin/env python3
"""Fresh-workspace replay of the published course issues (Node 24).
Extracts code blocks exactly as published in course/issues/*.md, writes them into a new
shop-mini workspace, runs the issue's commands, and records evidence JSON + logs."""
import json, os, re, signal, subprocess, sys, time, datetime, pathlib, shutil, urllib.request

COURSE = pathlib.Path("/home/claude/course")
WS = pathlib.Path("/home/claude/replay/shop-mini")
EVID = COURSE / "evidence"
LOGS = EVID / "logs"
NODE_BIN = "/opt/node24/bin"
ENV = dict(os.environ, PATH=f"{NODE_BIN}:{os.environ['PATH']}", CI="1", WRANGLER_HIDE_BANNER="true",
           NEXT_TELEMETRY_DISABLED="1", WRANGLER_SEND_METRICS="false")
results = {}
current = None

FILE_RE = re.compile(r"📄 \*\*`(web|api)/([^`]+)`\*\*\n\n```[a-z]*\n(.*?)\n```", re.S)
SCRIPTS_RE = re.compile(r"📄 \*\*`(web|api)/package.json`\*\*: phần `\"scripts\"`[^\n]*\n\n```json\n\"scripts\": (\{.*?\n\})\n```", re.S)

def issue_text(iid):
    return (COURSE / "issues" / f"{iid}.md").read_text()

def start(iid):
    global current
    current = iid
    results[iid] = {"issue_id": iid, "started_at": now(), "commands": [], "checks": []}
    (LOGS / f"{iid}.log").write_text(f"# Replay log {iid} — {now()}\n")

def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

def log(text):
    with open(LOGS / f"{current}.log", "a") as f:
        f.write(text + "\n")

def sh(cmd, cwd, timeout=900, check=True, env=None):
    t = time.time()
    p = subprocess.run(cmd, shell=True, cwd=cwd, env=env or ENV, capture_output=True, text=True, timeout=timeout)
    out = (p.stdout + p.stderr)
    log(f"\n$ (cd {cwd} && {cmd})  # exit={p.returncode} {time.time()-t:.1f}s\n{out[-6000:]}")
    results[current]["commands"].append({"cwd": str(cwd).replace(str(WS), "shop-mini"), "command": cmd, "exit_code": p.returncode})
    if check and p.returncode != 0:
        fail(f"command failed: {cmd}")
    return out

def expect(name, cond, detail=""):
    results[current]["checks"].append({"criterion": name, "result": "pass" if cond else "fail", "detail": str(detail)[:300]})
    log(f"CHECK {'PASS' if cond else 'FAIL'}: {name} {detail}")
    if not cond:
        fail(name)

def fail(msg):
    results[current]["status"] = "failed"
    results[current]["error"] = msg
    save()
    print(f"❌ {current}: {msg}")
    stop_all()
    sys.exit(1)

def done():
    results[current]["status"] = "verified-local"
    results[current]["finished_at"] = now()
    save()
    print(f"✅ {current}")

def save():
    (EVID / "replay-results.json").write_text(json.dumps(results, indent=2, ensure_ascii=False))

def write_files(iid, repo=None):
    text = issue_text(iid)
    n = 0
    for r, path, content in FILE_RE.findall(text):
        if repo and r != repo:
            continue
        dest = WS / r / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content + "\n")
        n += 1
        log(f"wrote {r}/{path} ({len(content)} chars)")
    for r, block in SCRIPTS_RE.findall(text):
        if repo and r != repo:
            continue
        pj = WS / r / "package.json"
        data = json.loads(pj.read_text())
        data["scripts"] = json.loads(block)
        pj.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        log(f"merged scripts into {r}/package.json")
    return n

def append(path, text):
    with open(path, "a") as f:
        f.write(text)

procs = []
def bg(cmd, cwd, ready, timeout=240, env=None):
    sp = LOGS / f"{current}.server.log"
    offset = sp.stat().st_size if sp.exists() else 0
    logf = open(sp, "a")
    p = subprocess.Popen(cmd, shell=True, cwd=cwd, env=env or ENV, stdout=logf, stderr=subprocess.STDOUT, preexec_fn=os.setsid)
    procs.append(p)
    t = time.time()
    while time.time() - t < timeout:
        txt = (LOGS / f"{current}.server.log").read_bytes()[offset:].decode(errors="ignore")
        if ready in txt:
            time.sleep(2)
            return p
        if p.poll() is not None:
            fail(f"server exited: {cmd}")
        time.sleep(1)
    fail(f"server not ready: {cmd}")

def stop(p):
    try:
        os.killpg(os.getpgid(p.pid), signal.SIGTERM)
    except Exception:
        pass
    time.sleep(2)

def stop_all():
    for p in procs:
        stop(p)
    subprocess.run("pkill -f workerd; pkill -f 'wrangler dev'; pkill -f 'next dev'; pkill -f 'next start'", shell=True)

def http(url, method="GET", data=None, headers=None):
    req = urllib.request.Request(url, method=method, data=data.encode() if data else None, headers=headers or {})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, r.read().decode(), dict(r.headers)
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode(), dict(e.headers)

WEB, API = WS / "web", WS / "api"
STEPS = sys.argv[1:]  # optional subset

def want(i):
    return not STEPS or i in STEPS

# ---------------------------------------------------------------- setup
if not STEPS:
    if WS.parent.exists():
        shutil.rmtree(WS.parent)
    WS.mkdir(parents=True)
    LOGS.mkdir(parents=True, exist_ok=True)
    subprocess.run("git init -q && mkdir -p notes && echo '# notes' > notes/README.md", shell=True, cwd=WS, check=True)
LOGS.mkdir(parents=True, exist_ok=True)
if (EVID / "replay-results.json").exists() and STEPS:
    results.update(json.loads((EVID / "replay-results.json").read_text()))

try:
    if want("ENV-001"):
        start("ENV-001")
        hw = WS.parent / "hello-worker"; hw.mkdir(exist_ok=True)
        t = issue_text("ENV-001")
        js = re.search(r"Tạo file `index.js`:\n```js\n(.*?)\n```", t, re.S).group(1)
        jc = re.search(r"Tạo file `wrangler.jsonc`:\n```jsonc\n(.*?)\n```", t, re.S).group(1)
        (hw / "index.js").write_text(js + "\n"); (hw / "wrangler.jsonc").write_text(jc + "\n")
        sh("node -v && npm -v && git --version", hw)
        p = bg("npx -y wrangler@4.173.1 dev --port 8787", hw, "Ready on")
        s, body, _ = http("http://localhost:8787/kiem-tra")
        expect("hello worker responds", s == 200 and "Xin chào từ Cloudflare Workers! Bạn vừa gọi /kiem-tra" in body, body)
        stop(p); done()

    if want("WEB-001"):
        start("WEB-001")
        cmd = re.search(r"(npx create-next-app@16\.5\.2 web [^\n]+)", issue_text("WEB-001")).group(1)
        sh(cmd, WS, timeout=1200)
        sh("npm install @opennextjs/cloudflare@1.21.0", WEB)
        sh("npm install -D wrangler@4.173.1", WEB)
        sh("rm -f public/*.svg", WEB)
        write_files("WEB-001")
        sh("cp .dev.vars.example .dev.vars", WEB)
        append(WEB / ".gitignore", "\n# OpenNext\n.open-next\n\n# wrangler files\n.wrangler\n.dev.vars*\n!.dev.vars.example\n")
        sh("npm run lint", WEB); sh("npm run build", WEB, timeout=900)
        p = bg("npm run preview", WEB, "Ready on", timeout=600)
        s, body, _ = http("http://localhost:8787/")
        expect("preview serves home", s == 200 and "Xin chào, Shop Mini!" in body, s)
        stop(p)
        out = sh("npx wrangler deploy --dry-run --outdir .wrangler/dry-run", WEB)
        m = re.search(r"gzip:\s*([\d.]+)\s*KiB", out)
        expect("gzip under 3 MiB", m and float(m.group(1)) < 3072, m.group(0) if m else out[-300:])
        sh("git add -A && git status --porcelain | grep -E '\\.dev\\.vars$|\\.open-next|node_modules' && exit 1 || exit 0", WS)
        done()

    for iid in ["WEB-002", "WEB-003", "WEB-004", "WEB-005", "WEB-006"]:
        if not want(iid): continue
        start(iid)
        if iid == "WEB-003":
            sh("mkdir -p src/lib scripts src/app/products", WEB)
        write_files(iid)
        if iid == "WEB-003":
            out = sh("node scripts/make-product-images.mjs && ls public/products | wc -l", WEB)
            expect("8 images generated", out.strip().endswith("8"), out[-50:])
        sh("npm run lint", WEB)
        out = sh("npm run build", WEB, timeout=900)
        if iid == "WEB-002":
            expect("home static", "○ /" in out, "")
        if iid == "WEB-003":
            expect("/products static", "○ /products" in out, "")
        if iid == "WEB-004":
            expect("8 product pages prerendered", "○ /products/so-tay-a5-kraft" in out and "[+6 more paths]" in out, "")
            p = bg("npx next start -p 3005", WEB, "Ready")
            s1, _, _ = http("http://localhost:3005/products/but-gel-0-5")
            s2, b2, _ = http("http://localhost:3005/products/khong-ton-tai")
            expect("detail 200 / unknown soft-404 with noindex", s1 == 200 and s2 == 200 and "noindex" in b2, (s1, s2))
            stop(p)
        if iid == "WEB-006":
            expect("routes", "○ /cart" in out and "○ /checkout" in out and "◐ /checkout/success" in out, "")
        done()

    if want("WEB-007"):
        start("WEB-007")
        write_files("WEB-007")
        sh("npm run lint", WEB); out = sh("npm run build", WEB, timeout=900)
        expect("/products is PPR", "◐ /products" in out, "")
        p = bg("npm run preview", WEB, "Ready on", timeout=600)
        s, body, _ = http("http://localhost:8787/products?q=so%20tay")
        expect("accent-insensitive search", s == 200 and "Sổ tay A5 bìa Kraft" in body and "Sổ lò xo B5\"" not in body, s)
        stop(p); done()

    if want("WEB-008"):
        start("WEB-008")
        cmd = re.search(r"```bash\n(npm install -D @types/node@24.*?)\n```", issue_text("WEB-008"), re.S).group(1).replace("\\\n", " ")
        sh(cmd, WEB, timeout=900)
        write_files("WEB-008")
        out = sh("npm test", WEB)
        expect("13 tests pass", "Tests  13 passed (13)" in out, out[-200:])
        sh("npm run typecheck", WEB); sh("npm run lint", WEB)
        done()

    if want("WEB-009"):
        start("WEB-009")
        write_files("WEB-009")
        (WS / ".github/workflows").mkdir(parents=True, exist_ok=True)
        shutil.move(str(WEB / ".github/workflows/web.yml"), WS / ".github/workflows/web.yml")
        shutil.rmtree(WEB / ".github")
        sh("npx opennextjs-cloudflare build", WEB, timeout=900)
        out = sh("npm run check:size", WEB)
        expect("size check passes", "✅" in out, out[-200:])
        sh("python3 -c \"import yaml,sys;d=yaml.safe_load(open('.github/workflows/web.yml'));assert set(d['jobs'])=={'check','deploy'}\"", WS)
        done()

    if want("API-001"):
        start("API-001")
        sh("npx -y @nestjs/cli@12.0.15 new api --package-manager npm --skip-git --strict", WS, timeout=1200)
        sh("rm -rf .agents .claude AGENTS.md CLAUDE.md test vitest.config.e2e.ts && rm -f src/main.ts src/app.controller.ts src/app.service.ts src/app.controller.spec.ts", API)
        sh("npm uninstall @nestjs/observe @nestjs/mau supertest @types/supertest source-map-support", API, timeout=900)
        sh("npm install class-validator@0.15.1 class-transformer@0.5.1", API)
        sh("npm install -D wrangler@4.173.1", API)
        sh("mkdir -p stubs scripts src/types src/health", API)
        write_files("API-001", "api")
        sh("npm run build", API)
        p = bg("npm run dev", API, "Ready on")
        s, body, _ = http("http://localhost:8787/api/health")
        expect("health ok", s == 200 and body == '{"status":"ok"}', body)
        s, _, h = http("http://localhost:8787/api/health", "OPTIONS", headers={"Origin": "http://localhost:3000", "Access-Control-Request-Method": "POST"})
        expect("CORS allowed origin", h.get("Access-Control-Allow-Origin") == "http://localhost:3000", h)
        s, _, h = http("http://localhost:8787/api/health", "OPTIONS", headers={"Origin": "https://evil.example", "Access-Control-Request-Method": "POST"})
        expect("CORS other origin rejected", "Access-Control-Allow-Origin" not in h, h)
        stop(p)
        out = sh("npm run check:size", API)
        expect("api size ok", "✅" in out, out[-200:])
        done()

    if want("API-002"):
        start("API-002")
        sh("mkdir -p migrations src/database", API)
        write_files("API-002", "api")
        sh("npx wrangler d1 migrations apply shop-db --local", API)
        out = sh("npx wrangler d1 execute shop-db --local --command \"UPDATE products SET stock = stock - 100 WHERE id = 6\"", API, check=False)
        expect("CHECK constraint rejects negative stock", "CHECK constraint failed" in out, out[-200:])
        sh("npm run build", API)
        p = bg("npm run dev", API, "Ready on")
        s, body, _ = http("http://localhost:8787/api/health")
        expect("health counts 8 products", body == '{"status":"ok","products":8}', body)
        stop(p); done()

    def api_up():
        sh("npm run build", API)
        return bg("npm run dev", API, "Ready on")

    B = "http://localhost:8787/api"
    J = {"Content-Type": "application/json"}

    if want("API-003"):
        start("API-003"); sh("mkdir -p src/common src/products/dto", API); write_files("API-003", "api"); p = api_up()
        s, b, _ = http(f"{B}/products?limit=2"); d = json.loads(b)
        expect("list paginated", s == 200 and d["total"] == 8 and len(d["items"]) == 2, b[:120])
        s, b, _ = http(f"{B}/products?q=so%20tay"); expect("search", [i["slug"] for i in json.loads(b)["items"]] == ["so-tay-a5-kraft"], b[:120])
        s, b, _ = http(f"{B}/products?category=but&page=1&limit=2"); d = json.loads(b); expect("filter", d["total"] == 3 and len(d["items"]) == 2, b[:80])
        for q, code in [("limit=500", 400), ("category=xyz", 400), ("foo=1", 400)]:
            s, b, _ = http(f"{B}/products?{q}"); expect(f"?{q} -> {code}", s == code, b[:120])
        s, _, _ = http(f"{B}/products/but-gel-0-5"); expect("detail 200", s == 200)
        s, b, _ = http(f"{B}/products/khong-co"); expect("detail 404", s == 404, b)
        stop(p); done()

    if want("API-004"):
        start("API-004"); sh("mkdir -p src/orders/dto", API); write_files("API-004", "api"); p = api_up()
        cust = {"fullName": "Nguyễn Văn A", "phone": "0912345678", "address": "12 Lý Thường Kiệt, Hà Nội"}
        s, b, _ = http(f"{B}/orders", "POST", json.dumps({"customer": cust, "items": [{"productId": 6, "quantity": 2}, {"productId": 6, "quantity": 1}, {"productId": 4, "quantity": 1}]}), J)
        d = json.loads(b); expect("order created 201 total 602000", s == 201 and d["total"] == 602000, b)
        s, b2, _ = http(f"{B}/orders/{d['code']}"); expect("order detail", s == 200 and json.loads(b2)["items"][0]["quantity"] == 3, b2[:150])
        s, b3, _ = http(f"{B}/products/but-may-kim-loai"); expect("stock decremented 12->9", json.loads(b3)["stock"] == 9, b3[-40:])
        cases = [({"customer": {"fullName": "A", "phone": "123", "address": "x"}, "items": []}, 400),
                 ({"customer": cust, "items": [{"productId": 3, "quantity": 1}]}, 409),
                 ({"customer": cust, "items": [{"productId": 999, "quantity": 1}]}, 400),
                 ({"customer": cust, "items": [{"productId": 4, "quantity": 1, "price": 1}]}, 400)]
        for body, code in cases:
            s, b, _ = http(f"{B}/orders", "POST", json.dumps(body), J); expect(f"order case -> {code}", s == code, b[:120])
        s, _, _ = http(f"{B}/orders/ORD-NOPE"); expect("unknown order 404", s == 404)
        stop(p); done()

    if want("API-005"):
        start("API-005"); sh("mkdir -p src/admin/dto", API); write_files("API-005", "api"); sh("cp .dev.vars.example .dev.vars", API); p = api_up()
        T = {"Authorization": "Bearer dev-admin-token-change-me"}
        s, _, _ = http(f"{B}/admin/orders"); expect("no token 401", s == 401)
        s, _, _ = http(f"{B}/admin/orders", headers={"Authorization": "Bearer wrong"}); expect("wrong token 401", s == 401)
        s, _, _ = http(f"{B}/admin/orders?limit=5", headers=T); expect("admin orders 200", s == 200)
        new = json.dumps({"slug": "so-tay-a6", "name": "Sổ tay A6 mini", "description": "Nhỏ gọn bỏ túi", "price": 30000, "category": "so-tay", "image": "/products/so-tay-a5-kraft.svg", "stock": 10})
        s, _, _ = http(f"{B}/admin/products", "POST", new, {**T, **J}); expect("create 201", s == 201)
        s, _, _ = http(f"{B}/admin/products", "POST", new, {**T, **J}); expect("duplicate 409", s == 409)
        s, b, _ = http(f"{B}/admin/products/3", "PATCH", '{"stock":15,"price":119000}', {**T, **J}); expect("patch 200", s == 200 and '"stock":15' in b, b)
        s, _, _ = http(f"{B}/admin/products/abc", "PATCH", '{"stock":1}', {**T, **J}); expect("patch bad id 400", s == 400)
        s, b, _ = http(f"{B}/products?q=so%20tay%20a6"); expect("new product searchable", "so-tay-a6" in b)
        stop(p); done()

    if want("API-006"):
        start("API-006"); sh("mkdir -p test", API); write_files("API-006", "api")
        out = sh("npm test", API); expect("8 api tests", "Tests  8 passed (8)" in out, out[-200:])
        sh("npm run lint", API); sh("npm run typecheck", API)
        p = api_up(); out = sh("npm run smoke", API); expect("smoke all pass", "✅ Tất cả đều đạt" in out, out[-300:]); stop(p); done()

    if want("API-007"):
        start("API-007")
        write_files("API-007", "api")
        sh("npm install server-only", WEB)
        write_files("API-007", "web")
        append(WEB / ".gitignore", "# Cho phép commit 2 file env CHỈ chứa URL public (không có bí mật)\n!.env.development\n!.env.production\n")
        out = sh("npm test", WEB); expect("web tests 13", "Tests  13 passed (13)" in out, out[-200:])
        sh("npm run lint", WEB); sh("npm run typecheck", WEB)
        sh("rm -rf .wrangler/state && npx wrangler d1 migrations apply shop-db --local", API)
        pa = api_up()
        pw = bg("npx next dev -p 3000", WEB, "Ready")
        for attempt in range(4):  # lần biên dịch đầu tiên của next dev có thể lỗi tạm thời
            s, b, _ = http("http://localhost:3000/products/binh-giu-nhiet-500ml")
            if "Còn 30 sản phẩm" in b: break
            time.sleep(5)
        log(f"next dev attempts used: {attempt + 1}")
        expect("next dev reads API via service binding", s == 200 and "Còn 30 sản phẩm" in b, s)
        stop(pw)
        env = dict(ENV, NEXT_PUBLIC_API_URL="http://localhost:8787/api")
        pw = bg("npm run preview", WEB, "Ready on", timeout=600, env=env)
        e2e = sh("node e2e-checkout.mjs", "/tmp/pw", env=dict(ENV, WEB_URL="http://localhost:8788", NO_TURNSTILE="1", SHOT=str(EVID / "e2e-api007-success.png")), check=False)
        expect("browser E2E checkout (API-007)", "success: " in e2e and "Tổng: 318.000" in e2e, e2e[-400:])
        s, b, _ = http("http://localhost:8788/products/binh-giu-nhiet-500ml")
        expect("stock decreased to 28 after order", "Còn 28 sản phẩm" in b)
        stop(pa)
        out = sh("node e2e-error.mjs", "/tmp/pw", env=dict(ENV, WEB_URL="http://localhost:8788"), check=False)
        expect("error boundary shown in browser when API down", "ERROR_BOUNDARY_SHOWN" in out, out[-200:])
        stop(pw); done()

    if want("API-008"):
        start("API-008")
        write_files("API-008", "api")
        shutil.move(str(API / ".github/workflows/api.yml"), WS / ".github/workflows/api.yml"); shutil.rmtree(API / ".github")
        sh("python3 -c \"import yaml;d=yaml.safe_load(open('.github/workflows/api.yml'));assert set(d['jobs'])=={'check','deploy'}\"", WS)
        sh("npm ci && npm run lint && npm run typecheck && npm test && npm run build && npm run check:size", API, timeout=900)
        done()

    if want("CF-002"):
        start("CF-002"); write_files("CF-002", "api")
        out = sh("npm test", API); expect("api tests pass", "Tests  8 passed (8)" in out, out[-200:])
        p = api_up()
        s, _, h = http(f"{B}/products?limit=1"); expect("list cache headers", h.get("Cache-Control") == "public, max-age=60" and h.get("Cache-Tag") == "products", h)
        s, _, h = http(f"{B}/orders/ORD-NOPE"); expect("order no-store", h.get("Cache-Control") == "no-store", h)
        s, b, _ = http(f"{B}/admin/products/1", "PATCH", '{"price":66000}', {"Authorization": "Bearer dev-admin-token-change-me", **J})
        expect("admin update still works when purge unavailable locally", s == 200 and '"price":66000' in b, b)
        stop(p); done()

    if want("CF-004"):
        start("CF-004"); write_files("CF-004", "api"); p = api_up()
        out = sh("node scripts/rate-limit-test.mjs", API)
        expect("local run: no 429 (no zone rule)", "'400': 15" in out and "Chưa thấy 429" in out, out[-200:])
        stop(p); done()

    if want("CF-005"):
        start("CF-005"); sh("mkdir -p src/turnstile", API); write_files("CF-005", "api"); sh("cp .dev.vars.example .dev.vars", API)
        out = sh("npm test", API); expect("11 api tests", "Tests  11 passed (11)" in out, out[-200:])
        sh("npm run lint", API); sh("npm run typecheck", API)
        p = api_up()
        order = json.dumps({"customer": {"fullName": "Lê Văn C", "phone": "0901234567", "address": "88 Trần Phú, Đà Nẵng"}, "items": [{"productId": 2, "quantity": 1}]})
        s, b, _ = http(f"{B}/orders", "POST", order, J); expect("no token 403", s == 403, b)
        s, b, _ = http(f"{B}/orders", "POST", order, {**J, "X-Turnstile-Token": "XXXX.DUMMY.TOKEN.XXXX"}); expect("dummy token + test secret 201 (real siteverify)", s == 201, b)
        out = sh("npm run smoke", API); expect("smoke pass", "✅ Tất cả đều đạt" in out, out[-300:])
        write_files("CF-005", "web")
        sh("npm run lint", WEB); sh("npm run typecheck", WEB); out = sh("npm test", WEB); expect("web tests", "Tests  13 passed (13)" in out)
        env = dict(ENV, NEXT_PUBLIC_API_URL="http://localhost:8787/api", NEXT_PUBLIC_TURNSTILE_SITE_KEY="1x00000000000000000000AA")
        pw = bg("npm run preview", WEB, "Ready on", timeout=600, env=env)
        e2e = sh("node e2e-checkout.mjs", "/tmp/pw", env=dict(ENV, WEB_URL="http://localhost:8788", SHOT=str(EVID / "e2e-cf005-success.png")), check=False)
        expect("browser E2E with Turnstile", "turnstile token ready" in e2e and "Tổng: 318.000" in e2e, e2e[-400:])
        stop(pw); stop(p); done()

    if want("CF-006"):
        start("CF-006"); write_files("CF-006", "web")
        sh("npm run lint", WEB); sh("npm run typecheck", WEB)
        p = api_up()
        env = dict(ENV, NEXT_PUBLIC_API_URL="http://localhost:8787/api", NEXT_PUBLIC_TURNSTILE_SITE_KEY="1x00000000000000000000AA")
        pw = bg("npm run preview", WEB, "Ready on", timeout=600, env=env)
        s, _, h = http("http://localhost:8788/products")
        hl = {k.lower(): v for k, v in h.items()}
        expect("security headers present", "content-security-policy" in hl and hl.get("x-content-type-options") == "nosniff" and "connect-src 'self' http://localhost:8787" in hl["content-security-policy"], hl.get("content-security-policy"))
        e2e = sh("node e2e-checkout.mjs", "/tmp/pw", env=dict(ENV, WEB_URL="http://localhost:8788", SHOT=str(EVID / "e2e-cf006-success.png")), check=False)
        expect("E2E with CSP: success and no CSP violations", "Tổng: 318.000" in e2e and "console problems: none" in e2e, e2e[-400:])
        stop(pw); stop(p); done()
finally:
    stop_all()
    save()
print("REPLAY COMPLETE")
