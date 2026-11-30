import subprocess

url = "https://5cd66aa1.knox-demand.pages.dev/page01-afford.html"
r = subprocess.run(
    ["curl", "-sL", "--max-time", "10", "-D", "-", "-o", "/dev/null", url],
    capture_output=True, timeout=15
)
print("STDOUT:", repr(r.stdout.decode("utf-8", errors="replace"))[:500])
print("STDERR:", repr(r.stderr.decode("utf-8", errors="replace"))[:500])
print("RC:", r.returncode)

# Try parsing
header_out = r.stdout.decode("utf-8", errors="replace")
for line in header_out.split("\n"):
    if line.startswith("HTTP/"):
        parts = line.split()
        print("PARSED:", parts)
        break
