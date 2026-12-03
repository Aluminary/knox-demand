import json, urllib.request

url = "https://api.github.com/repos/Aluminary/knox-demand/git/trees/5cd66aa1?recursive=1"
req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
with urllib.request.urlopen(req, timeout=60) as r:
    d = json.load(r)
print("sha:", d.get("sha"), "total:", len(d.get("tree",[])), "truncated:", d.get("truncated"))
trees = d.get("tree", [])
html = [t["path"] for t in trees if t["path"].endswith(".html")]
print("total html files at deployed commit:", len(html))
content = [p for p in html if p.startswith("content/")]
print("content/*.html at deployed commit:", len(content))
slugs = sorted(p.replace("content/","").replace(".html","") for p in content)
# write to file
with open("deployed_slugs.txt","w") as f:
    f.write("\n".join(slugs))
print("wrote deployed_slugs.txt")
