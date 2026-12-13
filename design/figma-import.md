# Figma import (short version)

Full step-by-step guide: [`../docs/figma-import.md`](../docs/figma-import.md). This file is the copy that lives with the artwork so it travels with the SVG folder.

## What you import

`pages/*.svg` — one per page, 1:1 at page width, layered by section (`nav`, `hero`, `section-systems`, `section-cta`, `footer`, …). `components/*.svg` — seven sheets at 720 wide, one group per state. `tokens.json` — 22 colours, 12 type steps, spacing, radius, shadow, 12-column grid.

## Five steps

1. Figma → **Import** → pick the SVG → **Import as SVG**. Layers arrive as nested groups; do not ungroup.
2. Frame widths: 1440 for the five desktop pages, 390 for `home-mobile.svg`. Heights are the rendered page height (3397 / 2430 / 3187 / 2492 / 2833 and 1812).
3. Colours: `colors.*` → colour styles; text: `typography.scale[]` → text styles (`size`, `lineHeight`, `letterSpacing / size` as a percentage).
4. Effects: `shadow.1` card at rest, `shadow.2` hover, `shadow.3` instrument panel, `shadow.focus` keyboard ring. Radius: 2 controls, 4 cards, 999 tags.
5. Component sheets → select one state group → **Create component**; name it `Button / Primary / Default` etc., matching `components.md`.

## Verify

Compare with `../shots/full/*.png` at 1:1. Both come from the same markup, so any visual difference is an import scaling problem, not a design change.