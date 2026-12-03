import json, urllib.request

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

# list recent commits on main
commits = get("https://api.github.com/repos/Aluminary/knox-demand/commits?per_page=30")
for c in commits:
    print(c["sha"][:12], "|", c["commit"]["message"][:70])
