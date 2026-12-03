import json, urllib.request

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

# resolve short sha to full commit
commit = get("https://api.github.com/repos/Aluminary/knox-demand/commits/5cd66aa1")
print("full sha:", commit["sha"], "message:", commit["commit"]["message"][:60])
full = commit["sha"]

# trees
try:
    t = get(f"https://api.github.com/repos/Aluminary/knox-demand/git/trees/{full}?recursive=1")
    print("trees total:", len(t.get("tree",[])), "truncated:", t.get("truncated"))
    trees = t.get("tree", [])
    content = [p["path"] for p in trees if p["path"].startswith("content/") and p["path"].endswith(".html")]
    print("content/*.html at deployed commit:", len(content))
    slugs = sorted(p.replace("content/","").replace(".html","") for p in content)
    with open("deployed_slugs.txt","w") as f:
        f.write("\n".join(slugs))
    print("wrote deployed_slugs.txt")
except Exception as e:
    print("tree error:", e)
