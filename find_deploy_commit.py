import json, urllib.request

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

commits = get("https://api.github.com/repos/Aluminary/knox-demand/commits?per_page=100")
found = [c for c in commits if c["sha"].startswith("5cd66aa1") or c["commit"]["message"].startswith("5cd66aa1")]
print("matches for 5cd66aa1 in first 100 commits:", len(found))
for c in found:
    print(c["sha"], "|", c["commit"]["message"][:80])
if not found:
    print("not found in first 100 commits; total fetched:", len(commits))
