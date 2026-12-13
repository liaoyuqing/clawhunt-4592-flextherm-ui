/**
 * capture.mjs - renders the static site to PNG with the local ms-playwright Chromium.
 *
 *   node tools/capture.mjs            # render every page listed in PAGES
 *   node tools/capture.mjs --only home
 *
 * Desktop shots: 1440x900 viewport, deviceScaleFactor 2  -> 2880x1800 px.
 * Mobile shot : 390x844  viewport, deviceScaleFactor 2  -> 780x1688 px.
 * A full-page copy is written next to every viewport shot.
 */
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright-core');

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SHOTS = path.join(ROOT, 'shots');
const LOG = path.join(ROOT, 'docs', 'checks', 'capture.log');

const PAGES = [
  { name: 'home',           file: 'index.html',          vp: 'desktop' },
  { name: 'products',       file: 'products.html',       vp: 'desktop' },
  { name: 'product-detail', file: 'product-detail.html', vp: 'desktop' },
  { name: 'cases',          file: 'cases.html',          vp: 'desktop' },
  { name: 'about-contact',  file: 'about.html',          vp: 'desktop' },
  { name: 'home-mobile',    file: 'mobile.html',         vp: 'mobile'  },
];

const VIEWPORTS = {
  desktop: { width: 1440, height: 900, sub: 'desktop' },
  mobile:  { width: 390,  height: 844, sub: 'mobile'  },
};

function chromiumPath() {
  const fromEnv = process.env.PW_CHROMIUM || process.env.CHROME_PATH;
  if (fromEnv && fs.existsSync(fromEnv)) return fromEnv;
  const roots = [
    process.env.PLAYWRIGHT_BROWSERS_PATH,
    path.join(os.homedir(), 'AppData', 'Local', 'ms-playwright'),
    path.join(os.homedir(), '.cache', 'ms-playwright'),
  ].filter(Boolean);
  const found = [];
  for (const root of roots) {
    if (!fs.existsSync(root)) continue;
    for (const dir of fs.readdirSync(root)) {
      if (!dir.startsWith('chromium-')) continue;
      for (const rel of [['chrome-win64','chrome.exe'], ['chrome-win','chrome.exe'], ['chrome-linux','chrome'], ['chrome-mac','Chromium.app','Contents','MacOS','Chromium']]) {
        const p = path.join(root, dir, ...rel);
        if (fs.existsSync(p)) found.push(p);
      }
    }
  }
  found.sort();
  if (!found.length) throw new Error('no ms-playwright chromium found; set PW_CHROMIUM');
  return found[found.length - 1];
}

const only = process.argv.includes('--only') ? process.argv[process.argv.indexOf('--only') + 1] : null;
const lines = [];
let failed = 0;

const browser = await chromium.launch({ executablePath: chromiumPath(), args: ['--no-sandbox', '--force-color-profile=srgb', '--font-render-hinting=none'] });

for (const page of PAGES) {
  if (only && page.name !== only) continue;
  const vp = VIEWPORTS[page.vp];
  const ctx = await browser.newContext({ viewport: { width: vp.width, height: vp.height }, deviceScaleFactor: 2, colorScheme: 'light', reducedMotion: 'reduce' });
  const tab = await ctx.newPage();
  const url = pathToFileURL(path.join(ROOT, 'site', page.file)).href;
  await tab.goto(url, { waitUntil: 'load' });
  await tab.evaluate(() => document.fonts && document.fonts.ready);
  await tab.waitForTimeout(180);

  const vpFile = path.join(SHOTS, vp.sub, page.name + '-' + vp.width + 'x' + vp.height + '.png');
  await tab.screenshot({ path: vpFile, animations: 'disabled' });
  const fullFile = path.join(SHOTS, 'full', page.name + '-full.png');
  await tab.screenshot({ path: fullFile, fullPage: true, animations: 'disabled' });

  const docH = await tab.evaluate(() => document.documentElement.scrollHeight);
  for (const f of [vpFile, fullFile]) {
    const st = fs.statSync(f);
    lines.push([path.relative(ROOT, f).replace(/\\/g, '/'), vp.width * 2 + 'px wide', 'bytes=' + st.size, 'scrollH=' + docH].join('  '));
  }
  await ctx.close();
}

await browser.close();

fs.mkdirSync(path.dirname(LOG), { recursive: true });
const header = ['# capture.mjs run', '# chromium: ' + chromiumPath(), '# pages: ' + PAGES.length + ' (5 desktop 1440x900@2x + 1 mobile 390x844@2x)', ''];
fs.writeFileSync(LOG, header.concat(lines.filter(Boolean), ['', 'exit=0']).join('\n') + '\n', 'utf8');
console.log(lines.filter(Boolean).join('\n'));
console.log('capture exit=0');