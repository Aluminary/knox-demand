import csv
import json

rows = []
with open('C:/Users/Nathans first comput/knox/audit_output.csv', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

print("Total rows:", len(rows))

# Print a sample row with schema
for r in rows[:3]:
    print("=== ROW ===")
    print("slug:", r.get('slug'))
    print("http:", r.get('http'))
    print("title:", repr(r.get('title')))
    print("h1:", repr(r.get('h1')))
    print("meta:", repr(r.get('meta')))
    print("schema:", repr(r.get('schema'))[:500])
    print()

# Try parsing the first schema
schema = rows[0].get('schema', '')
print("Schema parsed with repr:", repr(schema)[:300])
print()

# Try to clean and parse
schema_clean = schema.replace('\\"', '"')
try:
    ld = json.loads(schema_clean)
    print("Schema parsed OK:", json.dumps(ld)[:200])
except Exception as e:
    print("Schema parse error:", e)
    print("Schema content:", schema[:300])
