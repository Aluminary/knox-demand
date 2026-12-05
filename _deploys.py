import json, urllib.request
for dep in ["5cd66aa1", "a2d8cfc8", "e70725fe", "e139562f", "6a017ec2"]:
    try:
        r = urllib.request.urlopen(urllib.request.Request(
            f"https://{dep}.knox-demand.pages.dev/search-index.json",
            headers={"User-Agent": "Mozilla/5.0"}), timeout=20)
        d = json.load(r)
        print(dep, "SI pages:", len(d.get("pages", [])))
    except Exception as e:
        print(dep, "ERR", str(e)[:60])