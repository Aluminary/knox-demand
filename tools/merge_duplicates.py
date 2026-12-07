#!/usr/bin/env python3
"""Merge exact-duplicate article pages with 301s and repoint internal links.

Default is a dry run. Use --apply to write _redirects, edit links and delete
retired files. A git commit is the rollback point.
"""
import argparse
import csv
import hashlib
import re
from collections import defaultdict
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"


def core_text(soup):
    for tag in soup(["script", "style", "noscript", "header", "footer"]):
        tag.decompose()
    body = re.sub(r"\s+", " ", soup.get_text(" ", strip=True)).lower()
    body = re.sub(
        r"(related guides|trusted resources|keep reading|frequently asked questions).*$",
        "",
        body,
        flags=re.S,
    )
    return body


def page_score(fname, h1):
    m = re.match(r"page(\d+)", fname)
    num = int(m.group(1)) if m else 99999
    repetitive = len(re.findall(r"home-repair-home-repair", h1))
    return (len(fname), repetitive, num)


def load_redirects():
    rules = {}
    path = CONTENT / "_redirects"
    if not path.exists():
        return rules
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        p = s.split()
        if len(p) >= 3 and p[2] == "301":
            rules[p[0].lstrip("/")] = p[1].lstrip("/")
    return rules


def resolve(src, rules, retire_map=None, seen=None):
    """Follow redirects and retirement maps to a final live URL."""
    seen = seen or set()
    cur = src
    for _ in range(100):
        if cur in seen:
            return cur
        seen.add(cur)
        nxt = None
        if retire_map and cur in retire_map:
            nxt = retire_map[cur]
        elif cur in rules:
            nxt = rules[cur]
        if not nxt or nxt == cur:
            return cur
        cur = nxt
    return cur


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    pages = sorted(CONTENT.glob("*.html"))
    groups = defaultdict(list)
    for p in pages:
        soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
        h1 = soup.find("h1")
        h1t = re.sub(r"\s+", " ", h1.get_text(" ", strip=True)).lower() if h1 else ""
        groups[hashlib.md5(core_text(soup).encode()).hexdigest()].append((p.name, h1t))

    dups = {k: v for k, v in groups.items() if len(v) > 1}
    rules = load_redirects()
    resolved_rules = {s: resolve(s, rules) for s in rules}

    plan = []
    for _, items in dups.items():
        ranked = sorted(items, key=lambda x: page_score(x[0], x[1]))
        usable = [x for x in ranked if x[0] not in resolved_rules] or ranked
        canon = usable[0][0]
        if canon in resolved_rules:
            others = [x for x in ranked if x[0] != canon and x[0] not in resolved_rules]
            if others:
                canon = others[0][0]
        for f, _ in ranked:
            if f != canon and f not in {p[0] for p in plan}:
                plan.append((f, canon))

    retired = {f for f, _ in plan}
    plan = [(f, c) for f, c in plan if c not in retired and c in {p.name for p in pages}]
    plan = sorted(set(plan))
    retire_map = dict(plan)

    print(f"duplicate groups: {len(dups)}")
    print(f"pages involved: {sum(len(v) for v in dups.values())}")
    print(f"retired pages: {len(plan)}")
    print(f"remaining pages after merge: {len(pages) - len(plan)}")
    print("sample:")
    for f, c in plan[:15]:
        print(f"  {f} -> {c}")

    if not args.apply:
        return 0

    # Rebuild _redirects: every source points at its final live target.
    final_rules = {}
    for src, dst in list(rules.items()) + plan:
        if src == dst:
            continue
        final_rules[src] = resolve(src, {**rules, **retire_map}, retire_map)
    for src, dst in list(final_rules.items()):
        if dst in retired:
            final_rules[src] = retire_map.get(dst, dst)
    final_rules = {s: resolve(s, final_rules, retire_map) for s in list(final_rules)}

    out = ["# Knox Demand 301 map - duplicate H1 merged to one canonical per job"]
    for s in sorted(final_rules):
        if final_rules[s] != s:
            out.append(f"/{s} /{final_rules[s]} 301")
    (CONTENT / "_redirects").write_text("\n".join(out) + "\n", encoding="utf-8")

    # Repoint internal links in surviving pages.
    for p in CONTENT.glob("*.html"):
        if p.name in retired:
            continue
        soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
        changed = False
        for a in soup.find_all("a", href=True):
            href = str(a["href"])
            pathpart, sep, frag = href.partition("#")
            query = ""
            if "?" in pathpart:
                pathpart, _, query = pathpart.partition("?")
            pathpart = re.sub(r"^/+", "", pathpart)
            m = re.fullmatch(r"(?:\./)?(.+?)\.html", pathpart)
            if m:
                key = m.group(1) + ".html"
                if key in retire_map:
                    new = retire_map[key] + (f"?{query}" if query else "")
                    if sep:
                        new += "#" + frag
                    a["href"] = new
                    changed = True
        if changed:
            p.write_text(str(soup), encoding="utf-8")

    for f, _ in plan:
        (CONTENT / f).unlink(missing_ok=True)

    with (ROOT / "tools" / "duplicate_merges.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["retired", "canonical"])
        w.writerows(plan)
    print(f"wrote {len(final_rules)} redirect rules and retired {len(plan)} files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())