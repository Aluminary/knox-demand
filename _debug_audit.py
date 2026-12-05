import traceback, importlib.util

spec = importlib.util.spec_from_file_location('aud', '_audit_fresh_1400.py')
# don't run main; copy function by exec of file up to main? simpler: import with runpy would execute main.
# Just re-implement call by reading source and exec'ing until main guard.
src = open('_audit_fresh_1400.py', encoding='utf-8').read().split("if __name__ == '__main__':")[0]
ns = {}
exec(src, ns)
try:
    r = ns['audit_page']('page01-afford.html')
    print(r)
except Exception:
    traceback.print_exc()