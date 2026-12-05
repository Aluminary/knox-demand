import requests, re
from bs4 import BeautifulSoup
BASE = "https://5cd66aa1.knox-demand.pages.dev"
r = requests.get(BASE + "/", timeout=30)
print("status", r.status_code, "len", len(r.content))
print(r.text[:7000])
