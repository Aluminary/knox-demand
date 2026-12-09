#!/usr/bin/env python3
"""
Replace the broken template blocks:
  - "What Causes It" rendered as a fragmented word (<li>C</li><li>o</li>...).
  - "What You'll Need: Not applicable to hiring; ..." on service pages.

Usage: python3 tools/fix_broken_blocks.py [--apply]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "content"
APPLY = "--apply" in sys.argv

CHECK_FIRST = """<h2>What to check first</h2>
<ul class="plain">
<li>Note when the problem started and what changed right before it.</li>
<li>Turn off power or water at the source if you can do so safely.</li>
<li>Look for the visible cause: a leak, clog, loose part, burnt-out bulb, or damaged seal.</li>
<li>Try the simplest fix first (filter, battery, connection, setting) before calling a pro.</li>
</ul>"""

HAVE_READY = """<h2>Have ready</h2>
<ul class="plain">
<li>A plain description of the job and when it can be done.</li>
<li>Access details, parking, pets, and any gate or code instructions.</li>
<li>Photos or a rough sketch, plus any existing quote or invoice.</li>
</ul>"""

causes_re = re.compile(
    r"<h2>What Causes It</h2>\s*<ul class=\"plain\">(.*?)</ul>",
    re.S | re.I,
)
need_re = re.compile(
    r"<h2>What You'll Need</h2>\s*<ul class=\"plain\">\s*<li>Not applicable to hiring;.*?</li>\s*</ul>",
    re.S | re.I,
)


def is_letter_list(body):
    items = re.findall(r"<li>(.*?)</li>", body, flags=re.S)
    if not items:
        return False
    for it in items:
        txt = re.sub(r"<[^>]+>", "", it).strip()
        if not re.fullmatch(r"[A-Za-z ]*", txt):
            return False
        if len(txt) > 3:
            return False
    return True


changed_causes = changed_need = pages = 0
for p in sorted(ROOT.glob("*.html")):
    t = p.read_bytes().decode("utf-8", errors="replace")
    orig = t

    def causes_repl(m):
        global changed_causes
        if not is_letter_list(m.group(1)):
            return m.group(0)
        changed_causes += 1
        return CHECK_FIRST

    t = causes_re.sub(causes_repl, t)

    def need_repl(m):
        global changed_need
        changed_need += 1
        return HAVE_READY

    t = need_re.sub(need_repl, t)

    if t != orig:
        pages += 1
        if APPLY:
            p.write_bytes(t.encode("utf-8"))

print(f"APPLY={APPLY} pages_changed={pages} causes_blocks={changed_causes} need_blocks={changed_need}")