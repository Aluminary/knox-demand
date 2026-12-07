import os, sys
ROOT = r"C:/Users/Nathans first comput/knox"
sys.path.insert(0, ROOT)
import _audit5cd_20261205 as A
bad_ld, bad_h1, no_meta = [], [], []
for fn in sorted(os.listdir(os.path.join(ROOT, "content"))):
    if not fn.endswith(".html"):
        continue
    d = A.parse_html(open(os.path.join(ROOT, "content", fn), "rb").read())
    if not d["ld_valid"]:
        bad_ld.append(fn)
    if d["h1_count"] != 1:
        bad_h1.append((fn, d["h1_count"]))
    if not d["meta"]:
        no_meta.append(fn)
print("bad_ld", len(bad_ld), bad_ld)
print("bad_h1", bad_h1)
print("no_meta", len(no_meta), no_meta)
