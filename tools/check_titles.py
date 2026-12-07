import re
for f in ["page17-bathroom-sink.html", "page222_sink-sink-repair.html", "page226_sink-sink-repair-tips.html", "page228_sink-sink-repairs.html", "page236_sink-sink-repair-cost.html", "page05-unclog-sink.html", "page122_deck-deck-repair.html", "page126_deck-deck-repair-tips.html", "page130_deck-deck-repair-checklist.html", "page134_deck-deck-repair-guide.html", "page138_deck-deck-repair-services.html", "page124_hearing-hearing-repair.html", "page132_hearing-hearing-repair-checklist.html", "page136_hearing-hearing-repair-guide.html", "page138_hearing-hearing-repair-cost.html", "page140_hearing-hearing-repair-services.html"]:
    try:
        h = open(f"content/{f}", encoding="utf-8").read()
    except FileNotFoundError:
        print("MISSING", f)
        continue
    t = re.search(r"<title>(.*?)</title>", h, re.S | re.I)
    print(f, "->", re.sub(r"\s+", " ", t.group(1)).strip() if t else "NO TITLE")