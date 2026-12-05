import json, collections, urllib.request, urllib.error
R = json.load(open('audit_cron_full.json'))
print('canonical present', sum(1 for r in R if r.get('canonical')))
print('og_url present', sum(1 for r in R if r.get('og_url')))
print('sample canonical', [r.get('canonical') for r in R if r.get('canonical')][:5])
print('sample og', [r.get('og_url') for r in R if r.get('og_url')][:5])

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
class NR(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl): return None
op = urllib.request.build_opener(NR)
def st(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        r = op.open(req, timeout=15)
        return r.status, r.headers.get('Content-Type'), len(r.read())
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get('Content-Type') if e.headers else None, 0
    except Exception as e:
        return 0, str(e), 0
for u in ["https://5cd66aa1.knox-demand.pages.dev/page01-afford.html",
          "https://5cd66aa1.knox-demand.pages.dev/page01-afford",
          "https://5cd66aa1.knox-demand.pages.dev/index.html",
          "https://5cd66aa1.knox-demand.pages.dev/",
          "https://5cd66aa1.knox-demand.pages.dev/page100_appliances-appliance-repairs-near-me.html",
          "https://5cd66aa1.knox-demand.pages.dev/page100_appliances-appliance-repairs-near-me",
          "https://5cd66aa1.knox-demand.pages.dev/nope-12345",
          "https://5cd66aa1.knox-demand.pages.dev/about.html",
          "https://5cd66aa1.knox-demand.pages.dev/about"]:
    print(st(u), u)