# ThermaCARE Medical - web design specification

Version 1.0.0 - one light theme - generated from `design/tokens.json`.

## 1. Visual concept

ThermaCARE sells thermal therapy and patient monitoring to clinical buyers, so the site is designed as an instrument rather than a brochure: a white, well-lit field where typography carries the argument, and a deep ink band wherever numbers appear - a live warming curve, a dose table, a multi-year case record. The palette pairs that ink with one cool teal that behaves like a status LED, and reserves a warm amber strictly for temperature accents and drift warnings: warm for data, cool for action. Layout follows a 12-column 1200px container with a 96px vertical rhythm, so each page reads as a sequence of distinct panels rather than a stack of identical blocks.

Three decisions shape the whole site:

1. **Ink data bands against a light editorial field.** Every measurement - the 36.8 C curve on the home hero, the nine-row technical table on the product page, the aggregate figures on the case page - sits on `neutral.ink` #0A141C, while prose stays on white. The reader always knows whether they are looking at documentation or at a reading, and the ink bands make the 96px rhythm visible at a glance.
2. **A monospaced metadata layer.** Eyebrows, SKUs, units, years and axis labels use the mono stack with positive tracking, while sentences use the sans stack. Procurement readers scan figures and engineers trust mono numerals with units; separating the two is what keeps the pages from reading like a generic marketing template.
3. **No web fonts, tight display tracking.** The system UI stack renders instantly with no network cost and no layout shift, which matters on hospital networks. Display sizes carry negative tracking (-0.032em at 64px) to stay optically tight, while body copy keeps a 1.63 line-height. The result is neutral and international rather than a stylised brand voice, which suits a company selling across regulatory markets.

## 2. Colour

Source: `design/tokens.json` > `colors`. Contrast values are measured by `tools/contrast_audit.py` (log: `docs/checks/contrast.log`).

| Token | Hex | RGB | Usage | Contrast |
|-------|-----|-----|-------|----------|
| **brand** | | | | |
| `brand.primary` | #0B6B78 | 11, 107, 120 | Primary actions, active nav, key figures | 6.20:1 on #FFFFFF |
| `brand.primaryStrong` | #084F5A | 8, 79, 90 | Hover / pressed state of primary | 9.23:1 on #FFFFFF |
| `brand.primarySoft` | #EAF2F4 | 234, 242, 244 | Tinted chips and icon plates | - |
| `brand.ember` | #A9642A | 169, 100, 42 | Graphic thermal accent and large figures; for small text on warm tints use semantic.warning | 4.62:1 on #FFFFFF |
| `brand.emberSoft` | #FBF1E7 | 251, 241, 231 | Warm tint behind figures | - |
| `brand.cyan` | #0E8FA5 | 14, 143, 165 | Graphic accent only, never body text | 3.82:1 on #FFFFFF |
| **neutral** | | | | |
| `neutral.ink` | #0A141C | 10, 20, 28 | Ink sections, primary text on light | - |
| `neutral.ink2` | #12222D | 18, 34, 45 | Raised surfaces on ink | - |
| `neutral.inkLine` | #22343F | 34, 52, 63 | Hairlines on ink | - |
| `neutral.surface` | #FFFFFF | 255, 255, 255 | Page and card surface | - |
| `neutral.surfaceAlt` | #F4F7F8 | 244, 247, 248 | Alternating section band | - |
| `neutral.line` | #E1E7EB | 225, 231, 235 | Hairline rules, card borders | - |
| `neutral.lineStrong` | #C9D4DA | 201, 212, 218 | Input borders, stronger dividers | - |
| `neutral.uiBorder` | #7E8D99 | 126, 141, 153 | Component boundary: input fields, ghost buttons (3:1 non-text rule) | 3.41:1 on #FFFFFF |
| **semantic** | | | | |
| `semantic.textStrong` | #101C24 | 16, 28, 36 | Headlines and body emphasis | 17.30:1 on #FFFFFF |
| `semantic.textBody` | #3E5261 | 62, 82, 97 | Body copy (AA at 16px) | 8.13:1 on #FFFFFF |
| `semantic.textMuted` | #647585 | 100, 117, 133 | Secondary meta, captions ≥14px | 4.75:1 on #FFFFFF |
| `semantic.textOnInk` | #E6EDF1 | 230, 237, 241 | Body copy on ink | 15.71:1 on ink |
| `semantic.textOnInkMuted` | #94A6B2 | 148, 166, 178 | Meta on ink | 7.40:1 on ink |
| `semantic.focusRing` | #0E8FA5 | 14, 143, 165 | 2px focus ring, offset 2px | - |
| `semantic.positive` | #0B6B78 | 11, 107, 120 | Positive metric in tables | - |
| `semantic.warning` | #945522 | 148, 85, 34 | Warning and drift text, including on the warm tint | 5.86:1 on #FFFFFF |

