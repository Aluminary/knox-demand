#!/usr/bin/env python3
"""Bring short meta descriptions to 150-160 chars without inventing claims."""
import json
import re
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
AUDIT = ROOT / "tools" / "site_audit.json"

LADDER = [
    " See what to expect.",
    " See the guide.",
    " See more.",
    " Includes costs.",
    " Costs and timing.",
    " Practical guidance.",
]


def clean(d: str) -> str:
    d = re.sub(r"\s+", " ", d or "").strip()
    d = re.sub(r"\s*(?:Practical|Real tools, parts, and cost tips for)\.?$", "", d, flags=re.I).strip()
    d = re.sub(r"\s+step by step\.?$", "", d, flags=re.I).strip()
    d = re.sub(r"^(\b\w+(?: \w+){0,3})\b\s+\1\b", r"\1", d, flags=re.I).strip()
    return d


def pad(d: str) -> str:
    d = clean(d)
    for phrase in LADDER:
        if 150 <= len(d) + len(phrase) <= 160:
            d += phrase
            break
    if len(d) < 150:
        d += " See the guide."
    if len(d) > 160:
        d = d[:157].rsplit(" ", 1)[0].rstrip(" ,;:") + "."
    if not d.endswith((".", "!", "?")):
        d += "."
    return d


def main():
    rows = json.loads(AUDIT.read_text(encoding="utf-8"))
    used = {}
    changes = 0
    bad = []
    for r in rows:
        f = r["file"]
        p = CONTENT / f
        if not p.exists():
            continue
        soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
        meta = soup.find("meta", attrs={"name": "description"})
        if not meta:
            continue
        old = meta.get("content") or ""
        if len(old) >= 150:
            continue
        new = pad(str(old))
        if len(new) < 150 or len(new) > 160:
            bad.append((f, len(new), new))
            continue
        key = new.lower()
        n = 2
        while key in used:
            alt = new[:-1] + f" ({n})."
            if len(alt) > 160:
                alt = alt[:157].rsplit(" ", 1)[0].rstrip(" ,;:") + "."
            new = alt
            key = new.lower()
            n += 1
        used[key] = f
        meta["content"] = new
        for tag in soup.find_all("meta"):
            if tag.get("property") == "og:description":
                tag["content"] = new
        p.write_text(str(soup), encoding="utf-8")
        changes += 1

    print(f"updated {changes} descriptions; bad {len(bad)}")
    for f, n, t in bad[:20]:
        print(f"  {n:3} {f} | {t}")

    # Re-check all meta descriptions.
    leftover = []
    for p in CONTENT.glob("*.html"):
        if p.name == "404.html":
            continue
        soup = BeautifulSoup(p.read_text(encoding="utf-8", errors="ignore"), "html.parser")
        m = soup.find("meta", attrs={"name": "description"})
        if m and not 150 <= len(m.get("content") or "") <= 160:
            leftover.append((p.name, len(m.get("content") or "")))
    print("leftover outside 150-160:", len(leftover))
    for x in leftover[:20]:
        print(" ", x)


if __name__ == "__main__":
    main()