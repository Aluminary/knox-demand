import json
res = json.load(open('.audit_scratch/results.json'))
with200 = [r for r in res if r['status']==200]
# titles under 45 chars
short = [(len(r['title']), r['title'], r['slug']) for r in with200 if len(r['title'])<45]
print("titles <45 chars:", len(short))
for t in sorted(short, key=lambda x:x[0])[:40]:
    print(f"  [{t[0]}] {t[1]}  ({t[2]})")
print("...")
print("titles 50-60:", sum(1 for r in with200 if 50<=len(r['title'])<=60))
print("titles >60:", sum(1 for r in with200 if len(r['title'])>60))
