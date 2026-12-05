import json, re
R = json.load(open('audit_cron_full.json'))
T = json.load(open('audit_cron_text.json'))
D = json.load(open('content/search-index.json'))
si = set(p['slug'] for p in D['pages'])
# map plain slug -> record
plain = {}
for r in R:
    s = r.get('slug','')
    if ' [' in s: continue
    plain[s[:-5] if s.endswith('.html') else s] = r
text = {r['slug']: r for r in T}
def get(s):
    return plain.get(s[:-5] if s.endswith('.html') else s)
def words(s):
    t = text.get(s[:-5] if s.endswith('.html') else s)
    return t['words'] if t else ''
def iss(r, s):
    out = []
    if r.get('meta_len') == 0: out.append('no meta')
    if r.get('bad_host'): out.append(f"bad JSON-LD host x{r['bad_host']}")
    if r.get('h1_count') != 1: out.append(f"H1x{r.get('h1_count')}")
    if not r.get('schema_ok'): out.append('schema invalid')
    if s not in si: out.append('not in search index')
    return '; '.join(out) or 'OK'
for s in ['index.html','page01-afford','page02-preapproval','page03-leaky-faucet','page04-hvac-filter','page05-unclog-sink','page06-electrical','page07-toilet','page09-hvac-system','page10-roof-gut','page11-lawn','page12-pests','page13-safety','page14-paint','page15-checklist','page16-pipe','page17-bathroom-sink','page18-winterize','page19-bed-bug-bites','page19-garden-bed','page20-toddler-bed','page21-mattress','about','glossary','search','page08-electrical','page500-story-home-journey','page501-story-home-fixes-planting','dummy_check','live_home','live_p01','live_p03','live_p19','live_page01']:
    r = get(s)
    print('---', s, '| si:', s in si, '| words:', words(s))
    if not r: print('NO RECORD'); continue
    print('  http', r.get('http'), 'title', repr(r.get('title'))[:120])
    print('  h1', r.get('h1_count'), repr(r.get('h1'))[:100])
    print('  meta_len', r.get('meta_len'), 'ld_types', r.get('ld_types'), 'ld_valid', r.get('ld_valid'), 'bad_host', r.get('bad_host'), 'schema_ok', r.get('schema_ok'))
    print('  status', r.get('status'))
    print('  issues', iss(r, s))
# count exact homepage duplicates among content not si
print('\nnon-si count', len([s for s in plain if s not in si]))