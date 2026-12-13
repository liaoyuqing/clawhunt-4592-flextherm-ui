# Changelog

All entries describe the artwork in this repository. Dates are the working dates of the build.

## 2026-12-14 — delivery package

- Added `tools/check_delivery.py`: asserts screenshots, layered SVG source, tokens, recomputed contrast, component sheet count, site content hygiene and document presence; writes `docs/checks/check_delivery.log`.
- Added `tools/build_spec.py` and generated `docs/spec.md` from `design/tokens.json`, so the written spec cannot drift from the token values.
- Added `docs/figma-import.md` (full guide) and `design/figma-import.md` (copy that travels with the artwork).
- Replaced the placeholder address `name@hospital.org` with `name@hospital.example` in the contact form mock; rebuilt the input sheet.
- Added `viewport` meta tags to the four pages that lacked them.
- Added `README.md`, `SOLUTION.md`, `REVIEW.md`, `assets.json`, `.gitignore`.

## 2026-12-14 — spacing and consistency pass

- Rounded every 22px layout spacing to 24px (`site/assets/css/site.css`, `site/about.html`) and set `spacing.semantic.cardPadding` to 24, so every semantic spacing value is a multiple of 4.
- Named every page section with `data-layer` (nav, hero, section-*, footer) so the exported SVGs carry section-level layer names instead of generic wrapper ids.
- Re-exported the six page SVGs and recaptured all twelve screenshots.

## 2026-12-13 — contrast remediation

- `semantic.warning` moved from `#A9642A` to `#945522`: the old value measured 4.15:1 on the warm tint `#FBF1E7`, under the 4.5:1 text minimum. New value: 5.86:1 on white, 5.26:1 on the tint.
- Added `neutral.uiBorder` `#7E8D99` for interactive boundaries (3.41:1 on white, 3.17:1 on `#F4F7F8`). Input and ghost-button borders previously used `#C9D4DA` at 1.51:1, which failed the 3:1 non-text rule. `#C9D4DA` and `#E1E7EB` remain as decorative hairlines only.
- Applied the same change in `site/assets/css/site.css` (`--c-ui-border`) and in the component sheets.

## 2026-12-13 — component sheets

- Seven sheets rebuilt at a consistent 720 width: button 720x470, input 720x580, card 720x440, tag 720x330, nav 720x486, footer 720x580, product card 720x830.
- Fixed overlapping state labels on the nav, footer, card and product-card sheets and widened the input row pitch for the error helper.

## 2026-12-12 — first full build

- `design/tokens.json`, twelve-step type scale, 8pt spacing scale, 12-column grid, radius and shadow tokens.
- Five desktop pages plus the mobile home, built as static HTML/CSS with all artwork drawn in CSS and inline SVG.
- `tools/export_svg.mjs` (page to layered SVG), `tools/capture.mjs` (dsf 2 screenshots), `tools/build_components.py`.

## Revision rounds

Round 1 (structure): section order, page composition, type scale. Round 2 (finishing): spacing, colour weight, copy trimming, illustration treatment. One batch in, one batch of refreshed assets out, one entry appended here per round.