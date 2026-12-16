// E2E: sản phẩm -> giỏ -> thanh toán (Turnstile test key nếu có widget) -> trang thành công.
import { chromium } from "playwright";
const BASE = process.env.WEB_URL ?? "http://localhost:8788";
const TURNSTILE = process.env.NO_TURNSTILE !== "1";
const browser = await chromium.launch();
const page = await browser.newPage();
const problems = [];
const log = (m) => console.log(new Date().toISOString().slice(11, 19), m);
page.on("pageerror", (e) => problems.push("pageerror: " + e.message));
page.on("console", (m) => { if (m.type() === "error" || /Refused|Content Security Policy/.test(m.text())) problems.push(m.text().slice(0, 200)); });
try {
  await page.goto(`${BASE}/products`);
  log("products title: " + (await page.title()));
  await page.getByRole("link", { name: /Bình giữ nhiệt 500ml/ }).click();
  await page.waitForURL(/binh-giu-nhiet/);
  await page.getByRole("button", { name: "Thêm vào giỏ" }).click();
  await page.getByText("Đã thêm ✓").waitFor();
  log("badge: " + (await page.getByLabel(/Giỏ hàng có/).getAttribute("aria-label")));
  await page.goto(`${BASE}/cart`);
  await page.getByRole("spinbutton").fill("2");
  log("cart: " + (await page.locator("aside").innerText()).replace(/\n/g, " "));
  await page.getByRole("link", { name: "Thanh toán" }).click();
  await page.waitForURL(/checkout/);
  await page.getByRole("button", { name: "Đặt hàng" }).click();
  log("validation errors: " + (await page.locator("p.text-red-600").count()));
  await page.getByLabel("Họ tên").fill("Phạm Thị D");
  await page.getByLabel("Số điện thoại").fill("0934567890");
  await page.getByLabel("Địa chỉ giao hàng").fill("101 Hai Bà Trưng, Huế");
  if (TURNSTILE) {
    await page.waitForFunction(() => document.querySelector('input[name="cf-turnstile-response"]')?.value, null, { timeout: 30000 });
    log("turnstile token ready");
  }
  await page.getByRole("button", { name: "Đặt hàng" }).click();
  await page.waitForURL(/checkout\/success\?code=ORD-/, { timeout: 20000 });
  await page.getByText(/Tổng:/).waitFor();
  log("success: " + (await page.locator("main").innerText()).replace(/\n/g, " | "));
  await page.screenshot({ path: process.env.SHOT ?? "/tmp/pw/success.png", fullPage: true });
} catch (e) {
  log("E2E ERROR " + e.message.split("\n")[0]);
}
console.log("console problems:", problems.length ? JSON.stringify(problems) : "none");
await browser.close();
