import sys, os, json, csv
sys.path.insert(0, ".")
import _audit2 as A
from concurrent.futures import ThreadPoolExecutor

HOSTS = sys.argv[1].split(",") if len(sys.argv) > 1 else ["3cae537a", "e70725fe", "a2d8cfc8"]
files = sorted(f for f in os.listdir("content") if f.endswith(".html"))

def run(host):
    A.BASE = f"https://{host}.knox-demand.pages.dev"
    with ThreadPoolExecutor(max_workers=12) as ex:
        rows = list(ex.map(A.audit, files))
    def c(p): return sum(1 for r in rows if p(r))
    idx_ok = idx_bad = None
    try:
        import urllib.request
        req = urllib.request.Request(A.BASE + "/search-index.json", headers={"User-Agent": "Mozilla/5.0"})
        d = json.loads(urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore"))
        pg = d.get("pages", [])
        idx_ok = len(pg); idx_bad = sum(1 for p in pg if not p.get("description"))
    except Exception as e:
        idx_ok = idx_bad = str(e)[:40]
    print(f"== {host}: pages={len(rows)} non200={c(lambda r: r['http'] != 200)} fallback={c(lambda r: 'Every Homeowner Question, Answered' in r['title'] and r['desc'] == '')} "
          f"no_can={c(lambda r: not r['canon'])} no_img={c(lambda r: r['imgs'] == 0)} desc_lt150={c(lambda r: int(r['dlen'] or 0) < 150)} "
          f"title_lt50={c(lambda r: r['tlen'] < 50)} ld_ok={c(lambda r: r['ld_ok'] > 0)} ld_bad={c(lambda r: r['ld_bad'] > 0)} h1ne1={c(lambda r: r['h1n'] != 1)} "
          f"redir={c(lambda r: r['final'] and r['final'] != '/' + r['slug'])} index={idx_ok} idx_no_desc={idx_bad}")
    return rows

allrows = {}
for h in HOSTS:
    allrows[h] = run(h)

# detail for first host
h = HOSTS[0]
rows = allrows[h]
print("\n--- sample rows for", h)
for r in rows[:3] + [x for x in rows if x["slug"] in ("page20-toddler-bed.html", "search.html")][:2]:
    print(r["slug"], r["http"], r["tlen"], r["dlen"], r["h1n"], r["ld_types"], r["canon"][:50], r["imgs"])
json.dump({h: r for h, r in allrows.items()}, open(f"C:/Users/Nathans first comput/AppData/Local/hermes/cache/scratch/hosts_{HOSTS[0]}.json", "w"), indent=1)