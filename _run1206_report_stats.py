import csv, collections

for label, f in [('PREVIEW', '_audit_5cd66aa1_fresh_202612052345.csv'), ('PRODUCTION', '_audit_apex_fresh_202612052345.csv')]:
    rows = list(csv.DictReader(open(f, encoding='utf-8-sig')))
    noindex = sum(1 for r in rows if 'noindex' in (r.get('x_robots') or '').lower() or 'noindex' in (r.get('status') or '').lower())
    can_none = sum(1 for r in rows if not (r.get('canonical') or '').strip())
    can_old = sum(1 for r in rows if '3cae537a' in (r.get('canonical') or ''))
    can_apex = sum(1 for r in rows if 'knox-demand.pages.dev' in (r.get('canonical') or '') and '3cae537a' not in (r.get('canonical') or ''))
    missing_si = [r['path'] for r in rows if r.get('in_si') == 'False']
    print(label, 'rows', len(rows), 'noindex', noindex, 'can_none', can_none, 'can_old', can_old, 'can_apex', can_apex)
    print('  missing SI:', missing_si)
    # soft 404
    soft = [r['path'] for r in rows if 'soft 404' in (r.get('issues') or '')]
    print('  soft404:', soft)
    # missing meta
    mm = [r['path'] for r in rows if int(r.get('meta_len') or 0) == 0]
    print('  missing meta:', len(mm), mm)
    # title >60
    t60 = [(r['path'], r['title_len']) for r in rows if int(r.get('title_len') or 0) > 60]
    print('  title>60:', len(t60), t60[:40])
    # h1 !=1
    h1 = [(r['path'], r['h1_count']) for r in rows if int(r.get('h1_count') or 0) != 1]
    print('  H1!=1:', h1)
    # no ld
    nold = [r['path'] for r in rows if int(r.get('ld_valid') or 0) == 0]
    print('  no LD:', nold)
    print()
