import re, requests
from collections import Counter
r = requests.get("https://knox-demand.pages.dev/sitemap.xml", timeout=60)
urls = re.findall(r"<loc>(.*?)</loc>", r.text)
hosts = Counter(u.split("/")[2] for u in urls)
print("sitemap bytes", len(r.text), "urls", len(urls))
print("hosts:", hosts)
print("first 3:", urls[:3])
print("last 3:", urls[-3:])