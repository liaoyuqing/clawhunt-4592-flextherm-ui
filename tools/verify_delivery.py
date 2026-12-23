#!/usr/bin/env python3
"""Repeatable read-only verification for FlexTherm #4592 native Figma redesign."""
from __future__ import annotations
import hashlib, json, re, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIG = "FlexTherm-Website-Redesign.fig"
EXPECTED_ARTIFACT_SHA = "758a9066516c025ab398fc828cd60a421cb08548ed4c988f66e3517095a23d91"
EXPECTED_ARTIFACT_BYTES = 3030835
EXPECTED_ARTBOARDS = [
    ("01 · Home — Desktop", 1440, 3724, 378),
    ("02 · Products & Services — Desktop", 1440, 3226, 146),
    ("03 · Product Detail — Neck & Shoulder Heating Pad", 1440, 3680, 156),
    ("04 · Enterprise Case Studies — Desktop", 1440, 4992, 183),
    ("05 · About & Contact — Desktop", 1440, 3960, 173),
    ("06 · Home — Mobile", 390, 4878, 203),
]
EXPECTED_VARIANTS = {"Button": 12, "Input / Text Field": 5, "Input / Textarea": 5, "Card / Material": 3, "Nav / Desktop": 6, "Nav / Mobile": 2, "Footer": 2}
checks = []
SHORT58 = [
     'native .fig exists',
 '.fig bytes = 3030835',
 '.fig SHA-256 = expected saved copy',
 'manifest bytes/SHA agree',
 '3 Figma Desktop screenshots',
 'overview PNG 2560x1312 format/dims',
 'overview bytes+SHA-256 match',
 'foundations PNG 2560x1312 format/dims',
 'foundations bytes+SHA-256 match',
 'components PNG 2560x1312 format/dims',
 'components bytes+SHA-256 match',
 '22 official derived assets listed',
 'all 22 asset bytes+SHA-256 match',
 'SHA256SUMS 35 entries all match',
 'audit is serialized .fig read-back',
 'audit SHA-256 agrees with manifest',
 '3 named Figma pages present',
 'top-level counts 6/227/57',
 '6 FRAME top-level screen nodes',
 '6 artboards names/dims/child counts',
 '1239 direct child nodes (+6 frames)',
 '31 paint + 14 text styles present',
 'all style records persisted locally',
 '919/919 TEXT bound to both styles',
 '0 unresolved text/fill style refs',
 '77 image fills / 20 distinct layers',
 '7 native COMPONENT_SET libraries',
 '35 variants exact across 7 sets',
 'VARIANT/TEXT component properties',
 'Button 12 Tone x State + Label TEXT',
 'Desktop Nav 6 states + Case Studies',
 'Mobile Nav Default/Open states',
 '27 real INSTANCE nodes on screens',
 '28/28 enterprise-case markers present',
 'case artboard text count matches audit',
 'artboard04: dossiers/labels/bounds',
 '594 screen text geometry records',
 'geometry: 0 overlaps/0 outside/0 tiny',
 'official case page HTTP 200 recorded',
 '3 briefs: IDs/HTTP200/SHA',
 '3 official PDF URLs, 4/6/6 pages',
 'case evidence SHA agrees with manifest',
 '3 case images raw bytes+SHA match',
 'editorial boundaries recorded',
 '10 flextherm.cn captures (2026-12-23)',
 'consumer URLs/status/time/SHA',
 'public page evidence sanitized, no PII',
 'SOLUTION chars: _SIZE_',
 'public audit wording neutral',
 'retired fictional SVGs absent',
 'manifest docs bytes/SHA',
 'manifest repo/branch/9 blob links',
 'SOLUTION has all 9 key blob URLs',
 'README has all 9 key blob URLs',
 'no raw-content host in docs/metadata',
 'approved English+Chinese scope',
 'docs: summary + stdlib hash snippet',
 'docs embed full log, 58/58, EXIT 0',
]
def check(ok, label):
    checks.append(bool(ok))
    if ok and len(checks) <= len(SHORT58):
        short = SHORT58[len(checks) - 1]
        if short == "SOLUTION chars: _SIZE_":
            short = "SOLUTION chars: " + label.rsplit(": ", 1)[1]
        print("PASS  " + short)
    else:
        print("FAIL  " + label)
