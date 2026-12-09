import os, re
root = "content"
srcs = {l.split()[0].lstrip('/') for l in open(f"{root}/_redirects", encoding="utf-8") if l.strip() and not l.startswith("#")}
chrome = {"index.html", "browse.html", "search.html", "glossary.html", "about.html", "contact.html", "terms.html", "privacy.html", "404.html", "business.html"}
live = [f for f in sorted(os.listdir(root)) if f.endswith(".html") and f not in srcs and f not in chrome]
modern = []
old = []
for f in live:
    h = open(os.path.join(root, f), encoding="utf-8", errors="ignore").read()
    checks = {
        "before": "Before you start" in h,
        "faq": "Frequently asked questions" in h,
        "keep": "Keep reading" in h,
        "cta": 'class="cta"' in h,
        "kitcss": "Nunito" in h and "font-family:'Nunito'" in h,
        "answer": 'class="answer"' in h,
    }
    score = sum(checks.values())
    (modern if score >= 5 else old).append((score, f, checks))
print("live articles:", len(live), "modern-ish:", len(modern), "legacy:", len(old))
print("\nlegacy pages:")
for score, f, checks in sorted(old):
    print(score, f, checks)