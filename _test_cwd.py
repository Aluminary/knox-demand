import os
print("cwd:", os.getcwd())
print("knox:", len(os.listdir("/c/Users/Nathans first comput/knox")))
print("content2:", os.listdir("/c/Users/Nathans first comput/knox/content"))
print("home:", os.listdir("/c/Users/Nathans first comput")[:10])