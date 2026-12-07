import os, sys
files = sorted(f for f in os.listdir('content') if f.endswith('.html'))
sel = sys.argv[1:] if len(sys.argv) > 1 else files[:25]
out = sys.argv[2] if len(sys.argv) > 2 else 'slugs_test.txt'
with open(out, 'w', encoding='utf-8') as f:
    f.write('\n'.join(sel) + '\n')
print('wrote', len(sel), 'slugs to', out)