Rules:

- Body copy uses `semantic.textBody` #3E5261 on white (8.13:1) or on `neutral.surfaceAlt` (7.55:1). `semantic.textMuted` is only used at 14px and above.
- `brand.cyan` #0E8FA5 is a graphic accent only (3.82:1); it is never used for body copy.
- `semantic.warning` #945522 carries small warm text (5.26:1 on #FBF1E7); `brand.ember` #A9642A is reserved for graphics and large figures.
- Decorative hairlines (`neutral.line` #E1E7EB, `neutral.lineStrong` #C9D4DA) carry no information on their own. Every interactive boundary uses `neutral.uiBorder` #7E8D99 (3.41:1 on white).

## 3. Typography

Family: `typography.families.sans` = system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'Noto Sans', sans-serif

Mono: `typography.families.mono` = ui-monospace, SFMono-Regular, 'Cascadia Mono', 'Segoe UI Mono', Menlo, Consolas, monospace

Latin scale, measured on the 1440 canvas. Tracking is stored in px in the token file and shown here in em (px divided by size):

| Token | Size | Line height | Tracking | Weight | Usage |
|-------|------|-------------|----------|--------|-------|
| `display` | 64 | 65 | -0.032em | 600 | Home hero h1 |
| `h1` | 54 | 56 | -0.032em | 600 | Inner page h1 |
| `h1-hero` | 60 | 60 | -0.034em | 600 | Product hero |
| `h2` | 34 | 39 | -0.024em | 600 | Section heading |
| `h3` | 22 | 29 | -0.018em | 600 | Card heading |
| `h4` | 16 | 24 | 0 | 600 | Component heading |
| `lead` | 18 | 29 | 0 | 400 | Hero standfirst |
| `body` | 16 | 26 | 0 | 400 | Default paragraph |
| `small` | 14 | 22 | 0 | 400 | Card body, nav links |
| `micro` | 12 | 18 | +0.017em | 400 | Captions, footnotes |
| `eyebrow` | 11 | 16 | +0.200em | 500 | Mono eyebrow, uppercase |
| `metric` | 30 | 34 | -0.020em | 500 | Figure in trust row |

Chinese edition - the 中文站 adaptation, not part of the English page set:

| Token | Size | Line height | Weight | Note |
|-------|------|-------------|--------|------|
| display | 40 | 48 | 600 | 中文标题不加负字距 |
| h1 | 34 | 42 | 600 | |
| h2 | 28 | 38 | 600 | |
| h3 | 20 | 30 | 600 | |
| body | 16 | 28 | 400 | 1.75 行高，适合长段落 |
| small | 14 | 24 | 400 | 表格与说明文字 |
| micro | 12 | 20 | 400 | 版权与脚注 |

Chinese text keeps zero tracking, uses the same `system-ui` stack with Microsoft YaHei / PingFang SC / Noto Sans fallbacks, and never sets a weight below 400. Measure stays at 62 characters for prose and 52 for standfirsts; the Chinese edition sets 34 characters per line for body copy.

## 4. Spacing and grid

Base 4px. All layout spacing resolves to the 8pt grid (`spacing.grid`); 4px is allowed only for icon-level gaps.

| Step | Pixels |
|------|--------|
| `spacing.0` | 0 |
| `spacing.1` | 4 |
| `spacing.2` | 8 |
| `spacing.3` | 12 |
| `spacing.4` | 16 |
| `spacing.5` | 24 |
| `spacing.6` | 32 |
| `spacing.7` | 48 |
| `spacing.8` | 64 |
| `spacing.9` | 96 |
| `spacing.10` | 128 |

Semantic spacing: `inlineGap` 8 - `stackGap` 12 - `cardPadding` 24 - `cardPaddingLg` 28 - `sectionY` 96 - `sectionYMobile` 40 - `headerY` 84.

Grid: 12-column container of 1200px with 120px page margins and 24px gutters; each column is 76px (76 × 12 + 24 × 11 = 1,176 inside a 1,200 container.). Canvas 1440x900.

Mobile canvas: 390x844, 4 columns, 20px margins, 12px gutters.

## 5. Radius and elevation

| Token | Value | Usage |
|-------|-------|-------|
| `radius.xs` | 2 | Buttons, inputs, small plates |
| `radius.sm` | 4 | Cards, panels, image frames |
| `radius.md` | 8 | Modal / sheet |
| `radius.pill` | 999 | Tags and chips |
| `radius.circle` | 9999 | Status dots, control knobs |

| Token | Value | Usage |
|-------|-------|-------|
| `shadow.1` | 0 1px 2px rgba(10,20,28,.06), 0 1px 1px rgba(10,20,28,.04) | Form card at rest |
| `shadow.2` | 0 18px 40px -24px rgba(10,20,28,.35), 0 2px 8px rgba(10,20,28,.06) | Hover lift, floating chip |
| `shadow.3` | 0 40px 80px -40px rgba(10,20,28,.5) | Instrument panel in hero |
| `shadow.focus` | 0 0 0 2px #FFFFFF, 0 0 0 4px #0E8FA5 | Keyboard focus ring |

## 6. Components

One layered SVG per family in `design/components/`, one `<g id>` per state, sizes matched to `site/assets/css/site.css`.

| Component | Size | Padding | Type | States |
|-----------|------|---------|------|--------|
| Button | 168x48, radius 2 | 0 24 | 15/600 | default, hover (#084F5A), focus (2px ring), ghost, disabled |
| Input | 340x44, radius 2 | 0 12 | label 10 mono +14%, value 13.5 | rest, focus, filled, error, disabled |
| Nav | 84 desktop; 64 scrolled and mobile | 0 24 | links 14, wordmark 12/600 +18% | desktop default, desktop scrolled, mobile 390 |
| Card | 198x150, radius 4 | 22 | title 14/600, body 12 | default, hover, selected, compact |
| ProductCard | 232x296, radius 4 | 14 | title 15/600, index 8.5 mono | default, hover, archived |
| Tag | height 22, radius pill | 4 9 | 10 mono +6% | neutral, brand, warning, count |
| Footer | ink band, four columns | 64 top | headers 8 mono, links 12.5 | desktop, compact/mobile |

Interaction: hover transitions are 150ms ease-out and move at most 2px; the only looping animation is the 1Hz live dot on the home hero. Focus is a 2px `semantic.focusRing` ring at a 2px offset and is never removed.

## 7. Responsive behaviour

| Breakpoint | Width | Layout |
|------------|-------|--------|
| mobile | 390 | 4 columns, 20px margins, display 34, stacked hero, horizontal system cards, 2x2 KPI grid |
| tablet | 768 | 8-column adaptation; section rhythm drops to 64px |
| laptop | 1280 | 1200 container, 12 columns, full desktop composition |
| desktop | 1440 | design canvas: 1200 column area, hero 640/496 split |
| wide | 1680 | container stays 1200, margins grow |

Mobile type scaling: display 64 to 34, h1 54 to 30, h2 34 to 24, body 16 to 15, lead 18 to 16. Every interactive target is at least 44x44: buttons are 48 high, the mobile burger is a 40px glyph inside a 44px hit area, and tag rows keep 44px height even though the pill is 22px.

## 8. Accessibility

- Text contrast minimum 4:1. Measured worst text pair in the palette is 4.62:1 (`brand.ember` on white); `semantic.warning` on white is 5.86:1.
- Non-text contrast minimum 3:1. Measured worst interactive boundary is 3.17:1 (`neutral.uiBorder` on `surfaceAlt`).
- Focus ring: `shadow.focus` = 0 0 0 2px #FFFFFF, 0 0 0 4px #0E8FA5; visible on every interactive element and never removed.
- Form fields always keep a visible label above the input; placeholder text is never the only label.
- Heading order is one h1 per page, h2 per section, h3 inside cards; the mobile nav is a native button with aria-expanded.
- Motion: no parallax, no autoplay, no looping animation except the 1Hz live dot; hover effects are a 2px lift at 150ms.

## 9. Source of truth

1. `design/tokens.json` - the only place values are defined.
2. `site/assets/css/site.css` - the token set expressed as CSS variables and consumed by the six pages.
3. `design/pages/*.svg` - layered page sources exported from the rendered DOM.
4. `design/components/*.svg` - component sheets with one group per state.

Verify with `python tools/contrast_audit.py` (contrast) and `python tools/check_delivery.py` (structure, sizes, hygiene).
