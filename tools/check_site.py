# -*- coding: utf-8 -*-
"""Quick QA for the static site: broken internal links/assets, JSON-LD validity, titles, descriptions, h1, canonical, alt text.
Run from repo root:  python3 tools/check_site.py"""
import os, re, sys, json
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BASE = "https://raufokz.github.io/Abdur-Rauf/"
SKIP = {".git", "node_modules", "tools", "assets"}
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.links = []; s.ids = set(); s.h1 = 0; s.title = ""; s.desc = ""; s.canon = ""; s.ld = []; s.noalt = 0; s._t = False; s._ld = False; s._buf = ""; s.robots = ""
    def handle_starttag(s, t, a):
        a = dict(a)
        if "id" in a: s.ids.add(a["id"])
        if t == "h1": s.h1 += 1
        if t == "title": s._t = True
        if t == "a" and a.get("href"): s.links.append(a["href"])
        if t in ("img", "script", "source") and a.get("src"): s.links.append(a["src"])
        if t == "link" and a.get("href") and a.get("rel") in ("stylesheet", "icon"): s.links.append(a["href"])
        if t == "img" and "alt" not in a: s.noalt += 1
        if t == "meta" and a.get("name") == "description": s.desc = a.get("content", "")
        if t == "meta" and a.get("name") == "robots": s.robots = a.get("content", "")
        if t == "link" and a.get("rel") == "canonical": s.canon = a.get("href", "")
        if t == "script" and a.get("type") == "application/ld+json": s._ld = True; s._buf = ""
    def handle_endtag(s, t):
        if t == "title": s._t = False
        if t == "script" and s._ld: s._ld = False; s.ld.append(s._buf)
    def handle_data(s, d):
        if s._t: s.title += d
        if s._ld: s._buf += d
pages = {}
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in SKIP and not d.startswith(".")]
    for f in fn:
        if f.endswith(".html"):
            p = os.path.join(dp, f); rel = os.path.relpath(p, ROOT); pr = P(); pr.feed(open(p, encoding="utf-8").read()); pages[rel] = pr
errs = []; titles = {}; descs = {}
for rel, pr in sorted(pages.items()):
    if rel in ("index-classic.html", "style-directions.html", "404.html"): continue
    for l in pr.links:
        if re.match(r"(https?:|mailto:|tel:|data:|javascript:|//)", l): continue
        path, _, frag = l.partition("#"); path = unquote(path.split("?")[0])
        tgt = os.path.normpath(os.path.join(ROOT, os.path.dirname(rel), path)) if path else os.path.join(ROOT, rel)
        if os.path.isdir(tgt): tgt = os.path.join(tgt, "index.html")
        if not os.path.exists(tgt): errs.append(f"{rel}: broken link {l}"); continue
        if frag and tgt.endswith(".html"):
            r2 = os.path.relpath(tgt, ROOT)
            if r2 in pages and frag not in pages[r2].ids: errs.append(f"{rel}: missing anchor {l}")
    for j in pr.ld:
        try: json.loads(j)
        except Exception as e: errs.append(f"{rel}: bad JSON-LD ({e})")
    if pr.h1 != 1: errs.append(f"{rel}: {pr.h1} h1")
    if not pr.title.strip(): errs.append(f"{rel}: no title")
    if not 20 < len(pr.desc) < 330: errs.append(f"{rel}: description length {len(pr.desc)}")
    exp = BASE + rel.replace("index.html", "")
    if "noindex" not in pr.robots and pr.canon != exp: errs.append(f"{rel}: canonical {pr.canon} != {exp}")
    if pr.noalt: errs.append(f"{rel}: {pr.noalt} imgs without alt")
    titles.setdefault(pr.title.strip(), []).append(rel); descs.setdefault(pr.desc, []).append(rel)
for d, name in ((titles, "title"), (descs, "description")):
    for k, v in d.items():
        if len(v) > 1: errs.append(f"duplicate {name}: {v}")
print(len(pages), "pages checked;", len(errs), "problems")
print("\n".join(errs[:120]))
sys.exit(1 if errs else 0)
