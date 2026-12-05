import os, json

base = r"C:\Users\Nathans first comput\knox"
for f in ["package.json", "wrangler.toml", "_redirects", "vercel.json"]:
    p = os.path.join(base, f)
    print("=====", f, "exists" if os.path.exists(p) else "MISSING")
    if os.path.exists(p):
        print(open(p, encoding="utf-8", errors="replace").read()[:2000])