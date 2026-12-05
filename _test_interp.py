import os, sys, shutil
print("executable:", sys.executable)
print("version:", sys.version)
print("knox listdir len:", len(os.listdir("/c/Users/Nathans first comput/knox")))
print("content:", os.listdir("/c/Users/Nathans first comput/knox/content"))
for alt in ["/usr/bin/python3", "/usr/local/bin/python3", "python"]:
    p = shutil.which(alt)
    print("alt:", alt, "->", p)