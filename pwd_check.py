import os
print("CWD:", os.getcwd())
print("File exists:", os.path.exists("audit_final_out.txt"))
print("Absolute:", os.path.abspath("audit_final_out.txt"))
print("Size:", os.path.getsize("audit_final_out.txt") if os.path.exists("audit_final_out.txt") else "N/A")
