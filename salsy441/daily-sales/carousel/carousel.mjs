// Photo carousel (TikTok photo mode) in the dark Salsy look, rendered free with Edge headless.
// usage: node carousel.mjs spec.json <output-folder-outside-the-repo>
// spec: {"slug": "...", "slides": [{"tag": "WRONG", "tag_col": "red|green|yellow|white",
//         "lines": ["text with *yellow* ~red~ _green_ marks", ...], "small": ["..."], "foot": "..."}]}
// Safe area: text stays inside x 90-990, y 260-1640 (TikTok top bar, side icons and caption).
import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { pathToFileURL } from "node:url";

const [specPath, outDir] = process.argv.slice(2);
const spec = JSON.parse(fs.readFileSync(specPath, "utf8"));
fs.mkdirSync(outDir, { recursive: true });
const EDGE = ["C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
              "C:/Program Files/Google/Chrome/Application/chrome.exe"].find(fs.existsSync);
const COL = { red: "#ff3b4e", green: "#2ee86f", yellow: "#ffd21f", white: "#ffffff" };
const esc = s => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const mark = s => esc(s)
  .replace(/\*(.+?)\*/g, `<span style="color:${COL.yellow}">$1</span>`)
  .replace(/~(.+?)~/g, `<span style="color:${COL.red}">$1</span>`)
  .replace(/_(.+?)_/g, `<span style="color:${COL.green}">$1</span>`)
  .replace(/\^(.+?)\^/g, `<b>$1</b>`);

const n = spec.slides.length;
spec.slides.forEach((s, i) => {
  const tagCol = COL[s.tag_col || "yellow"];
  const html = `<!doctype html><html><head><meta charset="utf-8"><style>
  html,body{margin:0;width:1080px;height:1920px;background:#0b0b0d;overflow:hidden}
  body{font-family:"Arial Black","Segoe UI Black",sans-serif;color:#fff;position:relative}
  .glow{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 42%,#1d1d24 0%,#0b0b0d 62%)}
  .wrap{position:absolute;left:90px;right:90px;top:300px;bottom:280px;display:flex;flex-direction:column;justify-content:center}
  .tag{align-self:flex-start;font-size:44px;letter-spacing:3px;padding:12px 26px;border:5px solid ${tagCol};color:${tagCol};border-radius:14px;margin-bottom:56px}
  .l{font-size:${s.size || 88}px;line-height:1.12;margin:0 0 18px}
  .sm{font-family:"Segoe UI",sans-serif;font-weight:600;font-size:44px;line-height:1.3;color:#c9c9d1;margin-top:34px}
  .sm b{color:#fff}
  .foot{position:absolute;left:90px;right:90px;bottom:300px;font-family:"Segoe UI",sans-serif;font-weight:600;font-size:34px;color:#8d8d97}
  .page{position:absolute;right:90px;top:230px;font-family:"Segoe UI",sans-serif;font-weight:700;font-size:34px;color:#8d8d97}
  </style></head><body><div class="glow"></div>
  <div class="page">${i + 1}/${n}</div>
  <div class="wrap">
    ${s.tag ? `<div class="tag">${esc(s.tag)}</div>` : ""}
    ${(s.lines || []).map(l => `<p class="l">${mark(l)}</p>`).join("")}
    ${(s.small || []).map(l => `<div class="sm">${mark(l)}</div>`).join("")}
  </div>
  ${s.foot ? `<div class="foot">${mark(s.foot)}</div>` : ""}
  </body></html>`;
  const htmlPath = path.resolve(outDir, `${spec.slug}-${i + 1}.html`);
  const png = path.resolve(outDir, `${spec.slug}-${i + 1}.png`);
  fs.writeFileSync(htmlPath, html);
  execFileSync(EDGE, ["--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
    "--window-size=1080,1920", `--screenshot=${png}`, pathToFileURL(htmlPath).href], { stdio: "ignore" });
  fs.rmSync(htmlPath);
  console.log(png);
});
