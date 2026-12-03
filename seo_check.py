import json, urllib.request

URL = "https://5cd66aa1.knox-demand.pages.dev"

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read()

def main():
    st, body = get(URL + "/")
    print("HOMEPAGE / HTTP:", st)

    st, body = get(URL + "/search-index.json")
    pages = json.loads(body)["pages"]
    print("search-index pages:", len(pages))
    with open("si.json", "wb") as f:
        f.write(body)

    st, body = get(URL + "/sitemap.xml")
    print("sitemap.xml HTTP:", st, "bytes:", len(body))

    st, body = get(URL + "/robots.txt")
    print("robots.txt HTTP:", st, "bytes:", len(body), "ct:", body[:20])

    slugs = [p["slug"] for p in pages]
    print("Slugs:", slugs[:5], "...", slugs[-3:])

    missing = []
    for slug in slugs:
        path = slug[:-5] if slug.endswith(".html") else slug
        st, _ = get(URL + "/" + path)
        if st != 200:
            missing.append((slug, st))
    print("Non-200 pages:", missing)

if __name__ == "__main__":
    main()
