import json, urllib.request, urllib.error

BASE = "https://5cd66aa1.knox-demand.pages.dev"

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        r = urllib.request.urlopen(req, timeout=20)
        return r.status, r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return None, str(e)

# Check the 6 content files not in index
for slug in ["about.html", "glossary.html", "page08-electrical.html", "search.html",
             "page500-story-home-journey.html.html", "page501-story-home-fixes-planting.html.html"]:
    st, body = fetch(BASE + "/" + slug)
    title = ""
    t = __import__("re").search(r'<title>(.*?)</title>', body, __import__("re").S)
    if t: title = t.group(1).strip()
    print("%-55s HTTP %s  title=%r" % (slug, st, title[:50]))

# Also check: does sitemap list all pages?
st, xml = fetch(BASE + "/sitemap.xml")
print("\nsitemap status:", st, "len:", len(xml))
import re
urls = re.findall(r'<loc>(.*?)</loc>', xml, re.S)
print("sitemap urls:", len(urls))
print("sample:", urls[:3])
print("all end .html:", all(u.endswith(".html") for u in urls))
