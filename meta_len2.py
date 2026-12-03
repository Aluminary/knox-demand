import json
with open('search-index.json', encoding='utf-8', errors='replace') as f:
    idx = json.load(f)
pages = idx['pages']
empty = [p['slug'].replace('.html','') for p in pages if not p.get('description')]
print("index pages with EMPTY description:", len(empty))
print(empty[:20])
# distribution of non-empty desc lengths
lens = [len(p['description']) for p in pages if p.get('description')]
print("non-empty desc count:", len(lens), "min", min(lens), "max", max(lens), "avg", round(sum(lens)/len(lens),1))
print("non-empty <150:", sum(1 for x in lens if x<150), " >160:", sum(1 for x in lens if x>160))
