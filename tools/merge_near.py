#!/usr/bin/env python3
"""Find near-duplicate pages (same title, >=95% shared words) and plan a 301 merge.

Dry run by default; --apply writes tools/near_duplicate_merges.csv.
"""
import argparse
import csv
import re
from collections import defaultdict
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"


def core_text(path: Path):
    soup = BeautifulSoup(path.read_text(encoding="utf-8", errors="ignore"), "html.parser")
    for tag in soup(["script", "style", "noscript", "header", "footer"]):
        tag.decompose()
    text = soup.get_text(" ", strip=True).lower()
    text = re.sub(
        r"(related guides|trusted resources|keep reading|frequently asked questions).*$",
        "",
        text,
        flags=re.S,
    )
    return set(re.findall(r"[a-z0-9]+", text))


def jaccard(a, b):
    return len(a & b) / len(a | b) if (a or b) else 0.0


class UF:
    def __init__(self, items):
        self.p = {i: i for i in items}

    def find(self, x):
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.p[rb] = ra


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    rows = []
    cores = {}
    for p in sorted(CONTENT.glob("*.html")):
        if p.name == "404.html":
            continue
        soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
        title = soup.title.get_text(" ", strip=True) if soup.title else p.name
        base = re.sub(r" \d+$", "", title).strip().lower()
        cores[p.name] = core_text(p)
        rows.append((p.name, base))

    groups = defaultdict(list)
    for name, base in rows:
        groups[base].append(name)

    plan = []
    for base, files in groups.items():
        if len(files) < 2:
            continue
        uf = UF(files)
        for i in range(len(files)):
            for j in range(i + 1, len(files)):
                if jaccard(cores[files[i]], cores[files[j]]) >= 0.95:
                    uf.union(files[i], files[j])
        clusters = defaultdict(list)
        for f in files:
            clusters[uf.find(f)].append(f)
        for members in clusters.values():
            if len(members) < 2:
                continue
            members = sorted(members, key=lambda x: (len(x), x))
            canon = members[0]
            for retired in members[1:]:
                plan.append((retired, canon, base[:90]))

    plan = sorted(set(plan))
    print(f"near-duplicate merges: {len(plan)}")
    for retired, canon, base in plan[:40]:
        print(f"  {retired} -> {canon}")
    if not args.apply:
        return 0

    with (ROOT / "tools" / "near_duplicate_merges.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["retired", "canonical", "topic"])
        w.writerows(plan)
    print(f"wrote tools/near_duplicate_merges.csv ({len(plan)} rows)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())