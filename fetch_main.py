import json, urllib.request

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

main = get("https://api.github.com/repos/Aluminary/knox-demand/branches/main")
print("main sha:", main["commit"]["sha"])
print("protected:", main.get("protected"))

# tree of main
t = get(f"https://api.github.com/repos/Aluminary/knox-demand/git/trees/{main['commit']['sha']}?recursive=1")
print("main tree total:", len(t.get("tree",[])), "truncated:", t.get("truncated"))
content = [p["path"] for p in t.get("tree",[]) if p["path"].startswith("content/") and p["path"].endswith(".html")]
print("content/*.html at origin/main:", len(content))
slugs = sorted(p.replace("content/","").replace(".html","") for p in content)
with open("origin_main_slugs.txt","w") as f:
    f.write("\n".join(slugs))
print("wrote origin_main_slugs.txt")
