import os, sys
p = '/c/Users/Nathans first comput/knox/search-index.json'
print('exists:', os.path.exists(p))
print('abspath:', os.path.abspath(p))
print('isfile:', os.path.isfile(p))
print('size:', os.path.getsize(p) if os.path.exists(p) else 'NA')
print('cwd:', os.getcwd())
print('sys.argv:', sys.argv)
