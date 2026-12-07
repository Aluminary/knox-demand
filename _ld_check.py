import json, subprocess, collections, time
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'
rows = json.load(open('_cron_audit_20261206.json', encoding='utf-8'))
paths = [r['path'] for r in rows]

def fetch(path):
    url = BASE + path
    try:
        out = subprocess.run(['curl', '-s', '-A', UA, '--max-time', '25', url], capture_output=True, text=True)
        return path, out.stdout
    except Exception as e:
        return path, ''

def check(path):
    _, html = fetch(path)
    return {
        'path': path,
        'malformed': 'https://https://' in html,
        'ld_url_bad': ('"@id"' in html and 'https://https://' in html) or ('"url"' in html and 'https://https://' in html),
        'canonical': 'rel="canonical"' in html.lower() or "rel='canonical'" in html.lower(),
    }

with ThreadPoolExecutor(max_workers=12) as ex:
    res = list(ex.map(check, paths))

print('total', len(res))
print('malformed https://https://', sum(1 for r in res if r['malformed']))
print('canonical present', sum(1 for r in res if r['canonical']))
print('no canonical', sum(1 for r in res if not r['canonical']))
print('sample malformed', [r['path'] for r in res if r['malformed']][:10])
