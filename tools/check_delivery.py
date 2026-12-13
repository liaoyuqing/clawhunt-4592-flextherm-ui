#!/usr/bin/env python3
"""Delivery self-check for ClawHunt order #4592 (ThermaCARE Medical site redesign).

Runs entirely on the Python standard library (PIL is not required: PNG sizes are
read from the IHDR chunk). Every threshold below is hard-coded here on purpose:
the script must not read its own pass criteria out of the documents it checks.
Exit code 0 means every assertion passed. The log is written to
docs/checks/check_delivery.log next to this folder.
"""

import glob
import json
import os
import re
import struct
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_PATH = os.path.join(ROOT, "docs", "checks", "check_delivery.log")

TEXT_MIN = 4.5
NON_TEXT_MIN = 3.0
HEX_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")

lines = []
failures = []


def emit(text=""):
    lines.append(text)
    print(text)


def ok(msg):
    emit("PASS  " + msg)


def bad(msg):
    failures.append(msg)
    emit("FAIL  " + msg)


def rel(path):
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def srgb(channel):
    c = channel / 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_value):
    r = int(hex_value[1:3], 16)
    g = int(hex_value[3:5], 16)
    b = int(hex_value[5:7], 16)
    return 0.2126 * srgb(r) + 0.7152 * srgb(g) + 0.0722 * srgb(b)


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def read_text(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


# ---------------------------------------------------------------- screenshots
emit("1. screenshots")
DESKTOP_PAGES = ["home", "products", "product-detail", "cases", "about-contact"]

for name in DESKTOP_PAGES:
    path = os.path.join(ROOT, "shots", "desktop", name + "-1440x900.png")
    if not os.path.isfile(path):
        bad("missing screenshot shots/desktop/%s-1440x900.png" % name)
        continue
    w, h = png_size(path)
    if (w, h) == (2880, 1800):
        ok("shots/desktop/%s-1440x900.png is %dx%d (1440x900 at dsf 2)" % (name, w, h))
    else:
        bad("shots/desktop/%s-1440x900.png is %dx%d, expected 2880x1800" % (name, w, h))

mobile = os.path.join(ROOT, "shots", "mobile", "home-mobile-390x844.png")
if not os.path.isfile(mobile):
    bad("missing screenshot shots/mobile/home-mobile-390x844.png")
else:
    w, h = png_size(mobile)
    if (w, h) == (780, 1688):
        ok("shots/mobile/home-mobile-390x844.png is %dx%d (390x844 at dsf 2)" % (w, h))
    else:
        bad("shots/mobile/home-mobile-390x844.png is %dx%d, expected 780x1688" % (w, h))

# ------------------------------------------------------------- page SVG source
emit("")
emit("2. layered page source (design/pages)")
PAGE_SPECS = {
    "home": dict(width=1440, layers=["nav", "hero", "section-systems", "section-principle", "section-cases", "section-cta", "footer"]),
    "products": dict(width=1440, layers=["nav", "page-head", "section-catalogue", "section-services", "section-cta", "footer"]),
    "product-detail": dict(width=1440, layers=["nav", "hero-product", "section-stage", "section-glance", "section-data", "section-field", "section-cta", "footer"]),
    "cases": dict(width=1440, layers=["nav", "page-head", "section-featured", "section-index", "section-aggregate", "section-cta", "footer"]),
    "about-contact": dict(width=1440, layers=["nav", "page-head", "section-position", "section-principles", "section-contact", "footer"]),
    "home-mobile": dict(width=390, layers=["nav", "hero", "section-systems", "section-kpi", "section-cta", "footer"]),
}
svg_heights = {}

for name, spec in PAGE_SPECS.items():
    path = os.path.join(ROOT, "design", "pages", name + ".svg")
    if not os.path.isfile(path):
        bad("missing page source design/pages/%s.svg" % name)
        continue
    try:
        tree = ET.parse(path)
    except ET.ParseError as exc:
        bad("design/pages/%s.svg is not well-formed XML: %s" % (name, exc))
        continue
    root = tree.getroot()
    width = root.get("width", "")
    height = root.get("height", "")
    view_box = (root.get("viewBox") or "").split()
    if not width.isdigit() or int(width) != spec["width"]:
        bad("design/pages/%s.svg width is %r, expected %d" % (name, width, spec["width"]))
    if not height.isdigit():
        bad("design/pages/%s.svg has no numeric height attribute" % name)
    else:
        svg_heights[name] = int(height)
    if len(view_box) != 4 or view_box[2] != width:
        bad("design/pages/%s.svg viewBox %r does not match its width %r" % (name, root.get("viewBox"), width))
    groups = root.iter("{http://www.w3.org/2000/svg}g")
    group_ids = [g.get("id") for g in groups]
    groups_total = sum(1 for _ in root.iter("{http://www.w3.org/2000/svg}g"))
    texts = [t for t in root.iter("{http://www.w3.org/2000/svg}text")]
    empty_texts = [t for t in texts if not "".join(t.itertext()).strip()]
    missing = [layer for layer in spec["layers"] if layer not in group_ids]
    if groups_total < 6:
        bad("design/pages/%s.svg has %d groups, need at least 6" % (name, groups_total))
    if missing:
        bad("design/pages/%s.svg is missing named layers: %s" % (name, ", ".join(missing)))
    if len(texts) < 20:
        bad("design/pages/%s.svg has %d text nodes, need at least 20 editable strings" % (name, len(texts)))
    if empty_texts:
        bad("design/pages/%s.svg has %d empty text nodes" % (name, len(empty_texts)))
    if not missing and groups_total >= 6 and len(texts) >= 20 and not empty_texts:
        ok("design/pages/%s.svg %s x %s, %d groups, %d text nodes, %d named sections" % (name, width, height, groups_total, len(texts), len(spec["layers"])))

# full-page crops must be exactly twice the SVG height
for name in DESKTOP_PAGES:
    path = os.path.join(ROOT, "shots", "full", name + "-full.png")
    if not os.path.isfile(path):
        bad("missing full-page screenshot shots/full/%s-full.png" % name)
        continue
    w, h = png_size(path)
    expect = svg_heights.get(name)
    if expect is None:
        bad("cannot cross-check shots/full/%s-full.png: page SVG height unknown" % name)
    elif w != 2880 or abs(h - expect * 2) > 2:
        bad("shots/full/%s-full.png is %dx%d, expected 2880x%d (2x the %dpx page)" % (name, w, h, expect * 2, expect))
    else:
        ok("shots/full/%s-full.png is %dx%d, matches the %dpx page at dsf 2" % (name, w, h, expect))

path = os.path.join(ROOT, "shots", "full", "home-mobile-full.png")
if not os.path.isfile(path):
    bad("missing full-page screenshot shots/full/home-mobile-full.png")
else:
    w, h = png_size(path)
    expect = svg_heights.get("home-mobile")
    if expect is None or w != 780 or abs(h - expect * 2) > 2:
        bad("shots/full/home-mobile-full.png is %dx%d, expected 780x%d" % (w, h, (expect or 0) * 2))
    else:
        ok("shots/full/home-mobile-full.png is %dx%d, matches the %dpx mobile page at dsf 2" % (w, h, expect))

# --------------------------------------------------------------------- tokens
emit("")
emit("3. design tokens (design/tokens.json)")
tokens_path = os.path.join(ROOT, "design", "tokens.json")
tokens = None
if not os.path.isfile(tokens_path):
    bad("missing design/tokens.json")
else:
    try:
        tokens = json.loads(read_text(tokens_path))
    except ValueError as exc:
        bad("design/tokens.json is not valid JSON: %s" % exc)

if tokens is not None:
    required = ["colors", "typography", "spacing", "radius", "shadow", "grid"]
    absent = [key for key in required if key not in tokens]
    if absent:
        bad("design/tokens.json is missing groups: %s" % ", ".join(absent))
    else:
        ok("design/tokens.json has the required groups: %s" % ", ".join(required))

    colours = []

    def walk_colours(node, trail):
        for key, value in node.items():
            if isinstance(value, dict) and "value" in value:
                colours.append((trail + "." + key, value["value"]))
            elif isinstance(value, dict):
                walk_colours(value, trail + "." + key)

    walk_colours(tokens.get("colors", {}), "colors")
    invalid = [(name, value) for name, value in colours if not HEX_RE.match(str(value))]
    if len(colours) < 12:
        bad("design/tokens.json declares only %d colours, expected at least 12" % len(colours))
    elif invalid:
        bad("design/tokens.json has non-hex colour values: %s" % invalid[:4])
    else:
        ok("design/tokens.json declares %d colours, all six-digit hex" % len(colours))

    scale = tokens.get("spacing", {}).get("scale", {})
    if not scale:
        bad("design/tokens.json has no spacing.scale")
    else:
        bad_steps = [(k, v) for k, v in scale.items() if not isinstance(v, int) or v % 4 != 0]
        small = [(k, v) for k, v in scale.items() if isinstance(v, int) and v != 0 and v < 8 and k != "1"]
        if bad_steps:
            bad("spacing.scale steps are not multiples of 4: %s" % bad_steps)
        elif small:
            bad("spacing.scale steps below the 8pt grid: %s" % small)
        else:
            ok("spacing.scale has %d steps, every one a multiple of 4 (8pt grid, 4px icon allowance)" % len(scale))

        semantic = tokens.get("spacing", {}).get("semantic", {})
        broken = [(k, v) for k, v in semantic.items() if not isinstance(v, int) or v % 4 != 0]
        if broken:
            bad("spacing.semantic values are not multiples of 4: %s" % broken)
        else:
            ok("spacing.semantic has %d layout values, all multiples of 4" % len(semantic))

    grid = tokens.get("grid", {})
    columns = grid.get("columns", {}).get("count")
    if columns != 12:
        bad("grid.columns.count is %r, expected 12" % columns)
    else:
        ok("grid is 12 columns over a %spx container (%spx canvas, %spx margin, %spx gutter)" % (grid.get("container", {}).get("width"), grid.get("canvas", {}).get("width"), grid.get("container", {}).get("margin"), grid.get("container", {}).get("gutter")))

    step = tokens.get("typography", {}).get("scale", [])
    if not isinstance(step, list) or len(step) < 8:
        bad("typography.scale holds %r steps, expected a list of at least 8" % (len(step) if isinstance(step, list) else step))
    else:
        broken = [v.get("token", "?") for v in step if not all(field in v for field in ("token", "size", "lineHeight", "weight", "letterSpacing"))]
        if broken:
            bad("typography.scale steps missing token/size/lineHeight/weight/letterSpacing: %s" % broken)
        else:
            ok("typography.scale has %d steps with size, lineHeight, weight and letterSpacing" % len(step))

# ------------------------------------------------------------------- contrast
emit("")
emit("4. contrast (recomputed here from the token hex values)")


def colour(name):
    node = tokens
    for part in name.split("."):
        node = node[part]
    return node


TEXT_PAIRS = [
    ("semantic.textStrong", "neutral.surface"),
    ("semantic.textBody", "neutral.surface"),
    ("semantic.textBody", "neutral.surfaceAlt"),
    ("semantic.textMuted", "neutral.surface"),
    ("semantic.textOnInk", "neutral.ink"),
    ("semantic.textOnInkMuted", "neutral.ink"),
    ("semantic.warning", "brand.emberSoft"),
]
NON_TEXT_PAIRS = [
    ("neutral.uiBorder", "neutral.surface"),
    ("neutral.uiBorder", "neutral.surfaceAlt"),
]

if tokens is not None:
    worst_text = 99.0
    for fg, bg in TEXT_PAIRS:
        fg_hex = colour("colors." + fg)["value"]
        bg_hex = colour("colors." + bg)["value"]
        value = contrast(fg_hex, bg_hex)
        worst_text = min(worst_text, value)
        if value < TEXT_MIN:
            bad("%s %s on %s %s is %.2f:1, below %.2f:1" % (fg, fg_hex, bg, bg_hex, value, TEXT_MIN))
        else:
            ok("%s %s on %s %s is %.2f:1 (text minimum %.2f:1)" % (fg, fg_hex, bg, bg_hex, value, TEXT_MIN))

    worst_non_text = 99.0
    for fg, bg in NON_TEXT_PAIRS:
        fg_hex = colour("colors." + fg)["value"]
        bg_hex = colour("colors." + bg)["value"]
        value = contrast(fg_hex, bg_hex)
        worst_non_text = min(worst_non_text, value)
        if value < NON_TEXT_MIN:
            bad("%s %s on %s %s is %.2f:1, below %.2f:1" % (fg, fg_hex, bg, bg_hex, value, NON_TEXT_MIN))
        else:
            ok("%s %s on %s %s is %.2f:1 (non-text minimum %.2f:1)" % (fg, fg_hex, bg, bg_hex, value, NON_TEXT_MIN))

    emit("      worst text pair %.2f:1, worst non-text pair %.2f:1" % (worst_text, worst_non_text))

    # the values quoted in the token file must match this recomputation
    claimed = [
        ("colors.semantic.textBody", "colors.neutral.surface", "contrastOnSurface"),
        ("colors.semantic.textStrong", "colors.neutral.surface", "contrastOnSurface"),
        ("colors.semantic.textOnInk", "colors.neutral.ink", "contrastOnInk"),
    ]
    drift = []
    for fg, bg, field in claimed:
        fg_hex = colour(fg)["value"]
        bg_hex = colour(bg)["value"]
        stated = colour(fg).get(field)
        actual = contrast(fg_hex, bg_hex)
        if stated is None or abs(float(stated) - actual) > 0.06:
            drift.append((fg, stated, round(actual, 2)))
    if drift:
        bad("token contrast annotations disagree with this script: %s" % drift)
    else:
        ok("token contrast annotations agree with this script within 0.06")

    spec = os.path.join(ROOT, "docs", "spec.md")
    if not os.path.isfile(spec):
        bad("missing docs/spec.md")
    else:
        body = read_text(spec)
        body_hex = colour("colors.semantic.textBody")["value"]
        surface_hex = colour("colors.neutral.surface")["value"]
        if body_hex in body and surface_hex in body:
            ok("docs/spec.md quotes the body text colour %s and the surface %s checked above" % (body_hex, surface_hex))
        else:
            bad("docs/spec.md does not quote %s and %s, so the document and the tokens have drifted" % (body_hex, surface_hex))

# ----------------------------------------------------------------- components
emit("")
emit("5. component library (design/components)")
component_dir = os.path.join(ROOT, "design", "components")
component_files = sorted(glob.glob(os.path.join(component_dir, "*.svg")))
if len(component_files) != 7:
    bad("design/components holds %d SVG sheets, expected 7" % len(component_files))
else:
    ok("design/components holds 7 component sheets")

for path in component_files:
    name = os.path.basename(path)
    try:
        tree = ET.parse(path)
    except ET.ParseError as exc:
        bad("design/components/%s is not well-formed XML: %s" % (name, exc))
        continue
    root = tree.getroot()
    texts = list(root.iter("{http://www.w3.org/2000/svg}text"))
    groups = list(root.iter("{http://www.w3.org/2000/svg}g"))
    if not texts:
        bad("design/components/%s has no text nodes, so its states cannot be labelled" % name)
    elif len(groups) < 3:
        bad("design/components/%s has %d groups, expected one per state" % (name, len(groups)))
    else:
        ok("design/components/%s %sx%s, %d text nodes, %d groups" % (name, root.get("width"), root.get("height"), len(texts), len(groups)))

md_path = os.path.join(ROOT, "design", "components.md")
documented = {}
if not os.path.isfile(md_path):
    bad("missing design/components.md")
else:
    for line in read_text(md_path).splitlines():
        if not line.startswith("|") or "design/components/" not in line:
            continue
        match = re.search(r"design/components/([a-z0-9-]+)\.svg", line)
        if not match:
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        states = [part.strip() for part in cells[2].split("/") if part.strip()] if len(cells) > 2 else []
        documented[match.group(1) + ".svg"] = len(states)

on_disk = set(os.path.basename(path) for path in component_files)
if set(documented) != on_disk:
    bad("design/components.md documents %s but the folder holds %s" % (sorted(documented), sorted(on_disk)))
else:
    ok("design/components.md documents exactly the 7 sheets on disk")
    thin = [name for name, count in documented.items() if count < 3]
    if thin:
        bad("these sheets document fewer than 3 states: %s" % thin)
    else:
        ok("every sheet documents at least 3 states (smallest: %s)" % min(documented.items(), key=lambda item: item[1])[0])

# -------------------------------------------------------------- site + honesty
emit("")
emit("6. site pages and content hygiene")
html_files = sorted(glob.glob(os.path.join(ROOT, "site", "*.html")))
if len(html_files) != 6:
    bad("site/ holds %d HTML pages, expected 6" % len(html_files))
for path in html_files:
    name = rel(path)
    html = read_text(path)
    if "site.css" not in html:
        bad("%s does not link the stylesheet" % name)
        continue
    css = re.search(r"assets/css/site\.css", html)
    if not css or not os.path.isfile(os.path.join(ROOT, "site", "assets", "css", "site.css")):
        bad("%s links a stylesheet that does not exist" % name)
        continue
    if not re.search(r"<meta[^>]+viewport", html, re.I):
        bad("%s has no viewport meta tag" % name)
        continue
    layers = len(re.findall(r"data-layer=", html))
    if layers < 5:
        bad("%s has %d data-layer sections, expected at least 5" % (name, layers))
        continue
    ok("%s links site.css, declares a viewport and names %d sections" % (name, layers))

FORBIDDEN_PHRASES = ["flextherm", "lorem ipsum", "todo:", "fixme", "xxx"]
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)")
ALLOWED_TLDS = (".example", ".invalid", ".test", ".localhost")
MOBILE_RE = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")
IP_RE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")

