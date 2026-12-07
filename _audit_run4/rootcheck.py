import os, re, urllib.request

root_html = [f for f in os.listdir(".") if re.match(r"^page\d+", f) and f.endswith(".html")]
content = set(os.listdir("content"))
extra = sorted(f for f in root_html if f not in content)
print("root page*:", len(root_html), "not in content:", len(extra))
print("sample extra:", extra[:15])

BASE = "https://5cd66aa1.knox-demand.pages.dev"
for f in extra[:5]:
    try:
        req = urllib.request.Request(BASE + "/" + f, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read(3000).decode("utf-8", "replace")
            m = re.search(r"<title>(.*?)</title>", body, re.S | re.I)
            print(f, r.status, len(body), "|", (m.group(1).strip() if m else "")[:80])
    except Exception as e:
        print(f, "ERR", e)