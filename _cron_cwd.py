import os
print("cwd:", os.getcwd())
print("listdir .:", len(os.listdir(".")))
print("exists index:", os.path.exists("index.html"))
print("exists page01:", os.path.exists("page01-afford.html"))
print("root listdir len:", len(os.listdir("/c/Users/Nathans first comput/knox")))
print("root entries sample:", os.listdir("/c/Users/Nathans first comput/knox")[:10])