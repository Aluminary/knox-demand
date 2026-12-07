import json, os, re
from collections import defaultdict, Counter

rows = json.load(open("_audit/final_20261206_1945.json", encoding="utf-8"))
index = json.load(open("search-index.json", encoding="utf-8"))["pages"]
si = {p["slug"]: p for p in index}

def fmt_len(x):
    return f"{len(x)}" if x else "MISSING"

def schema(r):
    t = r.get("ld_types") or []
    s = "+".join(t) if t else "NONE"
    if r.get("ld_invalid"):
        s += " [INVALID JSON]"
    if r.get("malformed_host"):
        s += " [BAD HOST]"
    if "FAQPage" in t and r.get("faq_questions", 0) == 0:
        s += " [EMPTY FAQ]"
    if "Article" in t and not any(r.get("article_fields") or []):
        s += " [ARTICLE NO FIELDS]"
    return s

def status(r):
    out = []
    if r.get("soft_404"):
        out.append("SOFT 404 (homepage body)")
    if not r.get("meta"):
        out.append("no meta")
    elif len(r["meta"]) < 150:
        out.append(f"meta {len(r['meta'])}<150")
    if r.get("h1_count", 0) == 0:
        out.append("no H1")
    if r.get("h1_count", 0) > 1:
        out.append("multi H1")
    if r.get("ld_blocks", 0) == 0:
        out.append("no JSON-LD")
    if r.get("ld_invalid", 0) > 0:
        out.append("invalid JSON-LD")
    if r.get("malformed_host"):
        out.append("malformed JSON-LD host")
    if "FAQPage" in (r.get("ld_types") or []) and r.get("faq_questions", 0) == 0:
        out.append("FAQPage empty")
    if not r.get("canonical"):
        out.append("no canonical")
    if "noindex" in (r.get("x_robots") or "").lower():
        out.append("noindex")
    if r["path"] not in si:
        out.append("not in search-index")
    if r["path"] in si and r.get("title_differs"):
        out.append("title != index")
    return "; ".join(out) if out else "OK"

print("=== NOT IN INDEX ===")
for r in rows:
    if r["path"] not in si:
        print(r["path"], r["http"], r["bytes"], "SOFT" if r.get("soft_404") else "real", "|", r["title"][:80])

print("\n=== MISSING META ===")
for r in rows:
    if not r.get("meta"):
        print(r["path"], "|", r["title"][:90])

print("\n=== META 150-160 ===")
for r in rows:
    if r.get("meta") and 150 <= len(r["meta"]) <= 160:
        print(r["path"], len(r["meta"]), "|", r["title"][:90])

print("\n=== TITLE 50-60 ===")
for r in rows:
    if 50 <= r.get("title_len", 0) <= 60:
        print(r["path"], r["title_len"], "|", r["title"])

print("\n=== TITLE >60 ===")
for r in rows:
    if r.get("title_len", 0) > 60:
        print(r["path"], r["title_len"], "|", r["title"])

print("\n=== NO H1 ===")
for r in rows:
    if r.get("h1_count", 0) == 0:
        print(r["path"], "|", r["title"])

print("\n=== EMPTY FAQ ===")
for r in rows:
    if "FAQPage" in (r.get("ld_types") or []) and r.get("faq_questions", 0) == 0:
        print(r["path"], "|", r["title"][:90])

print("\n=== MALFORMED LD HOST ===")
for r in rows:
    if r.get("malformed_host"):
        print(r["path"], "|", r["title"][:90])

print("\n=== NON-TEMPLATE PAGES (not pageNN_* duplicates) ===")
# templates: paths pageNN_* whose title appears more than once
groups = defaultdict(list)
for r in rows:
    if r.get("title"):
        groups[r["title"]].append(r["path"])
template_titles = {t for t, v in groups.items() if len(v) > 1}
hand = [r for r in rows if r["path"] in si and r["title"] not in template_titles]
print("hand-written:", len(hand))
for r in sorted(hand, key=lambda x: x["path"]):
    print(f"{r['path']:48} {r['http']} | {r['title'][:70]} | H1:{r['h1_count']} | META:{fmt_len(r['meta'])} | SCHEMA:{schema(r)} | {status(r)}")

print("\n=== TEMPLATE GROUPS ===")
tpl = [r for r in rows if r["path"] in si and r["title"] in template_titles]
print("template rows:", len(tpl), "groups:", len(template_titles))
for t, v in sorted(groups.items(), key=lambda kv: -len(kv[1]))[:12]:
    if t in template_titles:
        ex = next(r for r in rows if r["title"] == t)
        print(f"{len(v):4} | {t[:90]} | H1:{ex['h1_count']} | META:{fmt_len(ex['meta'])} | SCHEMA:{schema(ex)}")

print("\n=== ALL ROW COUNTS ===")
print("total", len(rows), "in index", sum(1 for r in rows if r["path"] in si), "not", sum(1 for r in rows if r["path"] not in si))
print("soft 404", sum(1 for r in rows if r.get("soft_404")))
print("no meta", sum(1 for r in rows if not r.get("meta")))
print("meta<150", sum(1 for r in rows if r.get("meta") and len(r["meta"]) < 150))
print("meta 150-160", sum(1 for r in rows if r.get("meta") and 150 <= len(r["meta"]) <= 160))
print("title<50", sum(1 for r in rows if r.get("title_len", 0) < 50))
print("title 50-60", sum(1 for r in rows if 50 <= r.get("title_len", 0) <= 60))
print("title>60", sum(1 for r in rows if r.get("title_len", 0) > 60))
print("no h1", sum(1 for r in rows if r.get("h1_count", 0) == 0))
print("multi h1", sum(1 for r in rows if r.get("h1_count", 0) > 1))
print("no ld blocks", sum(1 for r in rows if r.get("ld_blocks", 0) == 0))
print("bad ld host", sum(1 for r in rows if r.get("malformed_host")))
print("empty faq", sum(1 for r in rows if "FAQPage" in (r.get("ld_types") or []) and r.get("faq_questions", 0) == 0))
print("no canonical", sum(1 for r in rows if not r.get("canonical")))
print("noindex", sum(1 for r in rows if "noindex" in (r.get("x_robots") or "").lower()))
