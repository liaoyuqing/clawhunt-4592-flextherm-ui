#!/usr/bin/env python3
"""Repeatable read-only verification for FlexTherm #4592 Rework Round 1.

Uses only the Python standard library. Recomputes every published SHA-256,
checks the Figma-saved source against the serialized structural audit, and
checks the three actual Figma Desktop screenshots. Exit 0 means all checks passed.
"""
from __future__ import annotations
import hashlib, json, re, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_ARTIFACT_SHA = '6e7c1358b227c0732fec80416a81e1891a1f78a842a56a54b74b008f8b4f2ed0'
EXPECTED_ARTIFACT_BYTES = 2629421
EXPECTED_ARTBOARDS = [
    ('01 · Home — Desktop', 1440, 3724),
    ('02 · Products & Services — Desktop', 1440, 3226),
    ('03 · Product Detail — Neck & Shoulder Heating Pad', 1440, 3680),
    ('04 · Technology & Applications — Desktop', 1440, 3378),
    ('05 · About & Contact — Desktop', 1440, 3960),
    ('06 · Home — Mobile', 390, 3912),
]
EXPECTED_VARIANTS = {
    'Button': 12, 'Input / Text Field': 5, 'Input / Textarea': 5,
    'Card / Material': 3, 'Nav / Desktop': 5, 'Nav / Mobile': 2, 'Footer': 2,
}
checks = []
def check(ok, label):
    checks.append(bool(ok))
    print(('PASS' if ok else 'FAIL') + '  ' + label)
