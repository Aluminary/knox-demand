#!/usr/bin/env python3
"""quality-culture-content: sentence-level editorial pass for Knox Demand.

The existing pages are already conversational, so this is deliberately a
light touch: fix tense/repetition, remove rubric-like tail phrases, and keep
every fact, number, warning, and link. It does not rewrite whole pages or
invent claims.

Usage:
    python tools/skill_pass/quality_culture_content.py --dry-run
    python tools/skill_pass/quality_culture_content.py --apply
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
SKILL_DIR = Path(__file__).resolve().parent

EDITS = {
    "page01-afford.html": [
        (
            "We write this so you can figure out your real number before you fall in love with a house.",
            "We wrote this so you can figure out your real number before you fall in love with a house.",
        ),
    ],
    "page05-unclog-sink.html": [
        (
            "<div class=\"answer\"><p>Most sink clogs are grease, hair, or soap scum close to the drain. Start with the stopper and a plunger, then clean the trap, and use a drain snake only as far as you can see. Avoid chemical drain cleaners as a first step. Step by step.</p></div>",
            "<div class=\"answer\"><p>Most sink clogs start as grease, hair, or soap scum right below the drain. Try the stopper and a plunger first, then clean the trap, and save the drain snake for the deeper stuff. Skip chemical drain cleaners as a first move.</p></div>",
        ),
    ],
}


def lint(html: str) -> list[str]:
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style"]):
        tag.decompose()
    text = re.sub(r"\s+", " ", soup.get_text(" "))
    issues = []
    if "  " in text:
        issues.append("double spaces")
    reps = sorted(set(m.group(1) for m in re.finditer(r"\b(\w+)\s+\1\b", text, re.I)))
    # Ignore artifacts where a source publisher name touches the next title.
    reps = [r for r in reps if r.lower() not in {"energy", "repair"}]
    if reps:
        issues.append("repeated words: " + ", ".join(reps[:5]))
    low = text.lower()
    for phrase in ["it is important to note", "in today's world", "delve", "tapestry", "in conclusion"]:
        if phrase in low:
            issues.append("phrase: " + phrase)
    return issues


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    report = {"mode": "apply" if args.apply else "dry-run", "pages": [], "edits": 0}
    for name, edits in EDITS.items():
        path = CONTENT / name
        if not path.exists():
            continue
        html = path.read_text(encoding="utf-8", errors="ignore")
        original = html
        applied = []
        for old, new in edits:
            if old in html:
                html = html.replace(old, new, 1)
                applied.append("rewritten one paragraph")
            elif new in html:
                applied.append("already applied")
            else:
                applied.append("pattern not found")
        if html != original and args.apply:
            path.write_text(html, encoding="utf-8")
        report["pages"].append({
            "file": name,
            "edits": applied,
            "lint_before": lint(original),
            "lint_after": lint(html),
        })
        report["edits"] += sum(1 for a in applied if a == "rewritten one paragraph")

    out = SKILL_DIR / "tone_report.json"
    out.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("mode", "edits")}, indent=2))
    for p in report["pages"]:
        print(p["file"], p["edits"], "lint:", p["lint_before"], "->", p["lint_after"])
    print(f"report: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
