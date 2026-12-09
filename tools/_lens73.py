import sys

sys.path.insert(0, "tools")
import build_batch73 as b

for k, v in b.DESCRIPTIONS.items():
    print(len(v), k)
print(len(b.OG_DESCRIPTION), "og")