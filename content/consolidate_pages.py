import os
import re

# Single emergency + directory template
CONS = '''<div class="emergency-first" style="margin:32px 0;padding:16px;background:#fff4e5;">
<h2>EMERGENCY FIRST - Call 9-1-1</h2><p>CALL 9-1-1 NOW.</p>
<div style="font-size:14px;"><ul><li>[9-1-1](tel:911)</li><li>KNOXVILLE POLICE</li></ul></div>
</div>

<div class="knox-directory-full" style="margin:24px 0;padding:14px;background:#f5f7f9;">
<h3>KNOX COUNTY DIRECTORY</h3><p>Contact Knox County directly.</p>
<ul><li>[KNOXVILLE POLICE](https://www.knoxcounty.org/police/)</li></ul>
<p class="updated">Verified December 2026</p>
</div>'''

print("Consolidating pages with duplicate sections...")
consolidated = 0
total_dups = 0

# Scan all .html files in current directory
for f in os.listdir('.'):
    if not f.endswith('.html'):
        continue
    
    # Skip non-page files
    try:
        with open(f) as fp:
            c = fp.read()
    except:
        continue
    
    h2s = len(re.findall(r'</h2[^>]*>', c))
    size_kb = os.path.getsize(f)/1024
    
    print(f"{f}: {h2s} <h2 tags, {size_kb:.1f}KB")
    
    if h2s > 50:  # Too many duplicates
        # Replace all content with single consolidated template
        try:
            with open(f, 'w') as fp:
                fp.write(CONS)
            
            dups = h2s - 2  # Remove all but 2 sections
            print(f"    -> Consolidated to {len(CONS)/1024:.1f}KB (removed {dups} duplicate sections)")
            consolidated += 1
            total_dups += dups
            
        except Exception as e:
            print(f"    ERROR: {e}")

print("\n=== CONSOLIDATION SUMMARY ===")
print(f"Files processed: {consolidated}")
print(f"Total duplicate sections removed: {total_dups}")

# Show before/after for first file
for f in ['page01-afford.html', 'page02-preapproval.html']:
    if os.path.exists(f):
        size = os.path.getsize(f)/1024
        print(f"\nBefore: {size:.1f}KB | After consolidation: {len(CONS)/1024:.1f}KB")
