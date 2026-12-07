import json
rows = json.load(open('_cron_audit_20261206.json', encoding='utf-8'))
by = {r['path']: r for r in rows}
bad = ['/page06-electrical', '/page07-toilet', '/page09-hvac-system', '/page10-roof-gut', '/page11-lawn', '/page12-pests', '/page13-safety', '/page14-paint', '/page15-checklist', '/page16-pipe', '/page17-bathroom-sink', '/page18-winterize', '/page19-bed-bug-bites', '/page19-garden-bed', '/page20-toddler-bed', '/page21-mattress', '/search']
for p in bad:
    r = by.get(p, {})
    print(p, r.get('ld_types'), r.get('ld_count'), r.get('soft_404'))
