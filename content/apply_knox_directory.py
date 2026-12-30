import os

PAGE_LIST = r"C:/Users/Nathans first comput/knox/tmp/all_pages_100.txt"

EMERGENCY_BLOCK = '''<div class="emergency-first" style="margin:32px 0;padding:16px;background:#fff4e5;border:2px solid #f0c36d;">
<h2>⚠️ EMERGENCY FIRST — Call 9-1-1 Immediately</h2>
<p><strong>If anyone is in immediate danger:</strong> <span class="label">CALL 9-1-1 NOW. Do not wait.</span></p>
<div style="font-size:14px;">
<ul><li>[9-1-1](tel:911) — All emergencies</li>
<li>[KNOXVILLE POLICE](https://www.knoxcounty.org/directory/details.php?id=18)</li>
<li>[KNOXVILLE FIRE](https://www.knoxcounty.org/directory/details.php?id=19)</li>
<li><a href="tel:8652342343">Non-Emergency 911</a>: (865) 234-2343</li>
</ul>
<ul><li><strong>Flood/ELECTRICAL GASES:</strong> Call 9-1-1 — <em>Not "fire rescue"</em></li>
</ul>
</div>
<p class="updated" style="margin:10px 0;font-size:13px;">Last verified December 2026.</p>
</div>'''

DIRECTORY_BLOCK = '''<div class="knox-directory-full" style="margin:24px 0;padding:14px;background:#f5f7f9;border-left:4px solid #0066cc;">
<h3>KNOX COUNTY DIRECTORY — Local Emergency Services</h3>
<p><strong>Contact Knox County directly for local assistance.</strong></p>

<div style="font-size:16px;line-height:1.5;margin-top:0;">
<ul><li>[KNOXVILLE POLICE](https://www.knoxcounty.org/directory/details.php?id=18)</li>
<li>[FIRE PREVENTION BUREAU](https://www.knoxcounty.org/directory/details.php?id=19)</li>
<li>[SHERIFFS DEPARTMENT](https://www.knoxcounty.org/directory/details.php?id=43)</li>
<li>[HEALTH DEPARTMENT](https://www.knoxcounty.org/directory/details.php?id=23)</li>
<li>[STORMWATER MANAGEMENT](https://www.knoxcounty.org/directory/details.php?id=50) — Flood/Sandstorm emergencies</li>
<li>[COUNTY MAYOR](https://www.knoxcounty.org/directory/details.php?id=49)</li>
</ul>

<ul><li>[ANIMAL CENTER](https://www.knoxcounty.org/directory/details.php?id=3) — Animal Services</li>
<li>[CODE ADMINISTRATION](https://www.knoxcounty.org/directory/details.php?id=5)</li>
<li>[PUBLIC LIBRARY SYSTEM OF KNOX COUNTY](https://www.knoxcounty.org/directory/details.php?id=32)</li>
</ul>

<p class="updated" style="margin-top:12px;font-size:13px;">Directory verified December 2026. Source: knoxcounty.org</p>
</div>
</div>'''

with open(PAGE_LIST, 'r') as f:
    raw_lines = [l.strip() for l in f if l.strip()]

pages = [l.replace('/c/', 'C:/').replace('C:', 'C:')[3:] for l in raw_lines]

success_count = 0

for page_path in pages[:10]:  # Test first 10
    full_file = r"C:/Users/Nathans first comput/knox/content/" + page_path.split('/')[-1]
    
    if not os.path.exists(full_file):
        print(f"SKIP (not found): {page_path}")
        continue
    
    with open(full_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if '</div>' in content and 'emergency-first' not in content.lower():
        new_content = content.replace('</div>', EMERGENCY_BLOCK + DIRECTORY_BLOCK + '</div>')
        
        with open(full_file, 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        success_count += 1
        print(f"✓ {page_path.split('/')[-1]}")

print(f"\nProcessed: {success_count} / {len(pages)} files")
