import subprocess

print(subprocess.run(["git", "config", "user.name"], capture_output=True, text=True).stdout)
print(subprocess.run(["git", "config", "user.email"], capture_output=True, text=True).stdout)