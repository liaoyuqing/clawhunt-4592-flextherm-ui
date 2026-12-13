/**
 * export_svg.mjs - turns each rendered page into a layered, named SVG source file.
 *
 *   node tools/export_svg.mjs
 *
 * For every page in site/ the DOM is walked in paint order and emitted as:
 *   <g id="hero">            one layer per section (data-layer attribute)
 *     <g id="card-1">        one group per card / component instance
 *       <rect/>               backgrounds and borders, rounded corners preserved
 *       <text/>               one editable text element per rendered line
 * Instrument art is embedded as vector groups, never as raster images.
 */
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright-core');

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const OUT = path.join(ROOT, 'design', 'pages');

const PAGES = [
  { name: 'home',           file: 'index.html',          vp: [1440, 900] },
  { name: 'products',       file: 'products.html',       vp: [1440, 900] },
  { name: 'product-detail', file: 'product-detail.html', vp: [1440, 900] },
  { name: 'cases',          file: 'cases.html',          vp: [1440, 900] },
  { name: 'about-contact',  file: 'about.html',          vp: [1440, 900] },
  { name: 'home-mobile',    file: 'mobile.html',         vp: [390, 844] },
];

function chromiumPath() {
  const env = process.env.PW_CHROMIUM || process.env.CHROME_PATH;
  if (env && fs.existsSync(env)) return env;
  const roots = [process.env.PLAYWRIGHT_BROWSERS_PATH, path.join(os.homedir(), 'AppData', 'Local', 'ms-playwright'), path.join(os.homedir(), '.cache', 'ms-playwright')].filter(Boolean);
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

/* runs inside the page */
function pageExport(scale) {
  const out = [];
  let gradId = 0;
  const gradients = [];
  const used = new Map();

  const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  const num = (v) => Math.round(v * 10) / 10;
  const rgb = (c) => {
    if (!c || c === 'transparent' || c === 'rgba(0, 0, 0, 0)') return null;
    const m = c.match(/rgba?\(([^)]+)\)/);
    if (!m) return null;
    const p = m[1].split(',').map((x) => parseFloat(x.trim()));
    if (p.length > 3 && p[3] === 0) return null;
    return '#' + p.slice(0, 3).map((x) => Math.round(x).toString(16).padStart(2, '0')).join('');
  };

  const slug = (s) => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 28);

  function layerName(el, depth) {
    const explicit = el.getAttribute('data-layer');
    if (explicit) return explicit;
    const cls = (el.className && typeof el.className === 'string') ? el.className.split(/\s+/).filter(Boolean)[0] : '';
    const base = el.id || cls || el.tagName.toLowerCase();
    const key = base;
    const n = (used.get(key) || 0) + 1;
    used.set(key, n);
    return (slug(base) || 'node') + '-' + n;
  }

  function bgOf(cs) {
    const bi = cs.backgroundImage;
    if (bi && bi.includes('gradient')) {
      const colors = [];
      const re = /rgba?\([^)]+\)|#[0-9a-f]{3,8}/gi;
      let m;
      while ((m = re.exec(bi))) colors.push(rgb(m[0]) || m[0]);
      const solid = colors.filter(Boolean);
      if (solid.length >= 2) {
        const id = 'grad-' + (++gradId);
        gradients.push('<linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="0">' +
          solid.slice(0, 4).map((c, i, a) => '<stop offset="' + (i / (a.length - 1)).toFixed(2) + '" stop-color="' + c + '"/>').join('') +
          '</linearGradient>');
        return 'url(#' + id + ')';
      }
    }
    return rgb(cs.backgroundColor);
  }

  function box(el, cs, x, y, w, h) {
    const parts = [];
    const fill = bgOf(cs);
    const radii = [cs.borderTopLeftRadius, cs.borderTopRightRadius, cs.borderBottomRightRadius, cs.borderBottomLeftRadius].map((r) => parseFloat(r) || 0);
    const r = Math.max(...radii);
    if (fill) parts.push('<rect x="' + num(x) + '" y="' + num(y) + '" width="' + num(w) + '" height="' + num(h) + '"' + (r ? ' rx="' + num(r) + '"' : '') + ' fill="' + fill + '"/>');
    const sides = [
      ['borderTopWidth', 'borderTopColor', x, y, w, 0],
      ['borderBottomWidth', 'borderBottomColor', x, y + h - 1, w, 0],
      ['borderLeftWidth', 'borderLeftColor', x, y, 1, h],
      ['borderRightWidth', 'borderRightColor', x + w - 1, y, 1, h],
    ];
    for (const [wKey, cKey, bx, by, bw, bh] of sides) {
      const bwid = parseFloat(cs[wKey]) || 0;
      if (bwid <= 0) continue;
      const c = rgb(cs[cKey]);
      if (!c) continue;
      parts.push('<rect x="' + num(bx) + '" y="' + num(by) + '" width="' + num(bw) + '" height="' + num(bh || bwid) + '" fill="' + c + '"/>');
    }
    return parts.join('');
  }

  const meas = document.createElement('canvas').getContext('2d');

  function wrap(text, cs, width) {
    meas.font = cs.fontStyle + ' ' + cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
    meas.letterSpacing = cs.letterSpacing && cs.letterSpacing !== 'normal' ? cs.letterSpacing : '0px';
    const words = text.split(/(\s+)/);
    const lines = [];
    let cur = '';
    for (const token of words) {
      const next = cur + token;
      if (meas.measureText(next.trimEnd()).width > width && cur.trim()) {
        lines.push(cur.trimEnd());
        cur = token.trimStart();
      } else {
        cur = next;
      }
    }
    if (cur.trim()) lines.push(cur.trimEnd());
    return lines.length ? lines : [text];
  }

  function textNode(node, parent, cs, depth) {
    const raw = node.textContent.replace(/\s+/g, ' ').trim();
    if (!raw) return '';
    const range = document.createRange();
    range.selectNodeContents(node);
    const rects = Array.from(range.getClientRects()).filter((r) => r.width > 0.5 && r.height > 0.5);
    if (!rects.length) return '';
    const font = cs.fontFamily.split(',')[0].replace(/"/g, '');
    const size = parseFloat(cs.fontSize);
    const ls = parseFloat(cs.letterSpacing) || 0;
    const weight = cs.fontWeight;
    const fill = rgb(cs.color) || '#101C24';
    const align = cs.textAlign;
    const lineH = parseFloat(cs.lineHeight) || size * 1.5;
    const width = rects[0].width;
    let lines = wrap(raw, cs, width + 2);
    if (lines.length !== rects.length && rects.length > 1) {
      // fall back: distribute words across the measured line boxes
      const words = raw.split(' ');
      if (words.length > rects.length) {
        const per = Math.ceil(words.length / rects.length);
        lines = [];
        for (let i = 0; i < words.length; i += per) lines.push(words.slice(i, i + per).join(' '));
      }
    }
    let svg = '';
    for (let i = 0; i < lines.length; i++) {
      const r = rects[Math.min(i, rects.length - 1)];
      const baseline = r.top + (r.height - size) / 2 + size * 0.79;
      let x = r.left;
      let anchor = 'start';
      if (align === 'center') { x = r.left + r.width / 2; anchor = 'middle'; }
      else if (align === 'right' || align === 'end') { x = r.left + r.width; anchor = 'end'; }
      svg += '<text x="' + num(x) + '" y="' + num(baseline) + '" font-family="' + esc(font) + '" font-size="' + num(size) + '"' +
        ' font-weight="' + weight + '" fill="' + fill + '"' +
        (ls ? ' letter-spacing="' + num(ls) + '"' : '') +
        (anchor !== 'start' ? ' text-anchor="' + anchor + '"' : '') +
        ' xml:space="preserve">' + esc(lines[i]) + '</text>';
    }
    return svg;
  }

  function svgArt(el, cs) {
    const r = el.getBoundingClientRect();
    if (r.width < 1 || r.height < 1) return '';
    const clone = el.cloneNode(true);
    clone.removeAttribute('width');
    clone.removeAttribute('height');
    const vb = (el.getAttribute('viewBox') || '').split(/[\s,]+/).map(Number);
    const vbw = vb.length === 4 ? vb[2] : r.width;
    const vbh = vb.length === 4 ? vb[3] : r.height;
    const sx = r.width / vbw;
    const sy = r.height / vbh;
    const name = el.getAttribute('aria-label') || 'art';
    return '<g id="' + slug(name) + '" transform="translate(' + num(r.left) + ',' + num(r.top) + ') scale(' + (Math.round(sx * 1000) / 1000) + ',' + (Math.round(sy * 1000) / 1000) + ')">' + clone.innerHTML + '</g>';
  }

  function walk(el, depth, pad) {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) return '';
    const tag = el.tagName.toLowerCase();
    if (tag === 'script' || tag === 'style' || tag === 'head' || tag === 'title' || tag === 'meta' || tag === 'link') return '';
    const r = el.getBoundingClientRect();
    const name = layerName(el, depth);
    let inner = '';
    if (tag === 'svg') return svgArt(el, cs);
    const painted = cs.display !== 'inline' && cs.display !== 'contents' && (cs.backgroundColor !== 'rgba(0, 0, 0, 0)' || cs.backgroundImage !== 'none' ||
      parseFloat(cs.borderTopWidth) > 0 || parseFloat(cs.borderBottomWidth) > 0);
    let shape = '';
    if (painted && r.width > 0 && r.height > 0) shape = box(el, cs, r.left, r.top, r.width, r.height);
    for (const node of el.childNodes) {
      if (node.nodeType === 3) inner += textNode(node, el, cs, depth);
      else if (node.nodeType === 1) inner += walk(node, depth + 1, pad);
    }
    if (!shape && !inner) return '';
    const indent = '  '.repeat(depth);
    return indent + '<g id="' + name + '">' + (shape ? '\n' + indent + '  ' + shape : '') + (inner ? '\n' + inner : '') + '\n' + indent + '</g>';
  }

  document.documentElement.style.height = 'auto';
  document.body.style.height = 'auto';
  const root = document.body;
  const W = document.documentElement.scrollWidth;
  const H = document.documentElement.scrollHeight;
  const body = walk(root, 2, 0);
  return { width: W, height: H, body, gradients, fontFamily: getComputedStyle(document.body).fontFamily };
}