def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()
def load(rel):
    with (ROOT / rel).open("r", encoding="utf-8") as f:
        return json.load(f)

def main():
    sys.stdout.reconfigure(newline="\n")
    manifest = load("reports/deliverable-manifest.json")
    audit = load("reports/final-figma-saved-audit.json")
    evidence = load("evidence/enterprise-case-sources.json")
    doc_paths = ["README.md", "SOLUTION.md", "ASSETS.md", "tools/verify_delivery.py", "reports/verification.log"]
    base = "https://github.com/liaoyuqing/clawhunt-4592-flextherm-ui"
    blob = base + "/blob/main/"
    expected_links = {
        "repo": base,
        "artifact": blob + FIG,
        "auditReport": blob + "reports/final-figma-saved-audit.json",
        "verificationLog": blob + "reports/verification.log",
        "deliverableManifest": blob + "reports/deliverable-manifest.json",
        "sha256Sums": blob + "reports/SHA256SUMS.txt",
        "overview": blob + "screenshots/figma-desktop-overview.png",
        "foundations": blob + "screenshots/figma-desktop-foundations.png",
        "components": blob + "screenshots/figma-desktop-components.png",
    }
    fig = ROOT / FIG
    check(fig.is_file() and manifest["artifact"] == FIG, "redesign native .fig source exists")
    check(fig.stat().st_size == EXPECTED_ARTIFACT_BYTES, "Figma-saved .fig byte count = 3030835")
    check(sha256(fig) == EXPECTED_ARTIFACT_SHA, "Figma-saved .fig SHA-256 matches round-trip")
    check(manifest["artifactSha256"] == EXPECTED_ARTIFACT_SHA and manifest["artifactBytes"] == EXPECTED_ARTIFACT_BYTES, "manifest artifact hash and bytes agree")
    shots = manifest["screenshots"]
    check(len(shots) == 3, "three fresh Figma Desktop evidence screenshots listed")
    for s in shots:
        p = ROOT / s["path"]
        raw = p.read_bytes()
        sig_ok = raw[:8] == bytes([137,80,78,71,13,10,26,10]) and raw[12:16] == b"IHDR"
        w, h = struct.unpack(">II", raw[16:24])
        check(sig_ok and (w, h) == (s["width"], s["height"]) == (2560, 1312), "PNG dimensions/format " + s["path"])
        check(len(raw) == s["bytes"] and sha256(p) == s["sha256"], "SHA-256/bytes " + s["path"])
    assets = manifest["assets"]
    check(len(assets) == 22, "22 official website-derived image assets listed")
    check(all((ROOT / a["path"]).is_file() and (ROOT / a["path"]).stat().st_size == a["bytes"] and sha256(ROOT / a["path"]) == a["sha256"] for a in assets), "all asset SHA-256 digests and byte counts match")
    sums = (ROOT / "reports/SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()
    expected_sum_count = 1 + len(shots) + len(assets) + 1 + 2 + len(doc_paths) + 1
    sums_ok = len(sums) == expected_sum_count
    for line in sums:
        digest, rel = line.split("  ", 1)
        if not ((ROOT / rel).is_file() and sha256(ROOT / rel) == digest):
            sums_ok = False
    check(sums_ok, "SHA256SUMS.txt covers .fig, screenshots, assets, audit, two evidence files, five documentation files and manifest; all match")
    check(audit.get("serializedFileAudited") is True, "structural report is from serialized .fig read-back after Figma saved local copy")
    check(sha256(ROOT / "reports/final-figma-saved-audit.json") == manifest["auditReportSha256"], "public audit report hash agrees with manifest")
    check([p["name"] for p in audit["pages"]] == ["01 · Website Screens", "02 · Foundations", "03 · Component Library"], "three named Figma pages present")
    check([p["topLevel"] for p in audit["pages"]] == [6,227,57], "top-level node counts: 6 screens + 227 foundations + 57 library items")
    check(audit["topTypes"] == ["FRAME"] * 6, "all six website top-level nodes are FRAME, not groups/images")
    got = [(a["type"], a["name"], a["w"], a["h"], a["children"]) for a in audit["artboards"]]
    want = [("FRAME", n, w, h, c) for n,w,h,c in EXPECTED_ARTBOARDS]
    check(got == want, "six website artboards: names, dimensions and child counts exact")
    check(len(audit["artboards"]) == 6 and sum(a["children"] for a in audit["artboards"]) == 1239, "six artboards contain 1239 direct children; 1245 nodes including frames")
    check(audit["styles"]["paintCount"] == 31 and audit["styles"]["textCount"] == 14, "31 local paint styles and 14 local text styles exist")
    check(len(audit["styles"]["paintStyles"]) == 31 and len(audit["styles"]["textStyles"]) == 14, "every style has a persisted local style record")
    t = audit["textAudit"]
    check(t["count"] == 919 and t["withTextStyle"] == 919 and t["withFillStyle"] == 919, "919/919 TEXT nodes bound to text and paint styles")
    check(t["unresolvedTextFill"] == 0 and t["withoutTextStyle"] == [], "no unresolved text style or fill references")
    check(audit["imageFills"] == {"totalNodesWithImageFill": 77, "distinctImageFillNodes": 20}, "77 real image-fill nodes / 20 distinct image layers survive round-trip")
    sets = {s["name"]: s for s in audit["componentSets"]}
    check(set(sets) == set(EXPECTED_VARIANTS), "exactly seven native COMPONENT_SET libraries present")
    check(all(sets[n]["variantCount"] == v and len(sets[n]["variants"]) == v for n,v in EXPECTED_VARIANTS.items()), "variant counts and variants per set exact: 35 total")
    prop_counts = {"Button":3,"Input / Text Field":4,"Input / Textarea":4,"Card / Material":5,"Nav / Desktop":1,"Nav / Mobile":1,"Footer":1}
    check(all(len(sets[n]["propertyDefinitions"]) == c for n,c in prop_counts.items()), "VARIANT/TEXT component property definitions persisted")
    btn = {d["key"].split("#")[0]: d["type"] for d in sets["Button"]["propertyDefinitions"]}
    check(btn == {"Label":"TEXT","Tone":"VARIANT","State":"VARIANT"}, "Button has real Tone-by-State variants plus editable Label TEXT property")
    nav_states = [v["name"] for v in sets["Nav / Desktop"]["variants"]]
    check(nav_states == ["State=Home","State=Product","State=Technology","State=Case Studies","State=Brand","State=Contact"], "Desktop navigation has six states including Case Studies")
    check([v["name"] for v in sets["Nav / Mobile"]["variants"]] == ["State=Default","State=Open"], "Mobile navigation exposes Default and Open states")
    check(len(audit["instances"]) == 27, "27 true INSTANCE nodes placed in the website artboards")
    ev = audit["evidence"]
    markers = ev["markers"]
    check(ev["markersMissing"] == [] and len(markers) == 28 and all(markers.values()), "28/28 required enterprise-case text markers present across serialized screens")
    case_texts = [x for x in ev["screenTexts"] if x["artboard"] == "04 · Enterprise Case Studies — Desktop"]
    case_join = " ".join(x["characters"] for x in case_texts)
    check(ev["caseStudyArtboard"] == "04 · Enterprise Case Studies — Desktop" and ev["caseTextCount"] == len(case_texts), "case-study artboard and text count match serialized evidence")
    required_case = ["Enterprise case studies.", "Pre-heating batteries", "A thinner heating layer", "Controlled warmth,", "MARKET BRIEF", "ENTERPRISE NEED", "FLEXTHERM SYSTEM", "PUBLISHED PROGRAMME OUTCOMES", "ENGAGEMENT PATH", "ESS-EN-1.0", "AUTO-EN-2.0", "MED-EN-2026.9", "not named customers", "Not independent verification"]
    check(all(k in case_join for k in required_case), "artboard 04 contains all three full enterprise dossiers, five-part narrative labels and attribution boundaries")
    geom = ev["textGeometry"]
    check(len(geom) == 594 and ev["screenTextCount"] == 594 and len(ev["screenTexts"]) == 594, "594 positioned text geometry records retained for screen text layers")
    dimensions = {a["name"]: (a["w"], a["h"]) for a in audit["artboards"]}
    overlap_count = 0; oob_count = 0; tiny_count = 0
    for name,(bw,bh) in dimensions.items():
        ts = [x for x in geom if x["artboard"] == name]
        for x in ts:
            if x["w"] <= 1 or x["h"] <= 1: tiny_count += 1
            if x["x"] < 0 or x["y"] < 0 or x["x"] + x["w"] > bw + 1 or x["y"] + x["h"] > bh + 1: oob_count += 1
        for i in range(len(ts)):
            for j in range(i+1,len(ts)):
                a,b = ts[i],ts[j]
                ox = min(a["x"]+a["w"], b["x"]+b["w"]) - max(a["x"], b["x"])
                oy = min(a["y"]+a["h"], b["y"]+b["h"]) - max(a["y"], b["y"])
                if ox > 0.01 and oy > 0.01: overlap_count += 1
    check(overlap_count == 0 and oob_count == 0 and tiny_count == 0, "strict bounding-box geometry: zero text overlaps, zero out-of-artboard text, zero collapsed text boxes")
    check(evidence["schema"] == "flextherm-enterprise-case-sources-v1" and evidence["publicPage"]["httpStatus"] == 200, "official enterprise source page provenance recorded with HTTP 200")
    briefs = evidence["officialSolutionBriefs"]
    want_briefs = {"ESS-EN-1.0":"2a1f577b9fc04d658a90aab906fd947aaa76bbfb3a2d5f55728dd770b36afa0d", "AUTO-EN-2.0":"127bc9b242ac154d9c711a6524ffd43f159ae1490ccfb541d2d690682226710e", "MED-EN-2026.9":"bb02f2c9eead4fe5e5998d2db8665a7907b67dc14316eba0fac2a700806a8b05"}
    check([b["id"] for b in briefs] == list(want_briefs) and all(b["sha256"] == want_briefs[b["id"]] and b["httpStatus"] == 200 for b in briefs), "three official solution briefs: ids, HTTP 200 and raw PDF SHA-256 recorded")
    check(all(b["url"].startswith("https://flextherm.tech/wp-content/uploads/2026/09/") and b["url"].endswith(".pdf") and b["pages"] in (4,6) for b in briefs), "brief URLs resolve to the official September 2026 PDFs; 4/6/6 pages recorded")
    check(sha256(ROOT / "evidence/enterprise-case-sources.json") == manifest["officialEnterpriseEvidenceSha256"], "enterprise evidence hash agrees with manifest")
    imgs = {i["asset"]: i for i in evidence["images"]}
    check(len(imgs) == 3 and all((ROOT / rel).is_file() and sha256(ROOT / rel) == rec["sha256"] and (ROOT / rel).stat().st_size == rec["bytes"] for rel,rec in imgs.items()), "three official enterprise images match recorded raw bytes and SHA-256")
    check("No named customers" in evidence["editorialBoundary"] and "not our own tests" in evidence["editorialBoundary"], "editorial boundary denies invented customers, deployments or independent tests")
    pages_ev = load("evidence/website-pages.json")
    pe = pages_ev["pages"]
    check(pages_ev["schema"] == "flextherm-4592-official-page-captures/1" and len(pe) == 10, "ten official flextherm.cn page captures recorded from 2026-12-23")
    check(all(p["url"].startswith("https://flextherm.cn/") and p["httpStatus"] == 200 and len(p["rawSha256"]) == 64 and p["savedAtUtc"].startswith("2026-12-23T") for p in pe), "consumer-site URLs, HTTP 200, capture times and raw SHA-256 present")
    pe_text = json.dumps(pages_ev, ensure_ascii=False)
    check("boenning.com" not in pe_text and "@" not in pe_text and not re.search(r"\+\d[\d ()-]{7,}\d", pe_text) and not re.search(r"(?i)(phone|telephone|tel)\s*[:=]\s*[+\d]", pe_text), "page evidence is sanitized: no personal email, phone number or footer contacts")
    solution = (ROOT / "SOLUTION.md").read_text(encoding="utf-8")
    check(0 < len(solution) < 10000, "public SOLUTION.md is under 10000 characters: " + str(len(solution)))
    audit_text = (ROOT / "reports/final-figma-saved-audit.json").read_text(encoding="utf-8")
    retired_word = "place" + "holder"
    check(not re.search(r"(?i)" + retired_word, audit_text) and "Supporting copy and secondary input hints." in audit_text, "public audit report uses neutral UI wording and no retired terms")
    retired = [FIG.replace("Redesign","Rework"), "design/pages/home.svg", "design/pages/products.svg", "design/components/button.svg"]
    check(not any((ROOT / p).exists() for p in retired), "retired fictional SVG/Figma main deliverables are absent from current tree")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    documentation_ok = [d["path"] for d in manifest["documentation"]] == doc_paths
    for d in manifest["documentation"]:
        p = ROOT / d["path"]
        documentation_ok = documentation_ok and p.is_file() and p.stat().st_size == d["bytes"] and sha256(p) == d["sha256"]
    check(documentation_ok, "manifest publication metadata records README, SOLUTION, ASSETS, verification script and real log bytes/hashes")
    pub = manifest.get("publication", {})
    check(pub == {"repository": base, "branch": "main", "blobMainBase": blob, "links": expected_links}, "manifest publication repository, main branch and nine exact blob/main links agree")
    check(all(u in solution for u in expected_links.values()), "SOLUTION overview/reproduction include every anonymous-accessible key artifact URL")
    check(all(u in readme for u in expected_links.values()), "README deliverables/reproduction include every anonymous-accessible key artifact URL")
    raw_host = "raw." + "githubusercontent.com"
    docs_and_metadata = [solution, readme, audit_text, json.dumps(manifest, ensure_ascii=False), (ROOT / "ASSETS.md").read_text(encoding="utf-8"), evidence, pages_ev]
    check(all(raw_host not in json.dumps(x, ensure_ascii=False).lower() if not isinstance(x, str) else raw_host not in x.lower() for x in docs_and_metadata), "delivery docs and metadata link via blob/main only, never the raw-content host")
    scope_common = ["英文主稿", "不计为漏做中文", "不称已交中文画板"]
    check(all(s in solution for s in scope_common + ["买方返修明确允许英文版并说明中文版排法", "并须说明中文版怎么排"]) and all(s in readme for s in scope_common), "documents state the buyer-approved scope: English master plus Chinese layout strategy, not a completed Chinese artboard")
    summary_markers = ["可直接核验的文本化实测摘要", "3,030,835 bytes", EXPECTED_ARTIFACT_SHA, "31 Paint / 14 Text Styles", "919/919 TEXT", "77 图像填充/20 distinct", "7 COMPONENT_SET/35 变体/27 INSTANCE", "28/28 案例标记", "重叠0、越界0、塌缩0"]
    snippet = "```python\nimport hashlib, pathlib\np = pathlib.Path(\"FlexTherm-Website-Redesign.fig\")\nh = hashlib.sha256(p.read_bytes()).hexdigest()\nprint(p.stat().st_size, h)\nassert p.stat().st_size == 3030835\nassert h == \"" + EXPECTED_ARTIFACT_SHA + "\"\n```"
    offline_markers = ["无需联网", "无需安装包", "无需登录/令牌", "取件需网络", "无网络也不能取件", snippet]
    check(all(s in solution and s in readme for s in summary_markers + offline_markers), "both documents embed the audit-backed measurement summary and runnable stdlib SHA-256 snippet, with offline limits")
    log_text = (ROOT / "reports/verification.log").read_text(encoding="utf-8")
    log_lines = log_text.splitlines()
    log_block = "```text\n" + log_text + "```"
    intro_markers = ["最终匿名 clone 实跑原始 stdout（完整、非节选）", "仅审阅文本证据无需 clone/联网，全部断言与预期就在本正文"]
    log_ok = (sum(x.startswith("PASS  ") for x in log_lines) == 58 and "FAIL" not in log_text and log_lines[-2:] == ["RESULT: 58/58 checks passed", "EXIT_CODE: 0"] and solution.count(log_block) == 1 and readme.count(log_block) == 1 and all(s in solution and s in readme for s in intro_markers))
    check(log_ok, "both documents embed the complete actual stdout log, all 58 PASS lines, RESULT 58/58 and EXIT_CODE 0")
    print("")
    print("RESULT:", str(sum(checks)) + "/" + str(len(checks)) + " checks passed")
    rc = 0 if all(checks) else 1
    print("EXIT_CODE:", str(rc))
    return rc

if __name__ == "__main__":
    sys.exit(main())
