import subprocess, re, html as h
r = subprocess.run(['curl','-s','--max-time','25','https://5cd66aa1.knox-demand.pages.dev/'], capture_output=True, text=True)
body = r.stdout
print("HTTP:", subprocess.run(['curl','-s','-o','/dev/null','-w','%{http_code}','--max-time','25','https://5cd66aa1.knox-demand.pages.dev/'], capture_output=True, text=True).stdout)
print("TITLE:", h.unescape(re.search(r'<title>(.*?)</title>', body, re.S).group(1)).strip())
m = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S)
print("H1:", h.unescape(m.group(1)).strip() if m else '')
print("META:", re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\']([^"\']*)', body, re.I).group(1).strip())
print("JSONLD:", bool(re.search(r'<script[^>]+application/ld\+json', body, re.I)))
print("LEN:", len(body))
