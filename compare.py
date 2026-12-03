import json, subprocess

with open('search-index.json', encoding='utf-8', errors='replace') as f:
    idx = json.load(f)
idx_slugs = sorted(p['slug'].replace('.html', '') for p in idx['pages'])

# read content slugs from the local knox worktree
out = subprocess.run(['git', 'ls-tree', '--name-only', '-r', 'HEAD'],
                     cwd='.', capture_output=True, text=True)
content_slugs = sorted({l.strip().replace('content/', '').replace('.html', '')
                        for l in out.stdout.splitlines()
                        if l.strip().startswith('content/') and l.strip().endswith('.html')})

missing = [s for s in content_slugs if s not in idx_slugs]
extra = [s for s in idx_slugs if s not in content_slugs]
print("index:", len(idx_slugs), "content:", len(content_slugs))
print("in content but NOT in search-index:", missing)
print("in search-index but NOT in content:", extra)
