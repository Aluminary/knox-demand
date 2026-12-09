#!/usr/bin/env python3
"""Apply a retired/canonical CSV: 301s, link rewrites, and file deletion."""
import csv
import re
from collections import defaultdict
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"


def load_rules():
    rules = {}
    p = CONTENT / "_redirects"
    if not p.exists():
        return rules
    for line in p.read_text(encoding="utf-8", errors="ignore").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        parts = s.split()
        if len(parts) >= 3 and parts[2] == "301":
            rules[parts[0].lstrip("/")] = parts[1].lstrip("/")
    return rules


def resolve(src, rules, retire_map, seen=None):
    seen = seen or set()
    cur = src
    for _ in range(100):
        if cur in seen:
            return cur
        seen.add(cur)
        nxt = retire_map.get(cur) or rules.get(cur)
        if not nxt or nxt == cur:
            return cur
        cur = nxt
    return cur


def main():
    plan = []
    with (ROOT / "tools" / "near_duplicate_merges.csv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            plan.append((row["retired"], row["canonical"]))
    plan = [(f, c) for f, c in plan if (CONTENT / f).exists() and (CONTENT / c).exists() and f != c]
    retired = {f for f, _ in plan}
    plan = [(f, c) for f, c in plan if c not in retired]
    retire_map = dict(plan)
    print(f"applying {len(plan)} merges")

    rules = load_rules()
    final = {}
    for src, dst in list(rules.items()) + plan:
        if src == dst:
            continue
        final[src] = resolve(src, {**rules, **retire_map}, retire_map)
    for src, dst in list(final.items()):
        if dst in retired:
            final[src] = retire_map.get(dst, dst)
    final = {s: resolve(s, final, retire_map) for s in list(final)}

    out = ["# Knox Demand 301 map - duplicate H1 merged to one canonical per job"]
    for s in sorted(final):
        if final[s] != s:
            out.append(f"/{s} /{final[s]} 301")
    (CONTENT / "_redirects").write_text("\n".join(out) + "\n", encoding="utf-8")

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
    print(f"retired {len(plan)} files; remaining {len(list(CONTENT.glob('*.html')))}")


if __name__ == "__main__":
    main()