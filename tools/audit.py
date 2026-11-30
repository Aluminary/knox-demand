#!/usr/bin/env python3
"""Knox Demand SEO audit script."""
import json
import re
import sys
import urllib.request
import urllib.error

BASE = "https://5cd66aa1.knox-demand.pages.dev"
INDEX = "/c/Users/Nathans first comput/knox/tools/search-index.json"
OUT = "/c/Users/Nathans first comput/knox/tools/audit_results.csv"

def extract_fields(html, slug):
    title = ""
    h1 = ""
    meta_desc = ""
    schema = "MISSING"
    jsonld_count = 0

    # Title
    m = re.search(r'<title>(.*?)</title>', html, re.S)
    if m:
        title = m.group(1).strip()

    # H1
    m = re.search(r'<h1[^>]*>(.*?)</h1>', html, re.S)
    if m:
        h1 = re.sub(r'<[^>]+>', '', m.group(1)).strip()

    # Meta description
    m = re.search(r'<meta name=["\']description["\'][^>]*content=["\']([^"\']*)["\']', html, re.I)
    if m:
        meta_desc = m.group(1).strip()

    # JSON-LD schema
    jsonld_count = len(re.findall(r'<script type=["\']application/ld\+json["\'][^>]*>', html, re.I))
    if jsonld_count > 0:
        schema = f"OK({jsonld_count})"

    return title, h1, meta_desc, schema


def fetch_page(slug):
    url = BASE + "/" + slug
    status = 0
    html = ""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            status = resp.status
            html = resp.read().decode("utf-8", errors="replace")
            return status, html
    except urllib.error.HTTPError as e:
        status = e.code
        return status, ""
    except Exception:
        return status, ""


def main():
    with open(INDEX) as f:
        data = json.load(f)
    pages = data.get("pages", [])

    results = []
    missing_index = []
    total = len(pages)
    print(f"Audit started: {total} pages", flush=True)

    for i, p in enumerate(pages):
        slug = p.get("slug", "")
        success, html = fetch_page(slug)
        if success == 0:
            missing_index.append(slug)
            results.append((slug, "ERR", "", "", "", "", "NOT FETCHABLE"))
            if (i + 1) % 100 == 0:
                print(f"  {i+1}/{total} ... {len(results)} records so far", flush=True)
            continue

        title, h1, meta_desc, schema = extract_fields(html, slug)
        status = "OK" if status == 200 else "HTTP_ERR"
        missing = ""
        if not title:
            missing += "TITLE "
        if not meta_desc:
            missing += "META "
        if not h1:
            missing += "H1 "
        if schema == "MISSING":
            missing += "SCHEMA "
        if missing:
            status = "INCOMPLETE"

        results.append((slug, status, title, h1, meta_desc, schema, missing.strip() if missing else "OK"))

        if (i + 1) % 50 == 0:
            print(f"  {i+1}/{total} ... {len(results)} records so far", flush=True)

    # Write CSV
    with open(OUT, "w") as f:
        f.write("Page,HTTP,Title,H1,Meta,Schema,Status\n")
        for row in results:
            f.write(",".join(repr(r) if r else "" for r in row) + "\n")

    # Summary
    ok_count = sum(1 for r in results if r[5] == "OK" or (r[1] == 200 and not r[6]))
    incomplete = [r for r in results if r[6] != ""]
    err_count = sum(1 for r in results if r[1] == "ERR")
    http_err = [r for r in results if r[1] == "HTTP_ERR"]

    print(f"\n=== SUMMARY ===")
    print(f"Total pages checked: {len(results)}")
    print(f"OK: {ok_count}")
    print(f"Incomplete: {len(incomplete)}")
    print(f"Connection errors: {len(err_count)}")
    print(f"HTTP errors: {len(http_err)}")
    if incomplete:
        print(f"\nIncomplete pages ({len(incomplete)}):")
        for r in incomplete[:50]:
            print(f"  {r[0]}: {r[6]}")
    if http_err:
        print(f"\nHTTP error pages ({len(http_err)}):")
        for r in http_err[:20]:
            print(f"  {r[0]}: {r[1]}")

    print(f"\nResults written to {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
