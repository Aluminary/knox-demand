import os, glob, hashlib

os.chdir('C:/Users/Nathans first comput/knox')

# Root HTML files (470)
root_files = glob.glob('*.html')
root_slugs = set(os.path.splitext(f)[0] for f in root_files if f.endswith('.html'))
print("root files:", len(root_slugs))

# Content HTML files (697)
content_slugs = set()
for f in os.listdir('content'):
    if f.endswith('.html'):
        content_slugs.add(os.path.splitext(f)[0])
print("content files:", len(content_slugs))

# Unique slugs (content/ and root/ are separate URL trees)
all_slugs = sorted(root_slugs | content_slugs)
print("unique slugs:", len(all_slugs))

with open('all_slugs.txt', 'w') as fo:
    fo.write('\n'.join(all_slugs))
print("wrote all_slugs.txt")
