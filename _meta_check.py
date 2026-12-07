import subprocess, re, json, os
from concurrent.futures import ThreadPoolExecutor

BASE = 'https://5cd66aa1.knox-demand.pages.dev'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'

def get(path):
    url = BASE + path
    out = subprocess.run(['curl', '-s', '-A', UA, url], capture_output=True, text=True)
    return out.stdout

for p in ['/page01-afford', '/page02-preapproval', '/page09-hvac-system', '/page11-lawn', '/']:
    html = get(p)
    m_name = re.search(r'<meta[^>]+name=["\']description["\'][^>]*>', html, re.I)
    m_prop = re.search(r'<meta[^>]+property=["\']og:description["\'][^>]*>', html, re.I)
    m_robots = re.search(r'<meta[^>]+name=["\']robots["\'][^>]*>', html, re.I)
    print('=' * 20, p, 'len', len(html))
    print('name desc:', m_name.group(0)[:200] if m_name else None)
    print('og desc:', m_prop.group(0)[:200] if m_prop else None)
    print('meta robots:', m_robots.group(0) if m_robots else None)
    # show head start
    print('head:', re.search(r'<head.*?</head>', html, re.S).group(0)[:1200] if re.search(r'<head.*?</head>', html, re.S) else html[:1200])
