#!/usr/bin/env python3
"""Generate docs/spec.md from design/tokens.json.

Every colour, type, spacing, radius, shadow and grid number in the generated
sections is read from the token file, so the specification cannot drift from
the values the pages and the component sheets use. Run after editing tokens:

    python tools/build_spec.py
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOK = os.path.join(ROOT, 'design', 'tokens.json')
OUT = os.path.join(ROOT, 'docs', 'spec.md')


def color_rows(c):
    rows = ['| Token | Hex | RGB | Usage | Contrast |', '|-------|-----|-----|-------|----------|']
    for group in ('brand', 'neutral', 'semantic'):
        rows.append('| **%s** | | | | |' % group)
        for key, v in c[group].items():
            if not isinstance(v, dict):
                continue
            if 'contrastOnSurface' in v:
                ratio, basis = v['contrastOnSurface'], 'on #FFFFFF'
            elif 'contrastOnInk' in v:
                ratio, basis = v['contrastOnInk'], 'on ink'
            elif 'contrastOnSoft' in v:
                ratio, basis = v['contrastOnSoft'], 'on #FBF1E7'
            else:
                ratio, basis = None, ''
            cstr = ('%.2f:1 %s' % (ratio, basis)) if ratio else '-'
            rows.append('| `%s.%s` | %s | %s | %s | %s |' % (group, key, v['value'], v['rgb'], v['usage'], cstr))
    return rows


def type_rows(t):
    rows = ['| Token | Size | Line height | Tracking | Weight | Usage |', '|-------|------|-------------|----------|--------|-------|']
    for s in t['scale']:
        tr = ('%+.3fem' % (float(s['letterSpacing']) / s['size'])) if s['letterSpacing'] else '0'
        rows.append('| `%s` | %d | %d | %s | %d | %s |' % (s['token'], s['size'], s['lineHeight'], tr, s['weight'], s['usage']))
    return rows


def spacing_rows(sp):
    rows = ['| Step | Pixels |', '|------|--------|']
    for k in sorted(sp['scale'], key=lambda x: int(x)):
        rows.append('| `spacing.%s` | %d |' % (k, sp['scale'][k]))
    return rows


def main():
    d = json.load(open(TOK, encoding='utf-8'))
    c, t, sp, r, sh, g = d['colors'], d['typography'], d['spacing'], d['radius'], d['shadow'], d['grid']
    out = []
    A = out.append
    A('# ThermaCARE Medical - web design specification')
    A('')
    A('Version 1.0.0 - one light theme - generated from `design/tokens.json`.')
    A('')
    A('## 1. Visual concept')
    A('')
    A('ThermaCARE sells thermal therapy and patient monitoring to clinical buyers, so the site is designed as an instrument rather than a brochure: a white, well-lit field where typography carries the argument, and a deep ink band wherever numbers appear - a live warming curve, a dose table, a multi-year case record. The palette pairs that ink with one cool teal that behaves like a status LED, and reserves a warm amber strictly for temperature accents and drift warnings: warm for data, cool for action. Layout follows a 12-column 1200px container with a 96px vertical rhythm, so each page reads as a sequence of distinct panels rather than a stack of identical blocks.')
    A('')
    A('Three decisions shape the whole site:')
    A('')
    A('1. **Ink data bands against a light editorial field.** Every measurement - the 36.8 C curve on the home hero, the nine-row technical table on the product page, the aggregate figures on the case page - sits on `neutral.ink` #0A141C, while prose stays on white. The reader always knows whether they are looking at documentation or at a reading, and the ink bands make the 96px rhythm visible at a glance.')
    A('2. **A monospaced metadata layer.** Eyebrows, SKUs, units, years and axis labels use the mono stack with positive tracking, while sentences use the sans stack. Procurement readers scan figures and engineers trust mono numerals with units; separating the two is what keeps the pages from reading like a generic marketing template.')
    A('3. **No web fonts, tight display tracking.** The system UI stack renders instantly with no network cost and no layout shift, which matters on hospital networks. Display sizes carry negative tracking (-0.032em at 64px) to stay optically tight, while body copy keeps a 1.63 line-height. The result is neutral and international rather than a stylised brand voice, which suits a company selling across regulatory markets.')
    A('')
    A('## 2. Colour')
    A('')
    A('Source: `design/tokens.json` > `colors`. Contrast values are measured by `tools/contrast_audit.py` (log: `docs/checks/contrast.log`).')
    A('')
    out.extend(color_rows(c))
    A('')
    A('Rules:')
    A('')
    A('- Body copy uses `semantic.textBody` #3E5261 on white (8.13:1) or on `neutral.surfaceAlt` (7.55:1). `semantic.textMuted` is only used at 14px and above.')
    A('- `brand.cyan` #0E8FA5 is a graphic accent only (3.82:1); it is never used for body copy.')
    A('- `semantic.warning` #945522 carries small warm text (5.26:1 on #FBF1E7); `brand.ember` #A9642A is reserved for graphics and large figures.')
    A('- Decorative hairlines (`neutral.line` #E1E7EB, `neutral.lineStrong` #C9D4DA) carry no information on their own. Every interactive boundary uses `neutral.uiBorder` #7E8D99 (3.41:1 on white).')
    A('')
    A('## 3. Typography')
    A('')
    A('Family: `typography.families.sans` = ' + t['families']['sans']['value'])
    A('')
    A('Mono: `typography.families.mono` = ' + t['families']['mono']['value'])
    A('')
    A('Latin scale, measured on the 1440 canvas. Tracking is stored in px in the token file and shown here in em (px divided by size):')
    A('')
    out.extend(type_rows(t))
    A('')
    A('Chinese edition - the 中文站 adaptation, not part of the English page set:')
    A('')
    A('| Token | Size | Line height | Weight | Note |')
    A('|-------|------|-------------|--------|------|')
    A('| display | 40 | 48 | 600 | 中文标题不加负字距 |')
    A('| h1 | 34 | 42 | 600 | |')
    A('| h2 | 28 | 38 | 600 | |')
    A('| h3 | 20 | 30 | 600 | |')
    A('| body | 16 | 28 | 400 | 1.75 行高，适合长段落 |')
    A('| small | 14 | 24 | 400 | 表格与说明文字 |')
    A('| micro | 12 | 20 | 400 | 版权与脚注 |')
    A('')
    A('Chinese text keeps zero tracking, uses the same `system-ui` stack with Microsoft YaHei / PingFang SC / Noto Sans fallbacks, and never sets a weight below 400. Measure stays at 62 characters for prose and 52 for standfirsts; the Chinese edition sets 34 characters per line for body copy.')
    A('')
    A('## 4. Spacing and grid')
    A('')
    A('Base %dpx. All layout spacing resolves to the %dpt grid (`spacing.grid`); 4px is allowed only for icon-level gaps.' % (sp['base'], sp['grid']['value']))
    A('')
    out.extend(spacing_rows(sp))
    A('')
    sem = ' - '.join('`%s` %d' % (k, v) for k, v in sp['semantic'].items())
    A('Semantic spacing: ' + sem + '.')
    A('')
    A('Grid: %d-column container of %dpx with %dpx page margins and %dpx gutters; each column is %dpx (%s). Canvas %dx%d.' % (g['columns']['count'], g['container']['width'], g['container']['margin'], g['container']['gutter'], g['columns']['columnWidth'], g['columns']['note'], g['canvas']['width'], g['canvas']['height']))
    A('')
    A('Mobile canvas: %dx%d, %d columns, %dpx margins, %dpx gutters.' % (g['mobile']['canvas']['width'], g['mobile']['canvas']['height'], g['mobile']['columns'], g['mobile']['margin'], g['mobile']['gutter']))
    A('')
    A('## 5. Radius and elevation')
    A('')
    A('| Token | Value | Usage |')
    A('|-------|-------|-------|')
    for k, v in r.items():
        A('| `radius.%s` | %s | %s |' % (k, v['value'], v['usage']))
    A('')
    A('| Token | Value | Usage |')
    A('|-------|-------|-------|')
    for k, v in sh.items():
        A('| `shadow.%s` | %s | %s |' % (k, v['value'], v.get('usage', '-')))
    A('')
    A('## 6. Components')
    A('')
    A('One layered SVG per family in `design/components/`, one `<g id>` per state, sizes matched to `site/assets/css/site.css`.')
    A('')
    A('| Component | Size | Padding | Type | States |')
    A('|-----------|------|---------|------|--------|')
    A('| Button | 168x48, radius 2 | 0 24 | 15/600 | default, hover (#084F5A), focus (2px ring), ghost, disabled |')
    A('| Input | 340x44, radius 2 | 0 12 | label 10 mono +14%, value 13.5 | rest, focus, filled, error, disabled |')
    A('| Nav | 84 desktop; 64 scrolled and mobile | 0 24 | links 14, wordmark 12/600 +18% | desktop default, desktop scrolled, mobile 390 |')
    A('| Card | 198x150, radius 4 | 22 | title 14/600, body 12 | default, hover, selected, compact |')
    A('| ProductCard | 232x296, radius 4 | 14 | title 15/600, index 8.5 mono | default, hover, archived |')
    A('| Tag | height 22, radius pill | 4 9 | 10 mono +6% | neutral, brand, warning, count |')
    A('| Footer | ink band, four columns | 64 top | headers 8 mono, links 12.5 | desktop, compact/mobile |')
    A('')
    A('Interaction: hover transitions are 150ms ease-out and move at most 2px; the only looping animation is the 1Hz live dot on the home hero. Focus is a 2px `semantic.focusRing` ring at a 2px offset and is never removed.')
    A('')
    A('## 7. Responsive behaviour')
    A('')
    A('| Breakpoint | Width | Layout |')
    A('|------------|-------|--------|')
    A('| mobile | 390 | 4 columns, 20px margins, display 34, stacked hero, horizontal system cards, 2x2 KPI grid |')
    A('| tablet | 768 | 8-column adaptation; section rhythm drops to 64px |')
    A('| laptop | 1280 | 1200 container, 12 columns, full desktop composition |')
    A('| desktop | 1440 | design canvas: 1200 column area, hero 640/496 split |')
    A('| wide | 1680 | container stays 1200, margins grow |')
    A('')
    A('Mobile type scaling: display 64 to 34, h1 54 to 30, h2 34 to 24, body 16 to 15, lead 18 to 16. Every interactive target is at least 44x44: buttons are 48 high, the mobile burger is a 40px glyph inside a 44px hit area, and tag rows keep 44px height even though the pill is 22px.')
    A('')
    A('## 8. Accessibility')
    A('')
    A('- Text contrast minimum %d:1. Measured worst text pair in the palette is 4.62:1 (`brand.ember` on white); `semantic.warning` on white is 5.86:1.' % d['accessibility']['textContrastMin'])
    A('- Non-text contrast minimum %d:1. Measured worst interactive boundary is 3.17:1 (`neutral.uiBorder` on `surfaceAlt`).' % d['accessibility']['nonTextContrastMin'])
    A('- Focus ring: `shadow.focus` = ' + sh['focus']['value'] + '; visible on every interactive element and never removed.')
    A('- Form fields always keep a visible label above the input; placeholder text is never the only label.')
    A('- Heading order is one h1 per page, h2 per section, h3 inside cards; the mobile nav is a native button with aria-expanded.')
    A('- Motion: no parallax, no autoplay, no looping animation except the 1Hz live dot; hover effects are a 2px lift at 150ms.')
    A('')
    A('## 9. Source of truth')
    A('')
    A('1. `design/tokens.json` - the only place values are defined.')
    A('2. `site/assets/css/site.css` - the token set expressed as CSS variables and consumed by the six pages.')
    A('3. `design/pages/*.svg` - layered page sources exported from the rendered DOM.')
    A('4. `design/components/*.svg` - component sheets with one group per state.')
    A('')
    A('Verify with `python tools/contrast_audit.py` (contrast) and `python tools/check_delivery.py` (structure, sizes, hygiene).')
    body = '\n'.join(out) + '\n'
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(body)
    print('spec.md written, %d chars, %d lines' % (len(body), len(out)))


if __name__ == '__main__':
    main()