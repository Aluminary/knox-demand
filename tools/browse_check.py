import subprocess
from bs4 import BeautifulSoup

subprocess.run(["python3", "tools/generate_browse.py"], check=True)
s = BeautifulSoup(open("content/browse.html", encoding="utf-8").read(), "html.parser")
print("cards", len(s.select("a.card")))
print("main", s.find("main") is not None, "footer", s.find("footer") is not None,
      "count", s.find(id="count").get_text(strip=True))
print("self", len(s.select('a.card[href="browse.html"]')))
new = {"page58_hvac-garage-repair.html", "page34_fireplace-fireplace-repair.html",
       "page204_jewelry-jewelry-repair.html"}
print("new pages", sum(1 for a in s.select("a.card") if a.get("href") in new))
