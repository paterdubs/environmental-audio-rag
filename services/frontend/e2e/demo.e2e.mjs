// Browser checks for the demo UI against a running stack (docker compose --profile app + llama.cpp).
//   E2E_BASE_URL=http://127.0.0.1:8088 npm run e2e
// Locks the behaviours of ADR-0035/0037/0049/0051 and scans WCAG 2.2 AA with axe in five states.
// Not part of CI (it needs the database, the models and the local LLM).

import AxeBuilder from "@axe-core/playwright";
import assert from "node:assert/strict";
import { after, before, describe, test } from "node:test";
import { chromium } from "playwright";

const BASE = process.env.E2E_BASE_URL ?? "http://127.0.0.1:8088";
const QUESTION = "Có tiếng chim trước tiếng còi xe không?";
let browser;

before(async () => {
  browser = await chromium.launch({ headless: true, args: ["--autoplay-policy=no-user-gesture-required"] });
});
after(async () => browser?.close());

async function openPage({ colorScheme = "light", width = 1440 } = {}) {
  const context = await browser.newContext({ viewport: { width, height: 900 }, colorScheme });
  const page = await context.newPage();
  const errors = [];
  page.on("pageerror", (error) => errors.push(String(error)));
  const queries = [];
  page.on("request", (request) => {
    if (request.url().includes("/api/v1/retrieval/query")) queries.push(JSON.parse(request.postData() ?? "{}"));
  });
  await page.goto(BASE, { waitUntil: "networkidle" });
  return { page, errors, queries };
}

async function openFirstRecording(page) {
  await page.locator(".rec-row").first().click();
  await page.locator(".tl-track").first().waitFor();
}

async function parseQuestion(page, text = QUESTION) {
  await page.getByLabel(/Câu hỏi bằng tiếng Việt/).fill(text);
  await page.getByRole("button", { name: "Phân tích câu hỏi" }).click();
  await page.locator(".builder").waitFor({ timeout: 60_000 });
}

async function axe(page, label) {
  const result = await new AxeBuilder({ page })
    .withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"])
    .analyze();
  const summary = result.violations.map((v) => `${v.id} (${v.nodes.length}): ${v.nodes.map((n) => n.target.join(" ")).slice(0, 3).join(" | ")}`);
  assert.deepEqual(summary, [], `axe violations in state "${label}"`);
}

