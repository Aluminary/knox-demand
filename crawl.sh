#!/bin/bash
BASE="https://5cd66aa1.knox-demand.pages.dev"
while read -r slug; do
  [ -z "$slug" ] && continue
  url="$BASE/$slug.html"
  code=$(curl -sL --max-time 15 -o /dev/null -w "%{http_code}" "$url")
  html=$(curl -sL --max-time 15 "$url")
  title=$(echo "$html" | grep -o '<title>[^<]*</title>' | head -1 | sed 's/<[^>]*>//g' | sed 's/[[:space:]]*$//')
  h1=$(echo "$html" | grep -o '<h1[^>]*>.*</h1>' | head -1 | sed 's/<[^>]*>//g' | sed 's/^[[:space:]]*//;s/[[:space:]]*$//')
  meta=$(echo "$html" | grep -o '<meta name="description" content="[^"]*"' | head -1 | sed 's/<[^>]*>//g' | sed 's/[[:space:]]*$//')
  schema=$(echo "$html" | grep -c 'application/ld+json' || true)
  printf "%s\t%s\t%s\t%s\t%s\t%s\n" "$slug" "$code" "$title" "$h1" "$meta" "$schema"
done < "$1"
