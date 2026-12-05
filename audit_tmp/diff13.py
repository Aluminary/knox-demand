import json, os

si = json.load(open("/tmp/si_live.json", encoding="utf-8"))["pages"]
si_slugs = {p["slug"] for p in si}
files = [f for f in os.listdir("content") if f.lower().endswith(".html")]
print("content html:", len(files))
diff = sorted(set(files) - si_slugs)
print("diff count:", len(diff))
for f in diff:
    print(repr(f), "exists:", os.path.exists(os.path.join("content", f)))