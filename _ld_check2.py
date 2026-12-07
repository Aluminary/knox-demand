import json, subprocess
from concurrent.futures import ThreadPoolExecutor

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'
rows = json.load(open('_cron_audit_20261206.json', encoding='utf-8'))
soft = {r['path'] for r in rows if r.get('soft_404')}
paths = [r['path'] for r in rows]

def fetch(path):
    out = subprocess.run(['curl', '-s', '-A', UA, '--max-time', '25', BASE + path], capture_output=True, text=True)
    return out.stdout

def check(path):
    html = fetch(path)
    return {'path': path, 'malformed': 'https://https://' in html, 'soft': path in soft}

with ThreadPoolExecutor(max_workers=12) as ex:
    res = list(ex.map(check, paths))

bad = [r['path'] for r in res if r['malformed']]
print('total', len(res), 'malformed', len(bad))
print('malformed excl soft404+hompage:', len([p for p in bad if p not in soft and p != '/']))
print('list excl:', [p for p in bad if p not in soft and p != '/'])
json.dump(res, open('_ld_results.json', 'w'), indent=1)
