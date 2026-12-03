// Render an SVG report figure with Chromium: PNG at an exact print width and dpi, plus a vector PDF.
// Before writing anything it lints the layout (1 SVG unit = 1 pt at print size):
//   - every <text data-box="id"> sits inside the rect with that id,
//   - no two texts overlap, and no arrow line runs through a text,
//   - no font below 7 pt, nothing outside the canvas.
// Any problem → exit code 1 and nothing is written.
//   node scripts/render_figure.mjs <figure.svg> --png out.png --pdf out.pdf --width-cm 15.5 --dpi 400

import { readFile } from "node:fs/promises";
import { chromium } from "playwright";

const [svgPath, ...rest] = process.argv.slice(2);
const option = (name, fallback) => {
  const at = rest.indexOf(name);
  return at >= 0 ? rest[at + 1] : fallback;
};
const pngPath = option("--png");
const pdfPath = option("--pdf");
const widthCm = Number(option("--width-cm", "15.5"));
const dpi = Number(option("--dpi", "400"));
if (!svgPath || !pngPath) {
  console.error("usage: render_figure.mjs <figure.svg> --png out.png [--pdf out.pdf] [--width-cm 15.5] [--dpi 400]");
  process.exit(2);
}

const svg = await readFile(svgPath, "utf8");
const viewBox = /viewBox="0 0 ([\d.]+) ([\d.]+)"/.exec(svg);
if (!viewBox) throw new Error("SVG has no viewBox");
const [vbW, vbH] = [Number(viewBox[1]), Number(viewBox[2])];
const scale = (widthCm / 2.54) * dpi / vbW;

const browser = await chromium.launch({ headless: true });
try {
  const page = await browser.newPage({ viewport: { width: Math.ceil(vbW), height: Math.ceil(vbH) }, deviceScaleFactor: scale });
  await page.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>html,body{margin:0;background:#fff}svg{display:block}</style></head><body>${svg}</body></html>`, { waitUntil: "load" });
  await page.evaluate(([w, h]) => {
    const root = document.querySelector("svg");
    root.setAttribute("width", String(w));
    root.setAttribute("height", String(h));
  }, [vbW, vbH]);
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);

  const problems = await page.evaluate(() => {
    const root = document.querySelector("svg");
    const W = root.viewBox.baseVal.width;
    const H = root.viewBox.baseVal.height;
    const out = [];
    const bodies = [...root.querySelectorAll("text")].map((el) => {
      const b = el.getBBox();
      const size = parseFloat(el.getAttribute("font-size"));
      const base = parseFloat(el.getAttribute("y"));
      return { el, size, x: b.x, r: b.x + b.width, top: base - 0.72 * size, bottom: base + 0.2 * size,
        badge: Boolean(el.closest(".badge")), text: el.textContent };
    });
    for (const t of bodies) {
      if (!(t.size >= 7)) out.push(`font ${t.size} pt < 7: "${t.text}"`);
      if (t.x < 0 || t.r > W || t.top < 0 || t.bottom > H) out.push(`outside canvas: "${t.text}"`);
      const id = t.el.dataset.box;
      if (id) {
        const frame = document.getElementById(id);
        if (!frame) { out.push(`missing box ${id}: "${t.text}"`); continue; }
        const f = frame.getBBox();
        const tol = 0.4;
        if (t.x < f.x - tol || t.r > f.x + f.width + tol || t.top < f.y - tol || t.bottom > f.y + f.height + tol) {
          out.push(`overflows ${id}: "${t.text}" [${t.x.toFixed(1)}–${t.r.toFixed(1)}] in [${f.x.toFixed(1)}–${(f.x + f.width).toFixed(1)}]`);
        }
      } else if (!t.el.dataset.free) {
        out.push(`text without data-box: "${t.text}"`);
      }
    }
    for (let i = 0; i < bodies.length; i += 1) {
      for (let j = i + 1; j < bodies.length; j += 1) {
        const a = bodies[i];
        const b = bodies[j];
        const w = Math.min(a.r, b.r) - Math.max(a.x, b.x);
        const h = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
        if (w > 0.3 && h > 0.3) out.push(`texts overlap: "${a.text}" / "${b.text}"`);
      }
    }
    // A filled shape painted after a text and over it hides the text (z-order mistakes).
    const shapes = [...root.querySelectorAll("rect, circle, image, path")].filter((el) => {
      if (el.closest("defs")) return false;
      const fill = el.getAttribute("fill");
      return el.tagName === "image" || (fill && fill !== "none");
    });
    for (const t of bodies) {
      const tr = t.el.getBoundingClientRect();
      for (const shape of shapes) {
        if (!(t.el.compareDocumentPosition(shape) & Node.DOCUMENT_POSITION_FOLLOWING)) continue;
        if (shape.closest(".badge") && t.badge && shape.closest(".badge") === t.el.closest(".badge")) continue;
        const s = shape.getBoundingClientRect();
        const w = Math.min(tr.right, s.right) - Math.max(tr.left, s.left);
        const h = Math.min(t.bottom, s.bottom) - Math.max(t.top, s.top);
        if (w > 0.3 && h > 0.3) out.push(`shape drawn over text: "${t.text}" (${shape.tagName}${shape.id ? "#" + shape.id : ""})`);
      }
    }
    // Arrow lines must not cut through words (badges sit on arrows on purpose).
    const crosses = (x1, y1, x2, y2, t) => {
      const [l, r, top, bot] = [t.x + 0.3, t.r - 0.3, t.top + 0.3, t.bottom - 0.3];
      if (x1 === x2) return x1 > l && x1 < r && Math.max(y1, y2) > top && Math.min(y1, y2) < bot;
      if (y1 === y2) return y1 > top && y1 < bot && Math.max(x1, x2) > l && Math.min(x1, x2) < r;
      return false;
    };
    for (const path of root.querySelectorAll("path[marker-end]")) {
      const pts = [...path.getAttribute("d").matchAll(/([\d.]+),([\d.]+)/g)].map((m) => [Number(m[1]), Number(m[2])]);
      for (let k = 0; k + 1 < pts.length; k += 1) {
        for (const t of bodies) {
          if (!t.badge && crosses(pts[k][0], pts[k][1], pts[k + 1][0], pts[k + 1][1], t)) {
            out.push(`arrow crosses text: "${t.text}"`);
          }
        }
      }
    }
    return out;
  });
  if (problems.length) {
    console.error(`layout check failed (${problems.length}):\n  ${problems.join("\n  ")}`);
    process.exitCode = 1;
  } else {
    await page.screenshot({ path: pngPath, clip: { x: 0, y: 0, width: vbW, height: vbH } });
    if (pdfPath) {
      const heightCm = (vbH / vbW) * widthCm;
      await page.evaluate((cm) => {
        const root = document.querySelector("svg");
        root.setAttribute("width", `${cm}cm`);
        root.removeAttribute("height");
      }, widthCm);
      await page.pdf({ path: pdfPath, width: `${widthCm}cm`, height: `${heightCm + 0.01}cm`, printBackground: true, pageRanges: "1" });
    }
    console.log(`layout ok; wrote ${pngPath}${pdfPath ? ` and ${pdfPath}` : ""} (${Math.round(vbW * scale)} px wide, ${dpi} dpi)`);
  }
} finally {
  await browser.close();
}
