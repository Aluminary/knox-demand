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
        # First, get HTTP status code using -D - (dump headers) with -L to follow redirects
        r = subprocess.run(
            ["curl", "-sL", "--max-time", "10", "-D", "-", "-o", "/dev/null", url],
            capture_output=True, timeout=15
        )
        # Parse HTTP status from headers (get the LAST status, after redirects)
        status = 0
        header_out = r.stdout.decode("utf-8", errors="replace")
        for line in reversed(header_out.split("\n")):
            if line.startswith("HTTP/"):
                parts = line.split()
                if len(parts) >= 2:
                    status = int(parts[1])
                break
        # Now fetch the actual content (with -L to follow redirects)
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
    total_200 = 0
    missing_fetch = []
    incomplete = []
    batch_size = 50

    for start in range(0, total, batch_size):
        batch = pages[start:start+batch_size]
        for p in batch:
            slug = p.get("slug", "")
            status, html = fetch_page(slug)
            if status != 200:
                missing_fetch.append(slug)
                results.append((slug, status, "", "", "", "", "NOT FETCHABLE"))
                continue
            title, h1, meta_desc, schema = extract_fields(html)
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
                incomplete.append(slug)
                status = "INCOMPLETE"
            results.append((slug, status, title, h1, meta_desc, schema, missing.strip() if missing else "OK"))
        print(f"  {start+len(batch)}/{total} ... {len(results)} records", flush=True)

    # Write CSV with proper quoting
    with open(OUT, "w") as f:
        f.write("Page,HTTP,Title,H1,Meta,Schema,Status\n")
        for row in results:
            f.write(",".join(str(c) for c in row) + "\n")

    ok_count = sum(1 for r in results if r[6] == "OK" and str(r[1]) == "200")
    incomplete_pages = [r for r in results if str(r[1]) == "200" and r[6] != "OK"]
    http_err_pages = [r for r in results if str(r[1]) != "200" and r[6] != "NOT FETCHABLE"]
    total_200 = sum(1 for r in results if str(r[1]) == "200")
    missing_meta = [r for r in results if r[6] == "META"]
    missing_h1 = [r for r in results if r[6] == "H1"]
    missing_schema = [r for r in results if r[6] == "SCHEMA"]

    print(f"\n=== SUMMARY ===")
    print(f"Total pages checked: {len(results)}")
    print(f"Pages with HTTP 200: {total_200}")
    print(f"OK (complete): {ok_count}")
    print(f"Incomplete (HTTP 200, missing fields): {len(incomplete_pages)}")
    print(f"Connection errors: {len(http_err_pages)}")
    print(f"NOT FETCHABLE: {sum(1 for r in results if r[6] == 'NOT FETCHABLE')}")
    if missing_meta:
        print(f"\nMissing Meta Description: {len(missing_meta)}")
        for r in missing_meta[:20]:
            print(f"  {r[0]}: {r[6]}")
    if missing_h1:
        print(f"\nMissing H1: {len(missing_h1)}")
        for r in missing_h1[:20]:
            print(f"  {r[0]}: {r[6]}")
    if missing_schema:
        print(f"\nMissing JSON-LD Schema: {len(missing_schema)}")
        for r in missing_schema[:20]:
            print(f"  {r[0]}: {r[6]}")
    print(f"\nResults written to {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
