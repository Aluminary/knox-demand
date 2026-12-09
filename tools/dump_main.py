import re, sys

path = sys.argv[1]
s = open(path, encoding='utf-8').read()
i = s.find('<main')
j = s.find('</main>')
print(s[i:j + 7])