const browser = await chromium.launch({ executablePath: chromiumPath(), args: ['--no-sandbox', '--force-color-profile=srgb'] });
const report = [];

for (const page of PAGES) {
  const ctx = await browser.newContext({ viewport: { width: page.vp[0], height: page.vp[1] }, deviceScaleFactor: 1, reducedMotion: 'reduce' });
  const tab = await ctx.newPage();
  await tab.goto(pathToFileURL(path.join(ROOT, 'site', page.file)).href, { waitUntil: 'load' });
  await tab.evaluate(() => document.fonts && document.fonts.ready);
  await tab.waitForTimeout(120);
  const data = await tab.evaluate(pageExport, 1);
  const font = data.fontFamily;
  const svg = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<!-- ThermaCARE Medical - ' + page.name + ' - vector source, editable layers, ' + data.width + ' x ' + data.height + ' -->',
    '<svg xmlns="http://www.w3.org/2000/svg" width="' + data.width + '" height="' + data.height + '" viewBox="0 0 ' + data.width + ' ' + data.height + '" font-family="' + font.replace(/"/g, '') + '">',
    '  <title>' + page.name + '</title>',
    '  <defs>' + data.gradients.join('') + '</defs>',
    '  <g id="page-' + page.name + '">',
    data.body,
    '  </g>',
    '</svg>',
  ].filter(Boolean).join('\n');
  fs.mkdirSync(OUT, { recursive: true });
  const file = path.join(OUT, page.name + '.svg');
  fs.writeFileSync(file, svg, 'utf8');
  const gCount = (svg.match(/<g id=/g) || []).length;
  const tCount = (svg.match(/<text/g) || []).length;
  report.push(page.name + '  ' + data.width + 'x' + data.height + '  groups=' + gCount + '  text=' + tCount + '  kb=' + Math.round(svg.length / 1024));
  await ctx.close();
}

await browser.close();
fs.writeFileSync(path.join(ROOT, 'docs', 'checks', 'svg-export.log'), report.join('\n') + '\n', 'utf8');
console.log(report.join('\n'));
console.log('export exit=0');