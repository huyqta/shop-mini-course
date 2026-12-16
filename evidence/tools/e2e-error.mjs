// Khi API tắt: trang /products phải hiển thị error.tsx ("Đã có lỗi xảy ra") thay vì trắng trang.
import { chromium } from "playwright";
const browser = await chromium.launch();
const page = await browser.newPage();
await page.goto((process.env.WEB_URL ?? "http://localhost:8788") + "/products");
try { await page.getByText("Đã có lỗi xảy ra").waitFor({ timeout: 15000 }); console.log("ERROR_BOUNDARY_SHOWN"); }
catch { console.log("NOT SHOWN: " + (await page.locator("main").innerText()).slice(0, 200)); }
await browser.close();