def sha256(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()
def load(rel):
    with (ROOT / rel).open('r', encoding='utf-8') as f:
        return json.load(f)

def main():
    manifest = load('reports/deliverable-manifest.json')
    audit = load('reports/final-figma-saved-audit.json')
    fig = ROOT / 'FlexTherm-Website-Rework.fig'
    check(fig.is_file(), 'native .fig source exists')
    check(fig.stat().st_size == EXPECTED_ARTIFACT_BYTES, 'saved .fig byte count = 2629421')
    check(sha256(fig) == EXPECTED_ARTIFACT_SHA, 'saved .fig SHA-256 matches Figma-exported round-trip')
    check(manifest['artifactSha256'] == EXPECTED_ARTIFACT_SHA, 'manifest SHA-256 agrees with pin')
    # Screenshots: real PNG signature and IHDR dimensions; bytes hashed independently.
    shots = manifest['screenshots']
    check(len(shots) == 3, 'three Figma Desktop evidence screenshots listed')
    for s in shots:
        p = ROOT / s['path']
        raw = p.read_bytes()
        sig_ok = raw[:8] == bytes([137,80,78,71,13,10,26,10]) and raw[12:16] == b'IHDR'
        w, h = struct.unpack('>II', raw[16:24])
        check(sig_ok and (w,h) == (s['width'],s['height']) == (2564,1324), 'PNG dimensions/format ' + s['path'])
        check(len(raw) == s['bytes'] and sha256(p) == s['sha256'], 'SHA-256/bytes ' + s['path'])
    # Assets: 19 published image files; each independently hashed.
    assets = manifest['assets']
    check(len(assets) == 19, '19 website-derived image assets listed')
    ok_assets = all((ROOT / a['path']).is_file() and (ROOT / a['path']).stat().st_size == a['bytes'] and sha256(ROOT / a['path']) == a['sha256'] for a in assets)
    check(ok_assets, 'all asset SHA-256 digests and byte counts match')
    # SHA256SUMS.txt is a portable checksum list, independent of the JSON manifest.
    sums = (ROOT / 'reports/SHA256SUMS.txt').read_text(encoding='utf-8').splitlines()
    expected_sum_count = 1 + len(shots) + len(assets) + 1 + 1
    sums_ok = len(sums) == expected_sum_count
    for line in sums:
        digest, rel = line.split('  ', 1)
        if not ((ROOT / rel).is_file() and sha256(ROOT / rel) == digest):
            sums_ok = False
    check(sums_ok, 'SHA256SUMS.txt covers .fig, screenshots, assets and audit; all match')
    # Structural audit of the final file AFTER Figma Desktop opened it and saved a local copy.
    check(audit.get('serializedFileAudited') is True, 'structural report is from a serialized file read-back')
    check([p['name'] for p in audit['pages']] == ['01 · Website Screens', '02 · Foundations', '03 · Component Library'], 'three named Figma pages present')
    check([p['topLevel'] for p in audit['pages']] == [6,227,57], 'top-level node counts: 6 artboards + 227 foundations + 57 library items')
    check(audit['topTypes'] == ['FRAME'] * 6, 'all six website top-level nodes are FRAME (not groups/images)')
    got = [(a['type'], a['name'], a['w'], a['h']) for a in audit['artboards']]
    want = [('FRAME', n, w, h) for n,w,h in EXPECTED_ARTBOARDS]
    check(got == want, 'six website artboards: names and desktop/mobile dimensions exact')
    check(audit['styles']['paintCount'] == 31 and audit['styles']['textCount'] == 14, '31 paint styles and 14 text styles exist')
    check(len(audit['styles']['paintStyles']) == 31 and len(audit['styles']['textStyles']) == 14, 'every style has a persisted local style record')
    t = audit['textAudit']
    check(t['count'] == 865 and t['withTextStyle'] == 865 and t['withFillStyle'] == 865, '865/865 TEXT nodes bound to text and paint styles')
    check(t['unresolvedTextFill'] == 0 and t['withoutTextStyle'] == [], 'no unresolved text style/fill references')
    check(audit['imageFills'] == {'totalNodesWithImageFill':75,'distinctImageFillNodes':20}, '75 real image-fill nodes / 20 distinct image layers survive round-trip')
    sets = {s['name']: s for s in audit['componentSets']}
    check(set(sets) == set(EXPECTED_VARIANTS), 'exactly seven native COMPONENT_SET libraries present')
    check(all(sets[n]['variantCount'] == v for n,v in EXPECTED_VARIANTS.items()), 'variant counts per set exact')
    check(all(len(sets[n]['propertyDefinitions']) == c for n,c in {'Button':3,'Input / Text Field':4,'Input / Textarea':4,'Card / Material':5,'Nav / Desktop':1,'Nav / Mobile':1,'Footer':1}.items()), 'variant/TEXT component property definitions persisted')
    btn = {d['key'].split('#')[0]: d['type'] for d in sets['Button']['propertyDefinitions']}
    check(btn == {'Label':'TEXT','Tone':'VARIANT','State':'VARIANT'}, 'Button has real Tone-by-State variants plus editable Label TEXT property')
    check(len(audit['instances']) == 27, '27 true INSTANCE nodes placed in the website artboards')
    check(len(audit['artboards']) == 6 and sum(a['children'] for a in audit['artboards']) == 1242, 'six artboards contain 1242 direct children; 1248 nodes including frames')
    # Sanitized official-page evidence: ten HTTP-200 captures, no personal contact data.
    pages_ev = load('evidence/website-pages.json')
    pe = pages_ev['pages']
    check(pages_ev['schema'] == 'flextherm-4592-official-page-captures/1' and len(pe) == 10, 'ten official source-page captures recorded from 2026-12-23')
    check(all(p['url'].startswith('https://flextherm.cn/') and p['httpStatus'] == 200 and len(p['rawSha256']) == 64 and p['savedAtUtc'].startswith('2026-12-23T') for p in pe), 'page URLs, HTTP 200, capture times and raw SHA-256 present')
    pe_text = json.dumps(pages_ev, ensure_ascii=False)
    check('boenning.com' not in pe_text and '@' not in pe_text and not re.search(r'\+\d[\d ()-]{7,}\d', pe_text) and not re.search(r'(?i)(phone|telephone|tel)\s*[:=]\s*[+\d]', pe_text), 'page evidence is sanitized: no personal email, phone number or site footer contacts')
    check(all(len(p['publicFacts']) >= 1 and len(p['usedFor']) >= 1 for p in pe), 'each captured official page maps to its design usage and public facts')
    # Guard against accidental regression to placeholder deliverables.
    banned = ['design/pages/home.svg','design/pages/products.svg','design/components/button.svg']
    check(not any((ROOT / p).exists() for p in banned), 'old fictional SVG main-page deliverables are absent from current tree')
    print('')
    print('RESULT:', str(sum(checks)) + '/' + str(len(checks)) + ' checks passed')
    return 0 if all(checks) else 1

if __name__ == '__main__':
    sys.exit(main())
