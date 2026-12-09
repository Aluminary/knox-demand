import json, re
try:
    d = json.load(open('qa_report.json', encoding='utf-8'))
    print('qa_report type:', type(d), 'len:', len(d) if hasattr(d, '__len__') else '')
    print(json.dumps(d, indent=1)[:2000])
except Exception as e:
    print('qa_report error:', e)
s = open('content/sitemap.xml', encoding='utf-8', errors='ignore').read()
print('sitemap urls:', len(re.findall(r'<loc>', s)))
print(s[:800])