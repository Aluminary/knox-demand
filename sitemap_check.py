import json, urllib.request

URL = "https://5cd66aa1.knox-demand.pages.dev"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read()

def main():
    st, body = get(URL + "/sitemap.xml")
    print("=== sitemap.xml ===")
    print("HTTP:", st, "bytes:", len(body))
    print(body[:800].decode(errors='replace'))

    st, body = get(URL + "/robots.txt")
    print("\n=== robots.txt ===")
    print("HTTP:", st, "bytes:", len(body))
    print(body[:800].decode(errors='replace'))

    # Load search-index.json slugs
    st, body = get(URL + "/search-index.json")
    pages = json.loads(body)["pages"]
    slugs = [p["slug"] for p in pages]

    # Collect all HTML slugs from sitemap
    import re
    sitemap_text = body.decode(errors='replace')
    sitemap_slugs = re.findall(r'<loc>([^<]+)</loc>', sitemap_text)
    sitemap_slugs = [s.replace('/','') for s in sitemap_slugs]
    # fallback: if not XML, extract from HTML
    if not sitemap_slugs:
        sitemap_slugs = re.findall(r'href="([^"]+)"', sitemap_text)

    print("\n=== search-index vs sitemap ===")
    print("search-index slugs:", len(slugs))
    print("sitemap slugs:", len(sitemap_slugs))
    si_set = set(slugs)
    sm_set = set(sitemap_slugs)
    print("In search-index but not sitemap:", sorted(si_set - sm_set)[:20])
    print("In sitemap but not search-index:", sorted(sm_set - si_set)[:20])

if __name__ == "__main__":
    main()
