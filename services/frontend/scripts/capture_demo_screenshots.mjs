// Screenshots for the thesis figures (docs/demo_screenshots), taken in capture mode (?capture=1:
// light theme, no motion) at 2x pixel density. The viewport is narrower than a desktop on purpose:
// a 1120 px capture printed 15.5 cm wide keeps 14 px UI text near 6 pt (a 1440 px one: 4.3 pt).
// Selectors use data-capture hooks, and every wait fails loudly instead of capturing a wrong state.
//   node scripts/capture_demo_screenshots.mjs [base-url]

import { mkdir } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { chromium } from "playwright";

const BASE = process.argv[2] ?? process.env.DEMO_URL ?? "http://localhost:8088";
const QUESTION = "Có tiếng chim trước tiếng còi xe không?";
const VIEWPORT = { width: 1120, height: 780 };
const OVERVIEW_AT_S = 33;
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../../..");
const output = process.env.CAPTURE_OUT ?? path.join(root, "docs", "demo_screenshots");
await mkdir(output, { recursive: true });

const browser = await chromium.launch({ headless: true });
const context = await browser.newContext({ viewport: VIEWPORT, deviceScaleFactor: 2, colorScheme: "light", locale: "vi-VN" });
const page = await context.newPage();
const errors = [];
page.on("pageerror", (error) => errors.push(String(error)));

/** Screenshot the vertical band from the top of `fromSel` to the bottom of `toSel`. */
async function band(name, fromSel, toSel, pad = 12) {
  const from = await page.locator(fromSel).first().boundingBox();
  const to = await page.locator(toSel).first().boundingBox();
  if (!from || !to) throw new Error(`capture: ${fromSel} or ${toSel} not visible`);
  const scrollY = await page.evaluate(() => window.scrollY); // boundingBox is viewport-relative
  const left = Math.min(from.x, to.x) - pad;
  const right = Math.max(from.x + from.width, to.x + to.width) + pad;
  await page.screenshot({
    path: path.join(output, name),
    fullPage: true,
    clip: { x: Math.max(0, left), y: Math.max(0, from.y + scrollY - pad), width: right - left, height: to.y + to.height - from.y + 2 * pad },
  });
}

await page.goto(`${BASE}/?capture=1`, { waitUntil: "networkidle" });
await page.locator("[data-capture='recordings'] .rec-row").first().waitFor();

// 1. The question, parsed into editable filter chips (before any search runs).
await page.getByLabel(/Câu hỏi bằng tiếng Việt/).fill(QUESTION);
await page.getByRole("button", { name: "Phân tích câu hỏi" }).click();
await page.locator("[data-capture='filters']").waitFor({ timeout: 60_000 });
await page.mouse.move(0, 0);
await band("03-filter-chip.png", "[data-capture='search'] .ask", ".run-area");

// 2. The answer: matches as cards with a mini timeline and playable time chips, near misses apart.
await page.getByRole("button", { name: "Tìm" }).click();
await page.locator("[data-capture='answer']").waitFor({ timeout: 30_000 });
await page.waitForFunction(() => document.querySelectorAll("[data-capture='answer'] .mini-timeline.is-loading").length === 0);
await page.mouse.move(0, 0);
await band("04-rag-evidence.png", "[data-capture='answer']", "[data-capture='answer']");

// 3. The newest upload (served captioner: one grouped line per class), playhead at a fixed second.
//    Citations open recordings the same way (checked by e2e/demo.e2e.mjs).
await page.locator("[data-capture='recordings'] .rec-row").first().click();
await page.locator("[data-capture='timeline'] .waveform").waitFor({ timeout: 30_000 });
await page.waitForFunction(() => (document.querySelector("audio")?.readyState ?? 0) >= 1);
await page.evaluate((t) => {
  const audio = document.querySelector("audio");
  audio.pause();
  audio.currentTime = t;
}, OVERVIEW_AT_S);
await page.waitForTimeout(400);
await page.evaluate(() => window.scrollTo(0, 0));
await page.mouse.move(0, 0);
await page.screenshot({ path: path.join(output, "01-overview.png") });
await band("02-timeline.png", "[data-capture='stage'] .stage-head", "[data-capture='caption']");

await browser.close();
if (errors.length) throw new Error(`page errors during capture: ${errors.join("; ")}`);
console.log(`Đã chụp 4 ảnh (giao diện sáng, ×2) tại ${output}`);
