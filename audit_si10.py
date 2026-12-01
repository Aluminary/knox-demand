import re

html = open('home.html').read()
m = re.search(r'<meta\s+name=["\' ]description["\'\s][^>]*content=["\']([^"\']*)["\']', html, re.I)
print('match:', m.group(1) if m else 'None')
