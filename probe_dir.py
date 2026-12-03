import os
base = '/c/Users/Nathans first comput/knox'
for root, dirs, files in os.walk(base):
    # skip .git, node_modules
    dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules')]
    depth = root.count(os.sep)
    if depth <= 2:
        print(root, '->', len(files), 'files')
