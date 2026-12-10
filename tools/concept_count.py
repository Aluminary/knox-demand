"""Count distinct basic concepts per page (concept captioning metric).

A "concept" is a distinct idea carried by an H2/H3 heading or a labeled
subsection. We normalize headings (strip numbering, punctuation, trailing
markers) and dedupe case/punctuation variants, then report distribution.
"""
import os
import re
import json
from collections import Counter

CONTENT = os.path.dirname(os.path.abspath(__file__)) + "/../content"


def norm(text):
    t = re.sub(r"<[^>]+>", "", text)
    t = t.replace("&amp;", "&").replace("&#8217;", "'").replace("&rsquo;", "'")
    t = re.sub(r"^\d+[.)]\s*", "", t)              # strip "1." numbering
    t = re.sub(r"\s+", " ", t).strip().lower()
    t = re.sub(r"[^a-z0-9'&]+", " ", t).strip()
    t = re.sub(r"\s+", " ", t)
    return t


def concepts(html):
    heads = re.findall(r"<h[23][^>]*>(.*?)</h[23]>", html, re.S | re.I)
    out = []
    seen = set()
    for h in heads:
        n = norm(h)
        if len(n) < 3:
            continue
        if n in seen:
            continue
        seen.add(n)
        out.append(n)
    return out


def main():
    pages = sorted(f for f in os.listdir(CONTENT) if f.endswith(".html"))
    rows = []
    for p in pages:
        h = open(os.path.join(CONTENT, p), encoding="utf-8", errors="ignore").read()
        rows.append((len(concepts(h)), p))
    rows.sort(reverse=True)
    dist = Counter(c for c, _ in rows)
    summary = {
        "pages": len(pages),
        "concepts_total": sum(c for c, _ in rows),
        "concepts_mean": round(sum(c for c, _ in rows) / len(pages), 1),
        "concepts_max": rows[0][0],
        "concepts_min": rows[-1][0],
        "distribution": {str(k): dist.get(k, 0) for k in range(0, 41)},
        "top": [{"page": p, "concepts": c} for c, p in rows[:15]],
        "bottom": [{"page": p, "concepts": c} for c, p in rows[-15:]],
    }
    with open(os.path.join(CONTENT, "concept-count.json"), "w") as f:
        json.dump(summary, f, indent=1)
    print("pages:", summary["pages"])
    print("concepts_total:", summary["concepts_total"])
    print("mean:", summary["concepts_mean"], "max:", summary["concepts_max"], "min:", summary["concepts_min"])
    print("top3:", rows[:3])


if __name__ == "__main__":
    main()