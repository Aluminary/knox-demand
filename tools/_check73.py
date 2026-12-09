import os, re

ROOT = "content"
targets = [
    "page11-lawn.html",
    "page33_hvac-duct-repair.html",
    "page36_hvac-furnace-repair.html",
    "page08-electrical.html",
    "page17-bathroom-sink.html",
    "page60_hvac-security-system.html",
    "page146_appliances-appliance-repair-guide.html",
]


def body_words(t):
    m = re.search(r"<main[^>]*>(.*?)</main>", t, re.S | re.I)
    body = m.group(1) if m else t
    for tag in ("header", "nav", "footer"):
        body = re.sub(rf"<{tag}.*?</{tag}>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<script.*?</script>", " ", body, flags=re.S | re.I)
    body = re.sub(r"<style.*?</style>", " ", body, flags=re.S | re.I)
    txt = re.sub(r"<[^>]+>", " ", body)
    return len(re.sub(r"\s+", " ", txt).split())


checks = {
    "page11-lawn.html": "A seasonal routine that prevents most problems",
    "page33_hvac-duct-repair.html": "A room-by-room airflow check",
    "page36_hvac-furnace-repair.html": "When a furnace keeps short-cycling",
}

for f in targets:
    p = os.path.join(ROOT, f)
    t = open(p, encoding="utf-8").read()
    desc = re.search(r'<meta[^>]*name="description"[^>]*content="([^"]*)"', t, re.I)
    d = desc.group(1) if desc else ""
    print(f"{f:55s} words={body_words(t):4d} desc={len(d):3d} emdash={'—' in t} "
          f"sections={sum(1 for k, v in checks.items() if k == f and v in t)}")