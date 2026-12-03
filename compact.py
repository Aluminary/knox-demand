import csv

with open('final_report.tsv', newline='', encoding='utf-8') as f:
    rdr = csv.reader(f, delimiter='\t')
    header = next(rdr)
    rows = list(rdr)

def trunc(s, n=55):
    s = s.replace('\t',' ')
    return s if len(s) <= n else s[:n-1] + '…'

out = []
out.append("Page\tHTTP\tTitle\tH1\tMeta\tSchema\tStatus")
for r in rows:
    page, http, title, h1, meta, schema, status = r
    out.append(f"{trunc(page)}\t{http}\t{trunc(title)}\t{trunc(h1)}\t{meta}\t{schema}\t{status}")

with open('compact_report.tsv','w',encoding='utf-8') as f:
    f.write("\n".join(out))
print("\n".join(out[:8]))
print("... total rows:", len(rows))
