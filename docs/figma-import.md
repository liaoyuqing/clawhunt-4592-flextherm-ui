# Figma import guide

Figma is a licensed product and no seat was available on this project, so the file does not ship as a `.fig` document. What ships is the same information in a form Figma ingests losslessly: one layered SVG per page, one layered SVG per component family, and a token file that Figma's style system can be built from. Nothing is flattened into a bitmap and no text is outlined, so after import every string can be retyped and every block re-laid out.

## What is in the folder

```
design/
  tokens.json            15 colour tokens, type scale, spacing, radius, shadow, 12-col grid
  pages/                 6 page files, 1:1 at page width
    home.svg             1440 x 3397
    products.svg         1440 x 2430
    product-detail.svg   1440 x 3187
    cases.svg            1440 x 2492
    about-contact.svg    1440 x 2833
    home-mobile.svg      390 x 1812
  components/            7 component sheets, 720 wide
    button.svg input.svg card.svg tag.svg nav.svg footer.svg product-card.svg
  components.md          component table: states, sizes, token mapping
  figma-import.md        this file
```

## Layer structure inside every page SVG

The top-level group is the page, and each section is a named group directly under it, in reading order:

| Page | Top-level layers |
|------|------------------|
| `home.svg` | `page-home` > `nav`, `hero`, `section-systems`, `section-principle`, `section-cases`, `section-cta`, `footer` |
| `products.svg` | `page-products` > `nav`, `page-head`, `section-catalogue`, `section-services`, `section-cta`, `footer` |
| `product-detail.svg` | `page-product-detail` > `nav`, `hero-product`, `section-stage`, `section-glance`, `section-data`, `section-field`, `section-cta`, `footer` |
| `cases.svg` | `page-cases` > `nav`, `page-head`, `section-featured`, `section-index`, `section-aggregate`, `section-cta`, `footer` |
| `about-contact.svg` | `page-about-contact` > `nav`, `page-head`, `section-position`, `section-principles`, `section-contact`, `footer` |
| `home-mobile.svg` | `page-home-mobile` > `nav`, `hero`, `section-systems`, `section-kpi`, `section-cta`, `footer` |

Below a section the ids follow the class names in `site/`, numbered by sibling order, so `nav-link-1` … `nav-link-4`, `hero-actions-1`, `section-cases` etc. line up with the markup and with the screenshots. Every text node is a real `<text>` element carrying `font-family`, `font-size`, `font-weight`, `letter-spacing` and `fill`, so Figma holds it as editable text, not as paths.

## Import, page by page

1. New file, 1440 wide frame set. Create one page in Figma for each page SVG and one page called `Components`.
2. Drag `design/pages/home.svg` onto the canvas, or use **File > Import** and pick the SVG. Keep **Import as: SVG**. Figma converts the nested `<g>` elements into nested groups with the same names — do not ungroup.
3. Confirm the frame is 1440 wide. The exported height is the rendered page height (3397 for home), because the SVG is the full page, not the 1440x900 fold viewport. The 1440x900 crops live in `shots/desktop/` and are reference only.
4. Text: select a group, `Text` layer is editable. If a line needs a different width, retype it — the CSS in `site/assets/css/site.css` is the source of the wrap.
5. Repeat for the remaining pages. `home-mobile.svg` is 390 wide; put it in its own frame at 390.
6. Component sheets import the same way; they sit at 720 wide because they show states side by side rather than a 1440 layout.

## Build the styles from tokens

`design/tokens.json` is flat enough to paste into Figma's style dialog. Build them once in the Components page, then apply across all page frames.

| Figma style | Name it | From tokens.json |
|-------------|---------|------------------|
| Colour, solid | `brand/primary` | `colors.brand.primary` `#0B6B78` |
| Colour, solid | `brand/primaryStrong` | `colors.brand.primaryStrong` `#084F5A` |
| Colour, solid | `neutral/ink` | `colors.neutral.ink` `#0A141C` |
| Colour, solid | `neutral/surface` | `colors.neutral.surface` `#FFFFFF` |
| Colour, solid | `neutral/surfaceAlt` | `colors.neutral.surfaceAlt` `#F4F7F8` |
| Colour, solid | `neutral/line` | `colors.neutral.line` `#E1E7EB` |
| Colour, solid | `neutral/uiBorder` | `colors.neutral.uiBorder` `#7E8D99` |
| Colour, solid | `semantic/textStrong` | `colors.semantic.textStrong` `#101C24` |
| Colour, solid | `semantic/textBody` | `colors.semantic.textBody` `#3E5261` |
| Colour, solid | `semantic/textMuted` | `colors.semantic.textMuted` `#647585` |
| Colour, solid | `semantic/focusRing` | `colors.semantic.focusRing` `#0E8FA5` |
| Text | `display`, `h1`, `h1-hero`, `h2`, `h3`, `h4`, `lead`, `body`, `small`, `micro` | `typography.scale.*` (size, lineHeight, letterSpacing, weight) |

Type style values are in `typography.scale`, family stack in `typography.families`. Letter-spacing is stored in px; Figma wants a percentage, so divide by the size (`-2.05 / 64` = -3.2%, i.e. `-0.032em`). The type table in `docs/spec.md` already lists the em value for each step.

Effect styles: `shadow/1` = `shadow.1` (form card at rest), `shadow/2` = `shadow.2` (hover lift, floating chip), `shadow/3` = `shadow.3` (instrument panel in the hero), `shadow/focus` = `shadow.focus` (2 px white gap plus the 2 px `#0E8FA5` ring). Corner radius: `radius.xs` 2 for controls, `radius.sm` 4 for cards and panels, `radius.pill` 999 for tags; Figma's `Corner radius` field takes the number directly.

## Turn the sheets into Components

1. Open `button.svg` in Figma. The sheet shows the same control in its states; select one state's group (e.g. `btn-primary`) and **Create component** (`Ctrl+Alt+K`).
2. Rename variants to `Button / Primary / Default`, `Button / Primary / Hover`, `Button / Primary / Focus`, `Button / Ghost / Default`, `Button / Primary / Disabled`. If you prefer a variant set, select all states and **Combine as variants** with the property `state`.
3. Repeat per sheet: `input.svg` (default / focus / filled / error / disabled), `card.svg` (default / hover / selected / compact), `tag.svg` (neutral / positive / warning / on-ink), `nav.svg` (desktop / scrolled / mobile), `footer.svg` (desktop / compact), `product-card.svg` (default / hover / archived).
4. `design/components.md` lists the exact state names, sizes and token mapping for each of the seven families — keep the component names identical so the handoff matches the documents.
5. Instance the components into the page frames where the same control appears (the nav CTA, the buttons in each hero, the case cards, the footer). Fix overset text after instancing: instances inherit the SVG's measured line box, which is the visible state in the screenshots.

## Verify after import

- The pages should measure 1440 x (3397 / 2430 / 3187 / 2492 / 2833) and the mobile page 390 x 1812. If a frame is wider, `Preserve aspect ratio` changed the scale on import; re-import without it.
- Compare against `shots/full/*.png` at 1:1. Both come from the same HTML, so any visible difference is an import scaling error rather than a design difference.
- Use **File > Export** with PDF 1:1 or PNG 2x for a client-facing proof; the same exports exist already in `shots/desktop/` (2x, 2880 wide).

## If a Figma seat becomes available

The path is one-way and cheap: import the six page SVGs and seven component sheets as above, build the colour and text styles from `tokens.json`, then save a `.fig` copy back into `design/`. No rework of the HTML or the tokens is needed, because the SVGs are generated from the same markup and the tokens are the single source of truth for both.