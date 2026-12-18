#!/usr/bin/env python3
"""URI site SEO check (stdlib only).

Validates the static site in docs/: sitemap XML + URL set vs pages,
canonical/title/meta-description presence and uniqueness, JSON-LD parse,
internal link targets, single H1, lang/viewport, img alt + dimensions.
Exit code 0 = all checks pass, 1 = failures listed.
Usage: python3 tools/qc/seo_check.py [docs_dir]
"""
import glob
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

BASE = "https://kashanali32.github.io/universal-realism-intelligence/"


def main():
    docs = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "..", "docs")
    docs = os.path.normpath(docs)
    failures, warnings = [], []

    pages = sorted(glob.glob(os.path.join(docs, "*.html")))
    names = {os.path.basename(p) for p in pages}
    titles, descs, canons = {}, {}, {}

    for path in pages:
        name = os.path.basename(path)
        s = open(path, encoding="utf-8").read()
        def grab(pat):
            m = re.search(pat, s, re.S)
            return m.group(1).strip() if m else None
        title = grab(r"<title>(.*?)</title>")
        desc = grab(r'name="description" content="(.*?)"')
        canon = grab(r'rel="canonical" href="(.*?)"')
        for label, val, store in (("title", title, titles),
                                  ("description", desc, descs),
                                  ("canonical", canon, canons)):
            if not val:
                failures.append(f"{name}: missing {label}")
            elif val in store:
                failures.append(f"{name}: duplicate {label} (also {store[val]})")
            else:
                store[val] = name
        expected = BASE if name == "index.html" else BASE + name
        if canon and canon != expected:
            failures.append(f"{name}: canonical {canon} != expected {expected}")
        if len(re.findall(r"<h1[\s>]", s)) != 1:
            failures.append(f"{name}: not exactly one H1")
        if 'lang="' not in s:
            failures.append(f"{name}: missing html lang")
        if "viewport" not in s:
            failures.append(f"{name}: missing viewport meta")
        if "noindex" in s:
            failures.append(f"{name}: unintended noindex")
        for block in re.findall(r'application/ld\+json">(.*?)</script>', s, re.S):
            try:
                json.loads(block)
            except json.JSONDecodeError as e:
                failures.append(f"{name}: JSON-LD parse error: {e}")
        for img in re.findall(r"<img[^>]*>", s):
            if "alt=" not in img:
                failures.append(f"{name}: img without alt: {img[:80]}")
            if "width=" not in img:
                warnings.append(f"{name}: img without width/height: {img[:80]}")
        for href in re.findall(r'href="([^"#]+)"', s):
            if href.startswith(("http", "mailto:", "style.css")):
                continue
            target = href.split("#")[0]
            if target and target not in names and not os.path.exists(os.path.join(docs, target)):
                failures.append(f"{name}: broken internal link {href}")

    sm_path = os.path.join(docs, "sitemap.xml")
    try:
        root = ET.parse(sm_path).getroot()
        ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = [e.text.strip() for e in root.findall(".//sm:loc", ns)]
    except ET.ParseError as e:
        failures.append(f"sitemap.xml: XML parse error: {e}")
        locs = []
    if len(locs) != len(set(locs)):
        failures.append("sitemap.xml: duplicate URLs")
    sitemap_pages = {("index.html" if u == BASE else u[len(BASE):]) for u in locs}
    for missing in sorted(names - sitemap_pages):
        failures.append(f"sitemap.xml: page not listed: {missing}")
    for extra in sorted(sitemap_pages - names):
        failures.append(f"sitemap.xml: URL with no page: {extra}")
    for u in locs:
        if not u.startswith(BASE):
            failures.append(f"sitemap.xml: non-canonical host URL: {u}")

    robots = open(os.path.join(docs, "robots.txt"), encoding="utf-8").read()
    if "Sitemap: " + BASE + "sitemap.xml" not in robots:
        failures.append("robots.txt: sitemap line missing/incorrect")
    if re.search(r"(?im)^Disallow:\s*/\s*$", robots):
        failures.append("robots.txt: blanket Disallow: / present")

    llms_path = os.path.join(docs, "llms.txt")
    if not os.path.exists(llms_path):
        failures.append("llms.txt: missing")
    else:
        llms = open(llms_path, encoding="utf-8").read()
        if "Universal Realism Intelligence" not in llms:
            failures.append("llms.txt: project name missing")
    version_file = os.path.join(docs, "..", "VERSION")
    if os.path.exists(version_file):
        ver = open(version_file, encoding="utf-8").read().strip()
        index = open(os.path.join(docs, "index.html"), encoding="utf-8").read()
        if f"URI v{ver}" not in index:
            failures.append(f"version mismatch: VERSION={ver} not in homepage footer")
        if os.path.exists(llms_path) and f"v{ver}" not in llms:
            failures.append(f"version mismatch: v{ver} not in llms.txt")

    print(f"Pages checked: {len(pages)} | sitemap URLs: {len(locs)}")
    for w in warnings:
        print("WARN:", w)
    for f in failures:
        print("FAIL:", f)
    print("RESULT:", "PASS" if not failures else f"{len(failures)} failure(s)")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
