#!/usr/bin/env python3
"""Build the component library sheets in design/components/.

Every sheet is a layered SVG: one <g id> per state, semantic ids, live <text>,
and the token values printed next to the specimen so the sheet doubles as spec.
Run:  python tools/build_components.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'design', 'components')

INK = '#101C24'; BODY = '#3E5261'; MUTED = '#647585'; LINE = '#E1E7EB'; LINE2 = '#C9D4DA'
PRI = '#0B6B78'; PRIS = '#084F5A'; SOFT = '#EAF2F4'; EMBER = '#A9642A'; EMBERS = '#FBF1E7'
SURF = '#FFFFFF'; ALT = '#F4F7F8'; DARK = '#0A141C'; DARK2 = '#12222D'; DARKLINE = '#22343F'; ONINK = '#E6EDF1'
UIB = '#7E8D99'; WARN = '#945522'
SANS = "system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif"
MONO = "ui-monospace,Consolas,monospace"

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def rect(x, y, w, h, fill, rx=0, stroke=None, sw=1, op=None, dash=None):
    a = ['x="%g"' % x, 'y="%g"' % y, 'width="%g"' % w, 'height="%g"' % h, 'fill="%s"' % fill]
    if rx: a.append('rx="%g"' % rx)
    if stroke: a.append('stroke="%s" stroke-width="%g"' % (stroke, sw))
    if op is not None: a.append('opacity="%g"' % op)
    if dash: a.append('stroke-dasharray="%s"' % dash)
    return '<rect %s/>' % ' '.join(a)

def line(x1, y1, x2, y2, stroke=LINE, sw=1):
    return '<path d="M%g %gH%g" stroke="%s" stroke-width="%g"/>' % (x1, y1, x2, stroke, sw) if y1 == y2 else \
           '<path d="M%g %gL%g %g" stroke="%s" stroke-width="%g"/>' % (x1, y1, x2, y2, stroke, sw)

def text(x, y, s, size=13, fill=BODY, weight=400, ls=0, anchor='start', mono=False, op=None):
    fam = MONO if mono else SANS
    extra = ''
    if ls: extra += ' letter-spacing="%g"' % ls
    if anchor != 'start': extra += ' text-anchor="%s"' % anchor
    if op is not None: extra += ' opacity="%g"' % op
    return '<text x="%g" y="%g" font-family="%s" font-size="%g" font-weight="%d" fill="%s"%s>%s</text>' % (
        x, y, fam, size, weight, fill, extra, esc(s))

def head(name, note, h):
    out = [rect(0, 0, 720, h, SURF),
           text(28, 42, name, 22, INK, 600, -0.4),
           text(28, 64, note, 11, MUTED, 400, 0, 'start', True),
           line(28, 84, 692, 84)]
    return out

def state_label(y, key, note):
    return [text(28, y + 4, key, 10, PRI, 500, 0.6, 'start', True),
            text(28, y + 18, note, 10.5, MUTED, 400, 0)]

def svg(name, title, h, body):
    doc = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<!-- ThermaCARE Medical component sheet: %s (%s) -->' % (name, title),
           '<svg xmlns="http://www.w3.org/2000/svg" width="720" height="%d" viewBox="0 0 720 %d">' % (h, h),
           '  <title>%s</title>' % esc(name)]
    doc += ['  ' + b for b in body]
    doc += ['</svg>', '']
    with open(os.path.join(OUT, name + '.svg'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(doc))
    return h

os.makedirs(OUT, exist_ok=True)
built = []

# ---------------------------------------------------------------- button
def button():
    h = 470
    b = head('Button', 'PRIMARY / GHOST / DARK · 48px height · radius 2 · 24px padding · label 15/600', h)
    rows = [
        ('btn-primary-default', 'PRIMARY · DEFAULT', 'bg #0B6B78 · label #FFFFFF · 6.20:1'),
        ('btn-primary-hover', 'PRIMARY · HOVER', 'bg #084F5A · geometry unchanged · 150ms ease-out'),
        ('btn-primary-focus', 'PRIMARY · FOCUS', 'ring 2px #0E8FA5 at 2px offset, never removed'),
        ('btn-ghost-default', 'GHOST · DEFAULT', 'border #7E8D99 3.41:1 · label #101C24'),
        ('btn-disabled', 'PRIMARY · DISABLED', 'bg #E1E7EB · label #647585 · not focusable'),
    ]
    y = 112
    for gid, title, note in rows:
        b += ['<g id="%s">' % gid]
        b += state_label(y, title, note)
        bx, by = 300, y - 26
        if gid == 'btn-primary-default':
            b += [rect(bx, by, 168, 48, PRI, 2), text(bx + 84, by + 29, 'Book a briefing', 15, SURF, 600, 0, 'middle')]
        elif gid == 'btn-primary-hover':
            b += [rect(bx, by, 168, 48, PRIS, 2), text(bx + 84, by + 29, 'Book a briefing', 15, SURF, 600, 0, 'middle')]
        elif gid == 'btn-primary-focus':
            b += [rect(bx - 4, by - 4, 176, 56, 'none', 4, '#0E8FA5', 2), rect(bx, by, 168, 48, PRI, 2),
                  text(bx + 84, by + 29, 'Book a briefing', 15, SURF, 600, 0, 'middle')]
        elif gid == 'btn-ghost-default':
            b += [rect(bx, by, 168, 48, 'none', 2, UIB), text(bx + 84, by + 29, 'Explore systems', 15, INK, 600, 0, 'middle')]
        else:
            b += [rect(bx, by, 168, 48, LINE, 2), text(bx + 84, by + 29, 'Request a demo', 15, MUTED, 600, 0, 'middle')]
        b += ['</g>']
        b += [line(28, y + 44, 692, y + 44, LINE)]
        y += 68
    b += ['<g id="btn-annotation">',
          text(28, 452, 'TOUCH 168x48 · MIN TARGET 44 · ICON GAP 10 · TRANSITION 150ms ease-out', 9.5, MUTED, 400, 0.5, 'start', True),
          '</g>']
    return svg('button', 'action button', h, b)

# ---------------------------------------------------------------- input
def field(x, y, w, label, value, state):
    out = ['<g id="input-%s">' % state]
    out += [text(x, y - 8, label, 10, MUTED, 500, 1.2, 'start', True)]
    if state == 'focus':
        out += [rect(x - 3, y + 3, w + 6, 50, 'none', 3, '#0E8FA5', 2)]
    if state == 'error':
        border = WARN
    elif state == 'disabled':
        border = LINE
    else:
        border = UIB
    fill = ALT if state == 'disabled' else SURF
    out += [rect(x, y, w, 44, fill, 2, border)]
    color = MUTED if state in ('rest', 'disabled') else INK
    out += [text(x + 12, y + 27, value, 13.5, color)]
    if state == 'filled':
        out += [text(x + w - 12, y + 27, '✓', 12, PRI, 400, 0, 'end')]
    if state == 'error':
        out += [text(x, y + 62, 'Enter a work email address', 10, WARN)]
    out += ['</g>']
    return out

def inputs():
    h = 580
    b = head('Input', 'TEXT FIELD · 44px height · radius 2 · label 10px mono · helper 10px', h)
    specs = [
        ('rest', 'REST', 'border #7E8D99 3.41:1 · placeholder #647585'),
        ('focus', 'FOCUS', 'border #0E8FA5 + 2px ring, label stays put'),
        ('filled', 'FILLED', 'label #101C24 · success tick #0B6B78'),
        ('error', 'ERROR', 'border & helper #945522 · message 5.86:1'),
        ('disabled', 'DISABLED', 'bg #F4F7F8 · text #647585'),
    ]
    y = 128
    for key, title, note in specs:
        b += state_label(y - 4, title, note)
        b += field(300, y, 340, 'WORK EMAIL', 'name@hospital.example', key)
        b += [line(28, y + 84, 692, y + 84, LINE)]
        y += 92
    b += ['<g id="input-annotation">',
          text(28, 562, 'LABEL 10px MONO UPPERCASE · GAP 8 · PADDING 12 · TOUCH 44', 9.5, MUTED, 400, 0.5, 'start', True),
          '</g>']
    return svg('input', 'text field', h, b)

# ---------------------------------------------------------------- card
def card(x, y, w, hh, state, label):
    out = ['<g id="%s">' % label]
    if state == 'selected':
        out += [rect(x - 2, y - 2, w + 4, hh + 4, 'none', 4, PRI, 1.5)]
    fill = ALT if state == 'hover' else SURF
    out += [rect(x, y, w, hh, fill, 4, PRI if state == 'selected' else LINE)]
    out += [text(x + 18, y + 30, 'WARMCARE 300', 13, INK, 600)]
    out += [text(x + 18, y + 52, 'Forced-air warming with', 11.5, BODY)]
    out += [text(x + 18, y + 68, 'six blanket profiles.', 11.5, BODY)]
    out += [rect(x + 18, y + hh - 40, 46, 18, SOFT, 9)]
    out += [text(x + 41, y + hh - 27, 'MDR IIa', 8.5, PRI, 400, 0, 'middle', True)]
    if state == 'hover':
        out += [text(x + w - 18, y + 30, '↑', 12, PRI, 400, 0, 'end')]
    out += ['</g>']
    return out

def cards():
    h = 440
    b = head('Card', 'CONTENT CARD · radius 4 · padding 24 · hairline #E1E7EB · hover lifts 2px with shadow 2', h)
    b += ['<g id="card-states">']
    b += state_label(104, 'DEFAULT / HOVER / SELECTED', 'flat hairline · hover bg #F4F7F8 + arrow · selected 1.5px #0B6B78')
    b += card(28, 140, 198, 150, 'default', 'card-default')
    b += card(246, 140, 198, 150, 'hover', 'card-hover')
    b += card(464, 140, 198, 150, 'selected', 'card-selected')
    b += ['</g>']
    b += ['<g id="card-compact">']
    b += state_label(322, 'COMPACT', 'same tokens, 92px height, 2 lines max, arrow top right')
    b += [rect(28, 356, 388, 62, SURF, 4, LINE)]
    b += [text(46, 382, 'THERMASCAN', 13, INK, 600)]
    b += [text(46, 402, 'Core monitoring, 60 beds.', 11.5, BODY)]
    b += [text(392, 382, '\u2192', 12, PRI, 400, 0, 'end')]
    b += ['</g>']
    b += [text(28, 432, 'PADDING 24 · TITLE 13/600 · BODY 11.5 · CHIP 8.5 MONO · GAP 16 · RADIUS 4', 9.5, MUTED, 400, 0.5, 'start', True)]
    return svg('card', 'content card', h, b)

# ---------------------------------------------------------------- tag
def tags():
    h = 330
    b = head('Tag', 'CHIP / TAG · height 22 · padding 9x4 · radius pill · 10px mono', h)
    specs = [('tag-neutral', 'NEUTRAL', 'border #E1E7EB · text #647585', SURF, LINE, MUTED),
             ('tag-teal', 'BRAND', 'bg #EAF2F4 · border #BFDCE1 · text #0B6B78', SOFT, '#BFDCE1', PRI),
             ('tag-warning', 'WARNING', 'bg #FBF1E7 · border #E4CDB4 · text #945522 5.26:1', EMBERS, '#E4CDB4', WARN),
             ('tag-count', 'COUNT', 'numeric badge, mono 9px, min width 20', INK, None, SURF)]
    y = 124
    for gid, title, note, fill, stroke, col in specs:
        b += ['<g id="%s">' % gid]
        b += state_label(y, title, note)
        if gid == 'tag-count':
            b += [rect(300, y - 14, 24, 22, INK, 11), text(312, y + 1, '12', 10, SURF, 500, 0, 'middle', True)]
        elif gid == 'tag-warning':
            b += [rect(300, y - 14, 96, 22, fill, 11, stroke), text(348, y + 1, 'DRIFT ALERT', 10, col, 400, 0.6, 'middle', True)]
        else:
            b += [rect(300, y - 14, 78, 22, fill, 11, stroke), text(339, y + 1, 'MDR IIa', 10, col, 400, 0.6, 'middle', True)]
        b += ['</g>']
        b += [line(28, y + 30, 692, y + 30, LINE)]
        y += 44
    b += ['<g id="tag-annotation">', text(28, 314, 'GAP 6 BETWEEN TAGS · NEVER WRAP MID-LABEL · UPPERCASE', 9.5, MUTED, 400, 0.5, 'start', True), '</g>']
    return svg('tag', 'chip and tag', h, b)

# ---------------------------------------------------------------- nav
def navbar():
    h = 486
    b = head('Nav', 'TOP BAR · 84px desktop · 64px scrolled and mobile · 1px hairline · wordmark 12/600 +18% tracking', h)

    def bar(y, hgt, active, width=664, mobile=False):
        out = ['<g>']
        out += [rect(28, y, width, hgt, SURF, 0), line(28, y + hgt, 28 + width, y + hgt, LINE)]
        pad = 18 if mobile else 24
        out += [rect(28 + pad, y + hgt / 2.0 - 13, 26, 26, PRI, 5)]
        out += ['<path d="M%g %g c2 0 2.4 -5.6 4.4 -5.6 s2.4 8 4.4 8 s2.4 -7 4.4 -7" fill="none" stroke="#fff" stroke-width="1.5" stroke-linecap="round"/>' % (28 + pad + 4, y + hgt / 2.0)]
        out += [text(28 + pad + 36, y + hgt / 2.0 + 4, 'THERMACARE', 12, INK, 600, 2.2)]
        if mobile:
            out += [text(28 + width - 22, y + hgt / 2.0 + 5, '\u2630', 15, INK, 400, 0, 'end')]
        else:
            for i, item in enumerate(['Systems', 'Services', 'Evidence', 'Company']):
                x = 28 + 218 + i * 66
                col = INK if item == active else BODY
                out += [text(x, y + hgt / 2.0 + 4, item, 12, col, 600 if item == active else 400)]
                if item == active:
                    out += [rect(x, y + hgt / 2.0 + 10, 44, 2, PRI)]
            bw = 104
            bx = 28 + width - 24 - bw
            out += [rect(bx, y + hgt / 2.0 - 18, bw, 36, 'none', 2, INK)]
            out += [text(bx + bw / 2.0, y + hgt / 2.0 + 4, 'Book a briefing', 10, INK, 600, 0, 'middle')]
        out += ['</g>']
        return out

    rows = [(130, 84, 'Systems', False, 'DESKTOP - DEFAULT', '84px bar, links 12px, active item underlined 2px'),
            (262, 64, 'Evidence', False, 'DESKTOP - SCROLLED', '64px bar, hairline only, links and CTA unchanged'),
            (390, 64, None, True, 'MOBILE - 390', '64px, wordmark 12px, burger target 40px')]
    for y, hgt, active, mobile, title, note in rows:
        gid = 'nav-' + title.split(' - ')[0].strip().lower().replace(' ', '-')
        b += ['<g id="%s">' % gid]
        b += state_label(y - 32, title, note)
        b += bar(y, hgt, active, 320 if mobile else 664, mobile)
        b += ['</g>']
    b += [text(28, 474, 'HEIGHT 84 / 64 - WORDMARK +18% - 4 LINKS - OUTLINE CTA 104x36 - LOGO 26px', 9.5, MUTED, 400, 0.5, 'start', True)]
    return svg('nav', 'navigation bar', h, b)

# ---------------------------------------------------------------- footer
def footer():
    h = 580
    b = head('Footer', 'FOOTER - ink #0A141C - 64px top margin - 4 columns 1.6fr 1fr 1fr 1fr - base line 8px mono', h)
    b += ['<g id="footer-desktop">']
    b += state_label(98, 'DESKTOP', 'ink #0A141C, four columns, hairline #22343F above the base line')
    X, Y, W, H = 28, 136, 664, 190
    b += [rect(X, Y, W, H, DARK)]
    b += [rect(X + 26, Y + 24, 24, 24, PRI, 5)]
    b += [text(X + 58, Y + 42, 'THERMACARE', 10.5, SURF, 600, 1.8)]
    b += [line(X + 26, Y + 56, X + 176, Y + 56, DARKLINE)]
    b += [text(X + 26, Y + 78, 'Thermal therapy, monitoring', 9, '#94A6B2')]
    b += [text(X + 26, Y + 90, 'and far-infrared systems.', 9, '#94A6B2')]
    for i, col in enumerate(['SYSTEMS', 'COMPANY', 'CONTACT']):
        cx = X + 196 + i * 152
        b += [text(cx, Y + 34, col, 8, '#5E7684', 500, 1.4, 'start', True)]
        for j in range(4):
            b += [rect(cx, Y + 48 + j * 14, 58, 3, '#3A4E5A', 1.5)]
    b += [line(X + 26, Y + 152, X + W - 26, Y + 152, DARKLINE)]
    b += [text(X + 26, Y + 172, '\u00a9 2026 THERMACARE MEDICAL', 8, '#94A6B2', 400, 0.6, 'start', True)]
    b += [text(X + W - 26, Y + 172, 'MDR 2017/745 \u00b7 ISO 13485', 8, '#94A6B2', 400, 0.6, 'end', True)]
    b += ['</g>']
    b += ['<g id="footer-compact">']
    b += state_label(352, 'COMPACT / MOBILE', 'single column, wordmark, three ruled rows, stacked base line')
    CY = 388
    b += [rect(28, CY, 300, 150, DARK)]
    b += [rect(44, CY + 18, 20, 20, PRI, 4)]
    b += [text(70, CY + 33, 'THERMACARE', 8.5, SURF, 600, 1.4)]
    for j in range(3):
        b += [rect(44, CY + 52 + j * 14, 120, 3, '#3A4E5A', 1.5)]
    b += [line(44, CY + 114, 312, CY + 114, DARKLINE)]
    b += [text(44, CY + 132, '\u00a9 2026 THERMACARE', 7.5, '#94A6B2', 400, 0.6, 'start', True)]
    b += ['</g>']
    b += ['<g id="footer-tokens">']
    sw = [('INK', DARK, '#0A141C'), ('DIVIDER', DARKLINE, '#22343F'), ('ON-INK MUTED', '#94A6B2', '#94A6B2 - 7.40:1')]
    for i, (nm, fill, val) in enumerate(sw):
        sy = CY + 2 + i * 48
        b += [text(360, sy + 10, nm, 8.5, MUTED, 500, 1.2, 'start', True)]
        b += [rect(360, sy + 18, 44, 16, fill, 2)]
        b += [text(416, sy + 30, val, 9, BODY, 400, 0, 'start', True)]
    b += ['</g>']
    b += [text(28, 566, 'LINKS 12.5/2 - HEADERS 8 MONO +18% - MUTED ON INK 7.40:1', 9, MUTED, 400, 0.5, 'start', True)]
    return svg('footer', 'site footer', h, b)

# ---------------------------------------------------------------- product card
def product_card():
    h = 830
    b = head('ProductCard', 'PRODUCT TILE - 232 wide, 296 tall - thumb 204x104 - radius 4 - index 8.5px mono', h)

    def tile(x, y, state, gid):
        out = ['<g id="%s">' % gid]
        if state == 'hover':
            out += [rect(x - 2, y - 2, 236, 300, 'none', 4, PRI, 1.5)]
        out += [rect(x, y, 232, 296, SURF, 4, LINE)]
        out += [rect(x + 14, y + 14, 204, 104, ALT, 2)]
        out += ['<g transform="translate(%g,%g)">' % (x + 74, y + 40)]
        out += ['<rect x="0" y="0" width="84" height="50" rx="5" fill="#fff" stroke="#C9D4DA"/>',
                '<rect x="6" y="6" width="48" height="26" rx="2" fill="#0A141C"/>',
                '<path d="M9 24c3 0 4-7 6-7s4 9 6 9 4-7 6-7 4 5 6 5" fill="none" stroke="#7FC4CE" stroke-width="1.2"/>',
                '<circle cx="70" cy="18" r="6" fill="none" stroke="#0B6B78"/>',
                '<rect x="62" y="34" width="16" height="3" rx="1.5" fill="#C9D4DA"/>']
        out += ['</g>']
        out += [text(x + 14, y + 140, '01', 8.5, MUTED, 400, 0.8, 'start', True)]
        out += [text(x + 14, y + 168, 'WarmCare 300', 15, INK, 600, -0.2)]
        out += [text(x + 14, y + 186, 'PERIOPERATIVE', 8, MUTED, 400, 0.8, 'start', True)]
        out += [text(x + 14, y + 206, 'Forced-air warming with six', 10.5, BODY)]
        out += [text(x + 14, y + 220, 'blanket profiles and a 0.1 deg', 10.5, BODY)]
        out += [rect(x + 14, y + 240, 42, 16, SURF, 8, LINE), text(x + 35, y + 251, 'MDR IIa', 7.5, MUTED, 400, 0.3, 'middle', True)]
        out += [text(x + 218, y + 251, 'View \u2192', 9.5, PRI, 600, 0, 'end')]
        if state == 'archived':
            out += [rect(x, y, 232, 296, SURF, 4, None, op=0.55)]
            out += [rect(x + 22, y + 24, 62, 18, INK, 9), text(x + 53, y + 36, 'ARCHIVED', 7.5, SURF, 500, 0.4, 'middle', True)]
        out += ['</g>']
        return out

    b += ['<g id="pc-default-and-hover">']
    b += state_label(104, 'DEFAULT / HOVER', 'hover lifts -2px, border #0B6B78, arrow shifts 3px, shadow 2')
    b += tile(28, 140, 'default', 'pc-default')
    b += tile(280, 140, 'hover', 'pc-hover')
    b += ['</g>']
    b += ['<g id="pc-archived">']
    b += state_label(470, 'ARCHIVED', 'whole tile at 55% opacity, neutral badge, no hover, link disabled')
    b += tile(280, 506, 'archived', 'pc-archived')
    b += [text(28, 520, 'ANATOMY', 9, MUTED, 500, 0.6, 'start', True)]
    b += [text(28, 542, '1 thumb 204x104 radius 2', 9.5, BODY, 400, 0, 'start', True)]
    b += [text(28, 562, '2 index 8.5 mono muted', 9.5, BODY, 400, 0, 'start', True)]
    b += [text(28, 582, '3 title 15/600 ink, 1 line', 9.5, BODY, 400, 0, 'start', True)]
    b += [text(28, 602, '4 category 8 mono +8%', 9.5, BODY, 400, 0, 'start', True)]
    b += [text(28, 622, '5 body 10.5/1.4, 2 lines max', 9.5, BODY, 400, 0, 'start', True)]
    b += [text(28, 642, '6 chips + link row at base', 9.5, BODY, 400, 0, 'start', True)]
    b += [text(28, 672, 'PADDING 14 - GAP 8 - MIN HEIGHT 352', 9, MUTED, 400, 0.5, 'start', True)]
    b += ['</g>']
    return svg('product-card', 'product tile', h, b)

for fn in (button, inputs, cards, tags, navbar, footer, product_card):
    built.append((fn.__name__, fn()))

for name, h in built:
    print('%-14s height=%d' % (name, h))
print('components written:', len(built))