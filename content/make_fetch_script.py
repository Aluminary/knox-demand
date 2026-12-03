import os, subprocess

os.makedirs("content/pages", exist_ok=True)

with open("content/slugs_list.txt") as f:
    slugs = [l.strip() for l in f if l.strip()]

# Write a fetch script for xargs: it reads one slug per line from stdin
script = """
while IFS= read -r slug; do
  if [ -n "$slug" ]; then
    curl -s -o "content/pages/$(printf '%s' "$slug" | tr '/' '_').html" -w "%{http_code}" -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36" --max-time 25 -L "https://5cd66aa1.knox-demand.pages.dev/$slug"
    echo " $slug" >> "content/fetch_status.txt"
  fi
done
"""

with open("content/fetch_pages.sh", "w") as f:
    f.write(script)

print("prepared content/fetch_pages.sh")
