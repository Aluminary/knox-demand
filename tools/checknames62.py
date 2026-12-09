import os, re
print("floor files:")
for f in sorted(os.listdir("content")):
    if "flooring" in f and f.endswith(".html"):
        print("  ", repr(f))
print("hearing files:")
for f in sorted(os.listdir("content")):
    if "hearing" in f and f.endswith(".html"):
        print("  ", repr(f))