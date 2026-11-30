#!/usr/bin/env python3
"""Knox Demand SEO audit - fast parallel version."""
import json
import os
import re
import subprocess
import sys

BASE = "https://5cd66aa1.knox-demand.pages.dev"
# Use the directory of this script as the base for local files
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(SCRIPT_DIR, "search-index.json")
OUT = os.path.join(SCRIPT_DIR, "audit_results.csv")

def extract_fields(html):
    title = ""
    h1 = ""
    meta_desc = ""
    schema = "MISSING"
    jsonld_count = 0

    m = re.search(r'<title>(.*?)</title>', html, re.S)
    if m:
        title = m.group(1).strip()

    m = re.search(r'<h1[^>]*>(.*?)</h1>', html, re.S)
    if m:
        h1 = re.sub(r'<[^>]+>', '', m.group(1)).strip()

    m = re.search(r'<meta name=["\']description["\'][^>]*content=["\']([^"\']*)["\']', html, re.I)
    if m:
        meta_desc = m.group(1).strip()

    m = re.search(r'<script type=["\']application/ld\+json["\'][^>]*>', html, re.I)
    if m:
        schema = "OK"
        jsonld_count = 1

    return title, h1, meta_desc, schema


def fetch_page(slug):
    url = BASE + "/" + slug
    try:
        # First, get HTTP status code using -D - (dump headers)
        r = subprocess.run(
            ["curl", "-sL", "--max-time", "10", "-D", "-", "-o", "/dev/null", url],
            capture_output=True, timeout=15
        )
        # Parse HTTP status from headers
        status = 0
        header_out = r.stdout.decode("utf-8", errors="replace")
        for line in header_out.split("\n"):
            if line.startswith("HTTP/"):
                parts = line.split()
                if len(parts) >= 2:
                    status = int(parts[1])
                break
        # Now fetch the actual content
        r2 = subprocess.run(
            ["curl", "-sL", "--max-time", "10", url],
            capture_output=True, timeout=15
        )
        html = r2.stdout.decode("utf-8", errors="replace") if r2.returncode == 0 else ""
        return status, html
    except Exception:
        return 0, ""


def main():
    with open(INDEX) as f:
        data = json.load(f)
    pages = data.get("pages", [])
    total = len(pages)
    print(f"Audit started: {total} pages", flush=True)

    results = []
    missing_index = []
    workers = 16
    batch_size = 50

    for start in range(0, total, batch_size):
        batch = pages[start:start+batch_size]
        batch_results = []
        for p in batch:
            slug = p.get("slug", "")
            success, html = fetch_page(slug)
            if success != 0:
                missing_index.append(slug)
                batch_results.append((slug, "ERR", "", "", "", "", "NOT FETCHABLE"))
                continue
            title, h1, meta_desc, schema = extract_fields(html)
            status = "OK" if 200 <= success < 400 else "HTTP_ERR"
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
            batch_results.append((slug, success, title, h1, meta_desc, schema, missing.strip() if missing else "OK"))
        results.extend(batch_results)
        print(f"  {start+len(batch)}/{total} ... {len(results)} records", flush=True)

    # Write CSV with proper quoting
    with open(OUT, "w") as f:
        f.write("Page,HTTP,Title,H1,Meta,Schema,Status\n")
        for row in results:
            f.write(",".join(str(c) for c in row) + "\n")

    ok_count = sum(1 for r in results if r[6] == "OK" and str(r[1]) == "200")
    incomplete = [r for r in results if r[6] != ""]
    err_count = sum(1 for r in results if r[6] == "NOT FETCHABLE")
    http_err = [r for r in results if r[6] == "NOT FETCHABLE"]
    total_200 = sum(1 for r in results if str(r[1]) == "200")

    print(f"\n=== SUMMARY ===")
    print(f"Total pages checked: {len(results)}")
    print(f"Pages with HTTP 200: {total_200}")
    print(f"OK (complete): {ok_count}")
    print(f"Incomplete: {len(incomplete)}")
    print(f"Connection errors: {err_count}")
    print(f"Fetch failures: {len(http_err)}")
    if incomplete:
        print(f"\nIncomplete pages ({len(incomplete)}):")
        for r in incomplete[:50]:
            print(f"  {r[0]}: {r[6]}")
    if http_err:
        print(f"\nFetch failure pages ({len(http_err)}):")
        for r in http_err[:20]:
            print(f"  {r[0]}: {r[1]}")
    print(f"\nResults written to {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
