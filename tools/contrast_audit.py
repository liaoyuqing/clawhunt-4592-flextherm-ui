#!/usr/bin/env python3
"""WCAG 2.x contrast audit for the ThermaCARE palette.

Reads design/tokens.json, recomputes every declared contrast ratio from the
hex values (never trusts the number stored in the token file), prints a table
and writes docs/checks/contrast.log. Exit code 1 if any pair intended for
text falls under 4.5:1 or any non-text pair under 3.0:1.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKENS = os.path.join(ROOT, 'design', 'tokens.json')
LOG = os.path.join(ROOT, 'docs', 'checks', 'contrast.log')
TEXT_MIN, NON_TEXT_MIN = 4.5, 3.0


def srgb(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hex_color):
    h = hex_color.lstrip('#')
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return 0.2126 * srgb(r) + 0.7152 * srgb(g) + 0.0722 * srgb(b)


def ratio(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def main():
    tokens = json.load(open(TOKENS, encoding='utf-8'))
    c = tokens['colors']
    surface = c['neutral']['surface']['value']
    alt = c['neutral']['surfaceAlt']['value']
    ink = c['neutral']['ink']['value']
    pairs = [
        ('body text on surface', c['semantic']['textBody']['value'], surface, TEXT_MIN),
        ('body text on surfaceAlt', c['semantic']['textBody']['value'], alt, TEXT_MIN),
        ('strong text on surface', c['semantic']['textStrong']['value'], surface, TEXT_MIN),
        ('muted text on surface', c['semantic']['textMuted']['value'], surface, TEXT_MIN),
        ('primary text on surface', c['brand']['primary']['value'], surface, TEXT_MIN),
        ('ember text on surface', c['brand']['ember']['value'], surface, TEXT_MIN),
        ('cyan graphic on surface', c['brand']['cyan']['value'], surface, NON_TEXT_MIN),
        ('white on primary button', surface, c['brand']['primary']['value'], TEXT_MIN),
        ('white on primaryStrong', surface, c['brand']['primaryStrong']['value'], TEXT_MIN),
        ('warning text on emberSoft', c['semantic']['warning']['value'], c['brand']['emberSoft']['value'], TEXT_MIN),
        ('warning text on surface', c['semantic']['warning']['value'], surface, TEXT_MIN),
        ('on-ink body', c['semantic']['textOnInk']['value'], ink, TEXT_MIN),
        ('on-ink muted', c['semantic']['textOnInkMuted']['value'], ink, TEXT_MIN),
        ('on-ink body on ink2', c['semantic']['textOnInk']['value'], c['neutral']['ink2']['value'], TEXT_MIN),
        ('focus ring on surface (non-text)', c['semantic']['focusRing']['value'], surface, NON_TEXT_MIN),
        ('component border on surface (non-text)', c['neutral']['uiBorder']['value'], surface, NON_TEXT_MIN),
        ('component border on surfaceAlt (non-text)', c['neutral']['uiBorder']['value'], alt, NON_TEXT_MIN),
        ('primary border on surface (non-text)', c['brand']['primary']['value'], surface, NON_TEXT_MIN),
    ]
    lines = ['WCAG 2.x contrast audit — ThermaCARE Medical',
             'All ratios recomputed from the hex values in design/tokens.json.',
             'thresholds: text %.1f:1, non-text %.1f:1' % (TEXT_MIN, NON_TEXT_MIN), '']
    worst_text, worst_non = 99.0, 99.0
    failures = []
    for name, fg, bg, need in pairs:
        r = ratio(fg, bg)
        if need == TEXT_MIN:
            worst_text = min(worst_text, r)
        else:
            worst_non = min(worst_non, r)
        ok = r >= need
        if not ok:
            failures.append((name, r, need))
        lines.append('%-38s %s on %s  %5.2f:1  need %.1f  %s' % (name, fg, bg, r, need, 'PASS' if ok else 'FAIL'))
    declared = [(k, v) for grp in ('brand', 'semantic') for k, v in c[grp].items()
                if isinstance(v, dict) and 'contrastOnSurface' in v]
    lines += ['', 'declared contrastOnSurface values (should match the computed pair):']
    for k, v in declared:
        computed = ratio(v['value'], surface)
        same = abs(computed - v['contrastOnSurface']) < 0.05
        lines.append('  %-16s decl %.2f  computed %.2f  %s' % (k, v['contrastOnSurface'], computed, 'match' if same else 'MISMATCH'))
    lines += ['', 'worst text ratio: %.2f:1   worst non-text ratio: %.2f:1' % (worst_text, worst_non)]
    lines.append('RESULT: ' + ('FAIL (' + '; '.join(n for n, _, _ in failures) + ')' if failures else 'all pairs pass'))
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    open(LOG, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())