import os
import re
import sys

sys.path.insert(0, "tools")
import build_batch73 as b

ROOT = "content"


def fix_description_line(path, desc):
    t = open(path, encoding="utf-8").read()
    pattern = re.compile(r'^<meta content=".*name="description"/>$', re.M | re.I)

    def repl(_m):
        return '<meta content="' + desc + '" name="description"/>'

    new, n = pattern.subn(repl, t, count=1)
    assert n == 1, (path, n)
    open(path, "w", encoding="utf-8").write(new)
    print("fixed", path, len(desc))


def fix_og_description(path, desc):
    t = open(path, encoding="utf-8").read()
    pattern = re.compile(r'^<meta content=".*property="og:description"/>$', re.M | re.I)

    def repl(_m):
        return '<meta content="' + desc + '" property="og:description"/>'

    new, n = pattern.subn(repl, t, count=1)
    assert n == 1, (path, n)
    open(path, "w", encoding="utf-8").write(new)
    print("fixed og", path, len(desc))


def main():
    for page, desc in b.DESCRIPTIONS.items():
        fix_description_line(os.path.join(ROOT, page), desc)
    fix_og_description(
        os.path.join(ROOT, "page60_hvac-security-system.html"), b.OG_DESCRIPTION
    )

    fixes = {
        "about.html": (
            'href="/page129_maintenance-maintenance-providers.html"',
            'href="/page113_maintenance-maintenance.html"',
        ),
        "privacy.html": (
            'href="/page194_handyman-handyman.html"',
            'href="/page133_handyman-handyman.html"',
        ),
    }
    for page, (old, new) in fixes.items():
        p = os.path.join(ROOT, page)
        t = open(p, encoding="utf-8").read()
        if new in t:
            print("already", page)
            continue
        assert old in t, (page, old)
        open(p, "w", encoding="utf-8").write(t.replace(old, new, 1))
        print("fixed link", page)


if __name__ == "__main__":
    main()