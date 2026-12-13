# Component library

Seven component families, one sheet each, drawn from the same tokens as the pages. Every sheet is a layered SVG on a 720px canvas: one `<g id>` per state, live `<text>` for every label, and the token values printed next to the specimen.

| # | Component | File | States | Size | Tokens |
|---|-----------|------|--------|------|--------|
| 1 | Button | `design/components/button.svg` | 5: primary default, primary hover, primary focus, ghost, disabled | 168x48, radius 2, padding 0 24, label 15/600, touch 44 | `brand.primary` #0B6B78, `brand.primaryStrong` #084F5A, `neutral.line` #E1E7EB, `semantic.focusRing` #0E8FA5, `radius.xs` |
| 2 | Input | `design/components/input.svg` | 5: rest, focus, filled, error, disabled | 340x44, radius 2, padding 0 12, label 10 mono +14%, value 13.5 | `neutral.uiBorder` #7E8D99, `semantic.warning` #945522, `neutral.surfaceAlt` #F4F7F8, `spacing.2` 8 |
| 3 | Card | `design/components/card.svg` | 4: default, hover, selected, compact | 198x150 (compact 388x62), radius 4, padding 24, title 14/600, body 12 | `neutral.surface`, `neutral.line`, `brand.primarySoft` #EAF2F4, `shadow.2`, `spacing.5` 24 |
| 4 | Tag | `design/components/tag.svg` | 4: neutral, brand, warning, count | height 22, radius pill, padding 4 9, label 10 mono +6% | `neutral.line`, `brand.primary` #0B6B78, `brand.primarySoft`, `brand.emberSoft` #FBF1E7, `semantic.warning` #945522 |
| 5 | Nav | `design/components/nav.svg` | 3: desktop default (84), desktop scrolled (64), mobile (390, 64) | bar 84/64, logo 26, wordmark 12/600 +18%, links 12, CTA 104x36 | `neutral.surface`, `neutral.line`, `brand.primary`, `semantic.textStrong` |
| 6 | Footer | `design/components/footer.svg` | 3: desktop, compact/mobile, token swatches | ink band, 4 columns 1.6fr 1fr 1fr 1fr, base line 8 mono | `neutral.ink` #0A141C, `neutral.inkLine` #22343F, `semantic.textOnInk` #E6EDF1, `semantic.textOnInkMuted` #94A6B2 |
| 7 | ProductCard | `design/components/product-card.svg` | 4: default, hover, archived, anatomy reference | 232x296, thumb 204x104, radius 4, padding 14 | `neutral.surfaceAlt`, `neutral.line`, `brand.primary`, `semantic.textMuted` #647585 |

## State coverage

| Component | Default | Hover | Focus | Active / selected | Disabled | Error |
|-----------|---------|-------|-------|-------------------|----------|-------|
| Button | yes | yes | yes | primaryStrong background on press | yes | n/a |
| Input | yes | n/a | yes (2px ring) | filled | yes | yes |
| Card | yes | yes | n/a | selected border | n/a | n/a |
| Tag | yes | n/a | n/a | brand and count variants | n/a | warning variant |
| Nav | desktop + mobile | link underline | 2px ring on links and CTA | scrolled 64px bar | n/a | n/a |
| Footer | desktop | link colour to #E6EDF1 | ring on links | compact column | n/a | n/a |
| ProductCard | yes | yes | n/a | n/a | archived at 55% opacity | n/a |

## How to use the sheets

1. Each `<g id="...">` is one state; the id is `component-state` (`button-primary-hover`, `input-error`, `tag-warning`, `nav-desktop-scrolled`, `footer-compact`).
2. Sizes in the table are the rendered sizes at 1x. The sheets themselves are drawn on a 720px canvas so they can be dropped straight into a Figma frame and traced over.
3. Labels are `<text>` with the real font-size, weight and fill, so Figma keeps them editable after Import SVG. Convert each state group to a Component and attach the tokens in `design/tokens.json` as Colour and Text styles.
4. Contrast figures printed beside the specimens come from `tools/contrast_audit.py`; run it after any colour change.
