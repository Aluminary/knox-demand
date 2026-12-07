import csv, re, collections
rows = list(csv.DictReader(open('_audit_live_20261206.csv', encoding='utf-8-sig')))
print("rows", len(rows))
real = []
for r in rows:
    iss = [i for i in r['issues'].split('; ') if i and i != 'title != SI']
    t = r['title'] or ''
    if re.match(r'^(page\d+\b|\d+\s)', t):
        iss.append('slug/page-number title: ' + t[:60])
    if iss:
        real.append((r, iss))
print("real issues:", len(real))
for r, iss in real:
    print(f"{r['path']:<58} {r['http']:>3} T={r['title_len']:>3} M={r['meta_len']:>3} H1={r['h1_count']} LD={r['ld_valid']}/{r['ld_bad']} | {r['schema'][:70]}")
    print(f"    {r['title'][:120]}")
    print(f"    ISSUES: {'; '.join(iss)}")
