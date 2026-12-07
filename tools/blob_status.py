import os, re

root = "content"
srcs = set()
redir_to = {}
for line in open(f"{root}/_redirects", encoding="utf-8"):
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    parts = line.split()
    if len(parts) >= 2:
        srcs.add(parts[0].lstrip("/"))
        redir_to[parts[0].lstrip("/")] = parts[1].lstrip("/")

live = [f for f in sorted(os.listdir(root)) if f.endswith(".html") and f not in srcs]
blobs = [f for f in live if "what causes it" in open(os.path.join(root, f), encoding="utf-8", errors="ignore").read().lower()]

print(f"{'blob':58s} out_redirect ->   incoming_redirects")
for f in blobs:
    outs = [k for k, v in redir_to.items() if v == f]
    print(f"{f:58s} {redir_to.get(f,'-'):22s} {len(outs):3d}  {outs[:3]}")