scanned = 0
problems = []
for folder in ("site", "design"):
    for path in glob.glob(os.path.join(ROOT, folder, "**", "*"), recursive=True):
        if not os.path.isfile(path) or os.path.splitext(path)[1].lower() not in (".html", ".css", ".js", ".json", ".svg"):
            continue
        scanned += 1
        text = read_text(path)
        lower = text.lower()
        for phrase in FORBIDDEN_PHRASES:
            if phrase in lower:
                problems.append("%s contains %r" % (rel(path), phrase))
        for match in EMAIL_RE.finditer(text):
            domain = match.group(0).split("@")[1].lower()
            if not domain.endswith(ALLOWED_TLDS):
                problems.append("%s has the non-placeholder email %r" % (rel(path), match.group(0)))
        for match in MOBILE_RE.finditer(text):
            problems.append("%s has an 11-digit mobile number %r" % (rel(path), match.group(0)))
        for match in IP_RE.finditer(text):
            problems.append("%s has a bare IP address %r" % (rel(path), match.group(0)))

if problems:
    for line in problems[:12]:
        bad(line)
else:
    ok("%d site and design files scanned: no client name, no lorem ipsum, no real email, phone or IP" % scanned)

# ------------------------------------------------------------------ documents
emit("")
emit("7. delivery documents")
DOCS = [
    ("README.md", None),
    ("SOLUTION.md", 9000),
    ("CHANGELOG.md", None),
    ("REVIEW.md", None),
    ("assets.json", None),
    ("session-id.txt", None),
    ("docs/spec.md", None),
    ("docs/figma-import.md", None),
    ("design/figma-import.md", None),
    ("design/components.md", None),
    ("design/tokens.json", None),
]
for name, limit in DOCS:
    path = os.path.join(ROOT, name)
    if not os.path.isfile(path):
        bad("missing %s" % name)
        continue
    text = read_text(path)
    if len(text.strip()) < 32:
        bad("%s is effectively empty (%d chars)" % (name, len(text.strip())))
        continue
    if limit and len(text) > limit:
        bad("%s is %d chars, over the %d limit" % (name, len(text), limit))
        continue
    ok("%s present (%d chars)" % (name, len(text)))

assets_path = os.path.join(ROOT, "assets.json")
if os.path.isfile(assets_path):
    try:
        assets = json.loads(read_text(assets_path))
        entry = assets[0]
        if not isinstance(assets, list) or entry.get("kind") != "github_repo" or not entry.get("url", "").startswith("https://github.com/"):
            bad("assets.json is not a JSON array whose first entry is a github_repo with an https url")
        else:
            ok("assets.json lists %d asset(s), first is github_repo %s" % (len(assets), entry["url"]))
    except (ValueError, KeyError, IndexError) as exc:
        bad("assets.json cannot be read as an asset array: %s" % exc)

# --------------------------------------------------------------------- report
emit("")
emit("-" * 72)
if failures:
    emit("RESULT: FAIL (%d assertion(s) failed)" % len(failures))
else:
    emit("RESULT: PASS (all assertions passed)")
emit("checked from %s" % ROOT)

os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
with open(LOG_PATH, "w", encoding="utf-8", newline="\n") as fh:
    fh.write("\n".join(lines) + "\n")

sys.exit(1 if failures else 0)