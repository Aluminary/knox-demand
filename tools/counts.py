import os

root = "content"
srcs = set()
for line in open(f"{root}/_redirects", encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#"):
        srcs.add(line.split()[0].lstrip("/"))

live = [f for f in sorted(os.listdir(root)) if f.endswith(".html") and f not in srcs]
blobs = [f for f in live if "what causes it" in open(f"{root}/{f}", encoding="utf-8", errors="ignore").read().lower()]
chrome = {"index.html", "browse.html", "search.html", "glossary.html", "about.html", "contact.html", "terms.html"}
stories = {"page500-story-home-journey.html", "page501-story-home-fixes-planting.html"}
print("live:", len(live))
print("blobs:", len(blobs))
print("chrome:", len(chrome))
print("stories:", len(stories))
print("finished:", len(live) - len(blobs) - len(chrome) - len(stories))
print("blob list:")
for f in blobs:
    print("  ", f)