describe("demo UI behaviours", () => {
  test("shows only uploads and the development set, never the test corpus", async () => {
    const { page, errors } = await openPage();
    const sources = await page.getByRole("radiogroup", { name: "Nguồn bản ghi" }).innerText();
    assert.match(sources, /Bản tải lên/);
    assert.match(sources, /Tập phát triển/);
    assert.doesNotMatch(sources, /Test|kiểm tra/i);
    await page.goto(`${BASE}/?corpus=test`, { waitUntil: "networkidle" });
    assert.equal(await page.getByRole("radio", { name: "Bản tải lên" }).isChecked(), true);
    assert.deepEqual(errors, []);
    await page.context().close();
  });

  test("reads the model badge from /models/status", async () => {
    const { page } = await openPage();
    const status = await (await page.request.get(`${BASE}/api/v1/models/status`)).json();
    const summary = page.locator(".model-chip summary");
    await summary.waitFor();
    const text = await summary.innerText();
    if (status.data.lbr_run) assert.match(text, /LBR V\d/);
    if (!status.data.official) assert.match(text, /Cấu hình (ứng dụng|demo)/);
    await page.context().close();
  });

  test("the position follows playback on the first open (regression: listeners attached too early)", async () => {
    const { page } = await openPage();
    await openFirstRecording(page);
    await page.getByRole("button", { name: "Phát", exact: true }).click();
    await page.waitForTimeout(2500);
    const time = await page.locator(".time").innerText();
    assert.doesNotMatch(time, /^0:00 /, `display stuck at ${time}`);
    await page.context().close();
  });

  test("parsing shows editable chips and runs no query until the user presses Tìm", async () => {
    const { page, queries } = await openPage();
    await parseQuestion(page);
    assert.equal(await page.locator(".source-tag").innerText(), "từ câu hỏi");
    assert.equal(queries.length, 0, "a query was sent before the user confirmed the filter");
    await page.getByRole("combobox", { name: "Quan hệ thời gian", exact: true }).selectOption("after");
    assert.equal(await page.locator(".source-tag").innerText(), "đã sửa tay");
    await page.getByRole("button", { name: "Tìm" }).click();
    await page.locator(".answer").waitFor();
    assert.equal(queries.length, 1);
    assert.equal(queries[0].filters.temporal.predicate, "after");
    await page.context().close();
  });

  test("editing the question clears parsed chips and the old answer", async () => {
    const { page } = await openPage();
    await parseQuestion(page);
    await page.getByRole("button", { name: "Tìm" }).click();
    await page.locator(".answer").waitFor();
    await page.getByLabel(/Câu hỏi bằng tiếng Việt/).fill("Bản ghi nào có tiếng nhạc?");
    assert.equal(await page.locator(".builder").count(), 0);
    assert.equal(await page.locator(".answer").count(), 0);
    await page.context().close();
  });

  test("a late parse reply for an edited question is dropped", async () => {
    const { page } = await openPage();
    await page.route("**/api/v1/retrieval/parse", async (route) => {
      await new Promise((resolve) => setTimeout(resolve, 1500));
      await route.fulfill({ status: 200, contentType: "application/json",
        body: JSON.stringify({ success: true, data: { filters: { classes_all: ["birds"] }, raw: "{}" }, error: null, meta: {} }) }).catch(() => {});
    });
    await page.getByLabel(/Câu hỏi bằng tiếng Việt/).fill("Bản ghi nào có tiếng chim?");
    await page.getByRole("button", { name: "Phân tích câu hỏi" }).click();
    await page.getByLabel(/Câu hỏi bằng tiếng Việt/).fill("Bản ghi nào có tiếng nhạc?");
    await page.waitForTimeout(2500);
    assert.equal(await page.locator(".builder").count(), 0, "chips from the old question appeared");
    await page.context().close();
  });

  test("an empty filter is never sent: Tìm is disabled with a visible reason", async () => {
    const { page, queries } = await openPage();
    await page.getByRole("button", { name: "Hoặc tự đặt bộ lọc" }).click();
    const run = page.getByRole("button", { name: "Tìm" });
    assert.equal(await run.isDisabled(), true);
    assert.match(await page.locator("#run-reason").innerText(), /ít nhất một điều kiện/);
    await page.getByRole("combobox", { name: "Thêm lớp phải có" }).selectOption("birds");
    await page.getByRole("button", { name: /Bỏ lớp/ }).click();
    assert.equal(await run.isDisabled(), true);
    assert.equal(queries.length, 0);
    await page.context().close();
  });

  test("a parser outage keeps the question, opens an EMPTY manual filter and guesses nothing", async () => {
    const { page } = await openPage();
    await page.route("**/api/v1/retrieval/parse", (route) =>
      route.fulfill({ status: 503, contentType: "application/json",
        body: JSON.stringify({ success: false, data: null, error: { code: "query_parser_unavailable", message: "llama.cpp unavailable" }, meta: {} }) }));
    await parseQuestion(page);
    assert.match(await page.getByRole("alert").first().innerText(), /Không đọc được câu hỏi/);
    assert.equal(await page.getByLabel(/Câu hỏi bằng tiếng Việt/).inputValue(), QUESTION);
    assert.equal(await page.locator(".source-tag").innerText(), "tự đặt");
    assert.equal(await page.locator(".builder .chip, .builder .sentence").count(), 0);
    await axe(page, "parser error");
    await page.context().close();
  });

  test("matches and near misses stay apart; a citation opens the right recording at the right second", async () => {
    const { page } = await openPage();
    await parseQuestion(page);
    await page.getByRole("button", { name: "Tìm" }).click();
    await page.locator(".answer").waitFor();
    if (await page.locator(".near-block").count()) {
      assert.match(await page.locator(".near-block summary").innerText(), /không thỏa bộ lọc/);
      await page.locator(".near-block summary").click();
      assert.match(await page.locator(".near-badge").first().innerText(), /gần khớp, không thỏa bộ lọc/);
    }
    const chip = page.locator(".evidence-chip").first();
    const text = await chip.innerText();
    assert.match(text, /\d+,\d–\d+,\d s/, "Vietnamese decimal comma");
    const onset = Number(text.match(/(\d+,\d)–/)[1].replace(",", "."));
    await chip.click();
    await page.waitForFunction(() => (document.querySelector("audio")?.currentTime ?? 0) > 0);
    const url = new URL(page.url());
    assert.ok(url.searchParams.get("recording"));
    assert.ok(Math.abs(Number(url.searchParams.get("t")) - onset) < 0.2);
    const current = await page.evaluate(() => document.querySelector("audio").currentTime);
    assert.ok(current >= onset - 0.2 && current < onset + 5, `audio at ${current}, expected ≈ ${onset}`);
    await page.context().close();
  });

  test("switching language updates <html lang> and the labels", async () => {
    const { page } = await openPage();
    await page.getByRole("button", { name: "English" }).click();
    assert.equal(await page.evaluate(() => document.documentElement.lang), "en");
    await page.getByRole("heading", { name: "Ask the archive" }).waitFor();
    await page.context().close();
  });
});

describe("WCAG 2.2 AA (axe)", () => {
  test("empty state", async () => {
    const { page } = await openPage();
    await axe(page, "empty");
    await page.context().close();
  });

  test("recording open", async () => {
    const { page } = await openPage();
    await openFirstRecording(page);
    await axe(page, "recording");
    await page.context().close();
  });

  test("answer shown", async () => {
    const { page } = await openPage();
    await openFirstRecording(page);
    await parseQuestion(page);
    await page.getByRole("button", { name: "Tìm" }).click();
    await page.locator(".answer").waitFor();
    await page.waitForTimeout(800);
    await axe(page, "answer");
    await page.context().close();
  });

  test("dark theme, recording open", async () => {
    const { page } = await openPage({ colorScheme: "dark" });
    await openFirstRecording(page);
    await axe(page, "dark");
    await page.context().close();
  });
});
