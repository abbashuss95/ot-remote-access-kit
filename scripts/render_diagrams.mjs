// Render the Mermaid diagrams used as pictures in the README and docs to PNG.
// Dev-only. Needs: npm install @sparticuz/chromium puppeteer-core mermaid
// Run: TOOLS_DIR=/path/with/node_modules node scripts/render_diagrams.mjs
import { readFileSync, writeFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const tools = process.env.TOOLS_DIR || join(root, 'node_modules');
import { createRequire } from 'node:module';
const req = createRequire(join(tools, 'package.json'));
const chromium = (await import(pathToFileURL(req.resolve('@sparticuz/chromium')).href)).default;
const puppeteer = (await import(pathToFileURL(req.resolve('puppeteer-core')).href)).default;
const mermaidJs = readFileSync(join(tools, 'node_modules/mermaid/dist/mermaid.min.js'), 'utf8');

// [source markdown, index of the mermaid block in that file, output png, width]
const jobs = [
  ['architecture/reference-architecture.md', 0, 'docs/images/architecture.png', 900],
  ['architecture/reference-architecture.ar.md', 0, 'docs/images/architecture-ar.png', 900],
  ['procedures/request-and-approval.md', 0, 'docs/images/request-flow.png', 1300],
  ['procedures/request-and-approval.ar.md', 0, 'docs/images/request-flow-ar.png', 1300],
  ['procedures/emergency-access.md', 0, 'docs/images/emergency-flow.png', 700],
  ['procedures/emergency-access.ar.md', 0, 'docs/images/emergency-flow-ar.png', 700],
];

function blocks(md) {
  return [...md.matchAll(/```mermaid\n([\s\S]*?)```/g)].map((m) => m[1]);
}

const browser = await puppeteer.launch({ args: chromium.args, executablePath: await chromium.executablePath(), headless: true });
const page = await browser.newPage();
let failed = 0;
for (const [src, idx, out, width] of jobs) {
  const code = blocks(readFileSync(join(root, src), 'utf8'))[idx];
  const rtl = src.endsWith('.ar.md');
  await page.setViewport({ width, height: 800, deviceScaleFactor: 2 });
  await page.setContent(`<!doctype html><html><head><meta charset="utf-8"><style>
    body{margin:0;padding:24px;background:#fff;font-family:'Noto Sans','Noto Sans Arabic',sans-serif}
    </style></head><body><div id="d"></div><script>${mermaidJs}</script></body></html>`);
  const ok = await page.evaluate(async (code, rtl) => {
    mermaid.initialize({ startOnLoad: false, theme: 'default', securityLevel: 'strict',
      fontFamily: rtl ? 'Noto Sans Arabic, Noto Sans, sans-serif' : 'Noto Sans, sans-serif',
      flowchart: { htmlLabels: true }, sequence: { mirrorActors: false } });
    try {
      const { svg } = await mermaid.render('g', code);
      document.getElementById('d').innerHTML = svg;
      const s = document.querySelector('#d svg');
      s.style.maxWidth = '100%';
      return true;
    } catch (e) { document.body.innerText = 'ERROR ' + e.message; return false; }
  }, code, rtl);
  if (!ok) { console.error('FAILED', src, await page.evaluate(() => document.body.innerText)); failed++; continue; }
  const el = await page.$('#d');
  await el.screenshot({ path: join(root, out) });
  console.log('wrote', out);
}
// Also parse every Mermaid block in every Markdown file, so a broken diagram fails here.
import { execSync } from 'node:child_process';
const files = execSync('git ls-files "*.md" 2>/dev/null || find . -name "*.md" -not -path "./node_modules/*"', { cwd: root }).toString().trim().split('\n');
let n = 0;
for (const f of files) {
  for (const code of blocks(readFileSync(join(root, f), 'utf8'))) {
    n++;
    const err = await page.evaluate(async (code) => { try { await mermaid.parse(code); return null; } catch (e) { return e.message; } }, code);
    if (err) { console.error('PARSE ERROR in', f, err); failed++; }
  }
}
console.log(`parsed ${n} mermaid blocks`);
await browser.close();
process.exit(failed ? 1 : 0);
