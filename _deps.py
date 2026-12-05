import importlib.util
for m in ["requests", "bs4", "lxml", "httpx"]:
    print(m, bool(importlib.util.find_spec(m)))
