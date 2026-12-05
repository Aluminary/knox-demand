import re, glob, os, collections, json

files = [os.path.basename(f) for f in glob.glob("page*.html")]
print("page*.html files:", len(files))
pat = re.compile(r"^page(\d+)_(.+)\.html$")
under = [f for f in files if pat.match(f)]
dash = [f for f in files if re.match(r"^page\d+-[a-z0-9-]+\.html$", f)]
print("underscore style:", len(under), "dash style:", len(dash))
print("other:", [f for f in files if f not in set(under) and f not in set(dash)][:10])

nums = collections.Counter(int(pat.match(f).group(1)) for f in under if pat.match(f))
print("max page num:", max(nums), "distinct nums:", len(nums))
print("dup nums (same num multiple files):", [(n, c) for n, c in nums.items() if c > 1][:10])

si = json.load(open("/tmp/si.json"))["pages"]
si_slugs = {p["slug"] for p in si}
print("\nsi slugs:", len(si_slugs))
print("si with .html:", sum(1 for s in si_slugs if s.endswith(".html")))
print("si with underscore:", sum(1 for s in si_slugs if "_" in s.split("/")[-1]))

repo_stems = {os.path.basename(f)[:-5] for f in files}
print("\nrepo stems:", len(repo_stems))
print("si not in repo:", len(si_slugs - repo_stems), sorted(si_slugs - repo_stems)[:10])
print("repo not in si:", len(repo_stems - si_slugs), sorted(repo_stems - si_slugs)[:10])
