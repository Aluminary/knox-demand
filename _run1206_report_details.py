import csv, re, collections

def content_issues(r):
    iss = []
    if not r.get('meta') or int(r.get('meta_len') or 0) == 0:
        iss.append('no meta')
    if int(r.get('title_len') or 0) > 60:
        iss.append(f"title {r['title_len']}>60")
    if int(r.get('h1_count') or 0) != 1:
        iss.append(f"{r['h1_count']} H1")
    if int(r.get('ld_valid') or 0) == 0 or int(r.get('ld_bad') or 0) > 0:
        iss.append('no/invalid JSON-LD')
    if 'soft 404' in (r.get('issues') or ''):
        iss.append('soft 404')
    if r.get('in_si') == 'False':
        iss.append('not in SI')
    return iss

print("########## PREVIEW 5cd66aa1 ##########")
rows = list(csv.DictReader(open('_audit_5cd66aa1_fresh_202612052345.csv', encoding='utf-8-sig')))
print("rows", len(rows))
bad = []
for r in rows:
    ci = content_issues(r)
    if ci:
        bad.append((r, ci))
print("content-issue pages:", len(bad))
for r, ci in bad:
    print(f"{r['path']:<55} {r['http']} | T={r['title_len']:>3} | M={r['meta_len']:>3} | H1={r['h1_count']} | LD={r['ld_valid']}/{r['ld_bad']} | {r['schema'][:30]} | {r['in_si']} | {'; '.join(ci)}")
    print(f"    title: {r['title'][:110]}")

titles = collections.Counter(r['title'] for r in rows if r.get('title'))
dups = {t: c for t, c in titles.items() if c > 1}
print("\nduplicate title groups:", len(dups), "pages in groups:", sum(dups.values()))
print("largest groups:", sorted(dups.items(), key=lambda x: -x[1])[:5])

print("\n########## PRODUCTION apex ##########")
rows2 = list(csv.DictReader(open('_audit_apex_fresh_202612052345.csv', encoding='utf-8-sig')))
print("rows", len(rows2))
bad2 = [r for r in rows2 if r.get('status') != 'OK']
print("content-issue pages:", len(bad2))
for r in bad2:
    print(f"{r['path']:<58} {r['http']} | T={r['title_len']:>3} | M={r['meta_len']:>3} | H1={r['h1_count']} | LD={r['ld_valid']}/{r['ld_bad']} | {r['in_si']} | {r['status']}")
