import csv, json
rows = list(csv.DictReader(open('_audit_work/audit_final.csv', encoding='utf-8')))
idx = {p['slug'] for p in json.load(open('search-index.json', encoding='utf-8'))['pages']}
home = 'Knox Demand | Every Homeowner Question, Answered'

def ok(r):
    return (r['slug'] in idx and r['meta_len'] != '0' and r['h1_count'] != '0'
            and r['ld_bad_url'] in ('0', '') and r['ld_bad'] in ('0', '') and r['title'] != home)

clean = [r for r in rows if ok(r)]
print('clean indexed:', len(clean))
for r in clean[:6]:
    print(r['slug'], '|', r['status'], '|', r['title'][:65], '|', r['h1'][:55], '|', r['meta_len'], '|', r['ld_types'])
