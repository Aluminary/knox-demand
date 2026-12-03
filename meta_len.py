import json

with open('search-index.json', encoding='utf-8', errors='replace') as f:
    idx = json.load(f)
pages = idx['pages']
by_slug = {p['slug'].replace('.html',''): p for p in pages}

missing = ['page01-afford','page02-preapproval','page03-leaky-faucet','page05-unclog-sink','page06-electrical','page07-toilet','page09-hvac-system','page10-roof-gut','page11-lawn','page12-pests','page13-safety','page14-paint','page15-checklist','page16-pipe','page17-bathroom-sink']

print("index descriptions for the 15 pages missing meta on live:")
for s in missing:
    p = by_slug.get(s, {})
    d = p.get('description','')
    print(f"  {s:22s} index_desc_len={len(d)} index_desc={d[:70]!r}")

# length stats of all index descriptions
lens = [len(p.get('description','')) for p in pages]
print("index description len: min", min(lens), "max", max(lens), "avg", round(sum(lens)/len(lens),1))
print("index desc <150:", sum(1 for x in lens if x<150), " >160:", sum(1 for x in lens if x>160))
