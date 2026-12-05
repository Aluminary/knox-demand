import re, collections
data = open('_audit_work/prod_sitemap.xml', encoding='utf-8', errors='ignore').read()
locs = re.findall(r'<loc>(.*?)</loc>', data, re.S)
print('locs:', len(locs))
hosts = collections.Counter(u.split('/')[2] for u in locs)
print('hosts:', hosts.most_common())
non = [u for u in locs if '3cae537a' not in u]
print('non-3cae537a:', len(non))
for u in non[:20]:
    print(' ', u)
