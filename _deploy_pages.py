#!/usr/bin/env python3
"""
Deploy the content folder to Cloudflare Pages using the legacy X-Auth-Key format.
Wrangler v4 expects API tokens; this uses the direct Pages API.
"""
import json
import os
import sys
import zipfile
import urllib.request
import io

ACCOUNT_ID = "cde6c135fc967047a8c9e7232d70632c"
PROJECT = "knox-demand"
# API key is read from the environment; never hardcode secrets in the repo.
API_KEY = os.environ.get("CF_API_KEY", "")
EMAIL = os.environ.get("CF_EMAIL", "nathan.saunders@soft-where.com")
SRC_DIR = "content"

def api_get(url):
    req = urllib.request.Request(url, headers={
        "X-Auth-Key": API_KEY,
        "X-Auth-Email": EMAIL,
    })
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode())

def api_post(url, data, headers=None):
    h = {
        "X-Auth-Key": API_KEY,
        "X-Auth-Email": EMAIL,
        "Content-Type": "application/zip",
    }
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, data=data, headers=h, method="POST")
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode())

# Create a zip of the content directory
print(f"Zipping {SRC_DIR}/ ...")
buf = io.BytesIO()
with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
    for root, _, files in os.walk(SRC_DIR):
        for fn in files:
            full = os.path.join(root, fn)
            arc = os.path.relpath(full, SRC_DIR)
            zf.write(full, arc)
buf.seek(0)
zip_bytes = buf.getvalue()
print(f"Zip size: {len(zip_bytes)} bytes")

# Create a new deployment
print(f"Creating deployment for {PROJECT}...")
url = f"https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/pages/projects/{PROJECT}/deployments"
result = api_post(url, zip_bytes, {"Content-Type": "application/zip"})
print(json.dumps(result, indent=2)[:2000])
