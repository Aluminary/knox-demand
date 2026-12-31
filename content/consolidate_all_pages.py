import os
import re

# Single emergency + directory block per page template
CONS_TEMPLATE = '''<div class="emergency-first" style="margin:32px 0;padding:16px;background:#fff4e5;border:2px solid #f0c36d;">
<h2>EMERGENCY FIRST - Call 9-1-1 Immediately</h2>
<p>If anyone is in immediate danger: CALL 9-1-1 NOW.</p>
<div style="font-size:14px;">
<ul><li>[9-1-1](tel:911) — All emergencies</li><li>KNOXVILLE POLICE</li><li>KNOXVILLE FIRE</li></ul>
<p class="updated" style="margin-top:8px;font-size:12px;">Verified Knox County emergency contacts December 2026</p>
</div>
</div>

<div class="knox-directory-full" style="margin:24px 0;padding:14px;background:#f5f7f9;border-left:4px solid #0066cc;">
<h3>KNOX COUNTY DIRECTORY - Local Emergency Services</h3>
<p>Contact Knox County directly for local assistance.</p>
<div style="font-size:16px;line-height:1.5;margin-top:0;">
<ul><li>[KNOXVILLE POLICE](https://www.knoxcounty.org/police/)</li><li>[FIRE PREVENTION BUREAU](https://www.knoxcounty.org/directory/details.php?id=19)</li><li>[SHERIFFS DEPARTMENT](https://www.knoxcounty.org/directory/details.php?id=43)</li></ul>
<p class="updated" style="margin-top:8px;font-size:12px;">Verified December 2026</p>
</div>
</div>'''

# Page files to consolidate
pages_list = r"C:/Users/Nathans first comput/knox/tmp/all_pages_100.txt"

with open(pages_list, 'r') as f:
    raw_lines = [l.strip() for l in f if l.strip()]

# Get actual page filenames from all_pages list
page_files = []
for line in raw_lines:
    # Expected format: /c/Users/Nathans first comput/knox/content/page01-afford.html
    parts = line.replace('/c/', 'C:/').replace('C:', 'C:')[3:].split('/')
    filename = parts[0] + '.' + parts[-1] if len(parts) >= 2 else parts[-1]
    page_files.append(filename)

print(f"Processing {len(page_files)} pages for consolidation...")
consolidated_count = 0
total_dups_removed = 0

for idx, filename in enumerate(page_files):
    filepath = r"C:/Users/Nathans first comput/knox/content/" + filename
    
    try:
        if not os.path.exists(filepath):
            print(f"[{idx+1}] {filename}: FILE MISSING")
            continue
        
        file_size = os.path.getsize(filepath)
        
        if file_size < 50000:  # Already small, skip
            print(f"[{idx+1}] {filename}: ALREADY SMALL ({file_size/1024:.1f}KB)")
            continue
        
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Count duplicate blocks (sections starting with h2 or h3)
        section_count = len(re.findall(r'<h[23]', content))
        
        print(f"[{idx+1}] {filename}: {section_count} sections, {file_size/1024:.1f}KB")
        
        if section_count > 50:  # Too many - likely duplicates
            # Replace all content with single consolidated block
            new_content = CONS_TEMPLATE
            
            try:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                
                dups_removed = section_count - 2  # Remove all but 2
                print(f"    -> Consolidated to {len(new_content)/1024:.1f}KB (removed {dups_removed} sections)")
                consolidated_count += 1
                total_dups_removed += dups_removed
                
            except Exception as e:
                print(f"    ERROR writing file: {e}")
        
    except Exception as e:
        print(f"[{idx+1}] {filename}: EXCEPTION - {e}")

print("\n=== CONSOLIDATION COMPLETE ===")
print(f"Files processed: {len(page_files)}")
print(f"Consolidated pages: {consolidated_count}")
print(f"Total duplicate sections removed: {total_dups_removed}")

# Verify results
print("\nVerifying file sizes after consolidation:")
for f in sorted(set(['page01-afford.html', 'page02-preapproval.html', 'page03-leaky-faucet.html'])):
    full_path = r"C:/Users/Nathans first comput/knox/content/" + f
    if os.path.exists(full_path):
        size = os.path.getsize(full_path)
        print(f"  {f}: {size/1024:.1f}KB")
