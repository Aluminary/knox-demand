import json

with open("audit_final_out.txt") as f:
    content = f.read()

lines = content.split("\n")
header_idx = None
for i, line in enumerate(lines):
    if line.startswith("Page"):
        header_idx = i
        break

data = []
for line in lines[header_idx+1:]:
    if not line.strip():
        continue
    if len(line) < 45 + 5 + 42 + 38 + 40 + 6:
        continue
    page = line[0:45].strip()
    http = line[45:50].strip()
    title = line[50:92].strip()
    h1 = line[92:130].strip()
    meta = line[130:170].strip()
    schema = line[170:176].strip()
    canonical = line[176:].strip()
    data.append((page, http, title, h1, meta, schema, canonical))

print("Parsed data:", len(data))

# Empty meta
empty_meta = [d[0] for d in data if not d[4]]
print("Pages with EMPTY meta:", len(empty_meta))

# No canonical
no_canon = [d[0] for d in data if not d[6]]
print("Pages with NO canonical:", len(no_canon))

# Title length
short_titles = []
for d in data:
    t = d[2]
    if len(t) < 50:
        short_titles.append((d[0], len(t)))
print("\nPages with title < 50 chars:", len(short_titles))
for s in short_titles[:15]:
    print(f"  {s[0]}: {s[1]} chars")

# Meta description length distribution
meta_lengths = []
for d in data:
    if d[4]:
        meta_lengths.append(len(d[4]))

if meta_lengths:
    print("\nMeta description length stats:")
    print(f"  Min: {min(meta_lengths)}, Max: {max(meta_lengths)}")
    print(f"  Avg: {sum(meta_lengths)/len(meta_lengths):.0f}")
    in_range = sum(1 for l in meta_lengths if 150 <= l <= 160)
    print(f"  In 150-160 range: {in_range}/{len(meta_lengths)}")

# HTTP status
http_200 = sum(1 for d in data if d[1] == "200")
print(f"\nHTTP 200: {http_200}/{len(data)}")
