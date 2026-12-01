import json

d = json.load(open('search-index.json'))
pages = d['pages']
print('Total pages:', len(pages))
# check which entries lack 'slug'
missing_slug = [i for i,p in enumerate(pages) if 'slug' not in p]
print('Entries missing slug:', missing_slug)
# show a sample entry
print('Sample:', json.dumps(pages[0], indent=2))
print('Sample 100:', json.dumps(pages[100], indent=2))
