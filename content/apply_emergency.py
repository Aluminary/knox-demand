import os

# Emergency HTML block - insert BEFORE </div> at end of page
EMERGENCY_BLOCK = '''
<div class="emergency-first" style="margin:32px 0;padding:16px;background:#fff4e5;border:2px solid #f0c36d;">
<h2>⚠️ EMERGENCY FIRST — Call 9-1-1 Immediately</h2>
<p><strong>If anyone is in immediate danger:</strong> <span class="label">CALL 9-1-1 NOW. Do not wait.</span></p>
<div style="font-size:14px;">
<ul><li>[9-1-1](tel:911) — All emergencies</li>
<li>[KNOXVILLE POLICE](https://www.knoxcounty.org/police/)</li>
<li>[KNOXVILLE FIRE](https://www.knoxcounty.org/fire-prevention-bureau/)</li>
<li><a href="tel:8652342343">Non-Emergency 911</a>: (865) 234-2343</li>
</ul>
<ul><li><strong>Flood/ELECTRICAL GASES:</strong> Call 9-1-1 — <em>Not "fire rescue"</em></li>
</ul>
</div>
<p class="updated" style="margin:10px 0;font-size:13px;">Last verified December 2026.</p>
</div>

<!-- KNOX COUNTY DIRECTORY LINKS -->
<section class="emergency-directories" style="margin:24px 0;padding:14px;background:#f5f7f9;">
<h3>Knox County Emergency Services (9-1-1 Dispatch)</h3>
<div style="font-size:15px;line-height:1.6;margin-top:0;">
<p><strong>Critical for emergency response:</strong></p>
<ul style="margin-left:20px;">
<li>[EMERGENCY COMMUNICATIONS](https://www.knoxcounty.org/directory/details.php?id=18)</li>
<li>[HEALTH DEPT](https://www.knoxcounty.org/directory/details.php?id=23)</li>
</ul>
<p><em><strong>Severe water emergency:</strong> Call 9-1-1 directly — <a href="https://www.knoxcounty.org/stormwater-management/">Knox County Emergency Hotline</a>.</em></p>
</div>
</section>'''

working_dir = "C:/Users/Nathans first comput/knox/content"
pages_file = "/tmp/all_pages_100.txt"

print(f"Working dir: {working_dir}")
print(f"Page list: {pages_file}")

# Read 100 page file paths
with open(pages_file, 'r') as f:
    lines = [l.strip() for l in f if l.strip()]

print(f"\nTotal pages to process: {len(lines)}")

success = 0
failed = 0

for page_path in lines[:5]:  # Process first 5 as test batch
    full_file = working_dir + '/' + page_path
    
    print(f"\n=== Processing: {page_path} ===")
    
    if not os.path.exists(full_file):
        print(f"ERROR: File not found!")
        failed += 1
        continue
        
    with open(full_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace the final </div> with EMERGENCY_BLOCK + </div>
    if '</div>' in content and page_path.endswith('.html'):
        new_content = content.replace('</div>', EMERGENCY_BLOCK + '</div>')
        
        with open(full_file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print(f"✓ Applied emergency section")
        success += 1
    else:
        print(f"✗ Could not apply — no closing div found or not HTML")
        failed += 1

print(f"\n=== BATCH COMPLETE ===")
print(f"Success: {success} | Failed: {failed}")
