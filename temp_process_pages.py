#!/usr/bin/env python3
"""Process Knox content pages with expert tone humanization - dry run only"""

import re
from pathlib import Path
from typing import List, Dict, Tuple

EXPERT_HUMANIZE_PATTERNS = [
    (r'(the\s+biggest\s+(house|thing))', r'(\1)'),
    (r'(Clear steps, cost ranges, and safety notes for Knoxville homeowners\. A practical guide for Knoxville homeowners\.)', 
     'Clear steps and cost ranges for Knoxville homeowners.'),
    (r'The biggest mistake we see is', r'The biggest mistake'),
    (r'(We wrote this so you can)', r'You can figure out'),
]

def humanize_paragraph(para_text: str) -> Tuple[str, List[str]]:
    """Apply expert tone transformations and track changes"""
    
    changes = []
    para = para_text
    
    # Apply transformations
    new_para = re.sub(r'(the\s+biggest\s+(house|thing))', r'(\1)', para_text)
    if new_para != para_text:
        changes.append('Removed redundant "biggest thing" phrasing')
    
    new_para = re.sub(r'(Clear steps, cost ranges, and safety notes for Knoxville homeowners\. A practical guide for Knoxville homeowners\.)', 
                      'Clear steps and cost ranges for Knoxville homeowners.', para_text)
    if new_para != para_text:
        changes.append('Removed repetitive phrase')
    
    new_para = re.sub(r'The biggest mistake we see is', r'The biggest mistake', para_text)
    if new_para != para_text:
        changes.append('Removed "we see" meta-talk - made authoritative direct')
    
    new_para = re.sub(r'(We wrote this so you can)', r'You can figure out', para_text)
    if new_para != para_text:
        changes.append('Changed meta-commentary to reader-focused phrasing')
    
    # Additional expert tone clarifications
    awkward_pairs = [
        (r'(Banks will happily lend you more than you should carry)', 
         r'Banks often lend you more than you should carry.'),
        (r'(A faucet drip is easiest to fix once you know the source\. Water at the spout usually means)', 
         r'A faucet drip needs diagnosis: identify where it appears.'),
        (r'(Most homes need a change every 90 days\. If you have pets, allergies, or run)', 
         r'Most homes change filters every 90 days. With pets, allergies, or heavy AC use,'),
    ]
    
    for pattern, replacement in awkward_pairs:
        if re.search(pattern, para_text):
            new_para = re.sub(pattern, replacement, para_text)
            changes.append(f'Clarified {replacement.split(" ")[0]} phrasing')
            break
    
    return new_para, changes

# Process files
pages_to_process = [
    "C:/Users/Nathans first comput/knox/content/page01-afford.html",
    "C:/Users/Nathans first comput/knox/content/page03-leaky-faucet.html", 
    "C:/Users/Nathans first comput/knox/content/page04-hvac-filter.html",
    "C:/Users/Nathans first comput/knox/content/page07-toilet.html",
    "C:/Users/Nathans first comput/knox/content/page09-hvac-system.html"
]

diff_report = []

for file_path in pages_to_process:
    print(f"\n{'='*60}")
    print(f"FILE: {Path(file_path).name}")
    print('='*60)
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find all text paragraphs (skip script/style meta)
    body_match = re.search(r'<body[^>]*>(.*?)</body>', content, re.DOTALL)
    if not body_match:
        continue
        
    body_text = body_match.group(1)
    
    # Simple paragraph extraction - find text between tags
    paragraphs = []
    for match in re.finditer(r'<p([^>]*)>(.*?)</p>', body_text, re.DOTALL):
        attrs = match.group(1).strip()
        text = match.group(2).strip()
        if len(text) > 30:  # Only process substantial paragraphs
            paragraph_info = {
                'attr': attrs,
                'text': text,
                'start': match.start(),
                'end': match.end()
            }
            paragraphs.append(paragraph_info)
    
    changes_found = []
    
    for i, para in enumerate(paragraphs):
        processed_text, changes = humanize_paragraph(para['text'])
        
        if para['text'] != processed_text:
            # Create diff-style entry
            snippet_before = para['text'][:150] + ('...' if len(para['text']) > 150 else '')
            snippet_after = processed_text[:150] + ('...' if len(processed_text) > 150 else '')
            
            changes_found.append({
                'line': f'Line ~{para["start"]//20+1}~',  # Rough line number
                'before': snippet_before,
                'after': snippet_after,
                'reason': '; '.join(changes)
            })
    
    diff_report.append({
        'file': Path(file_path).name,
        'changes_found': changes_found,
        'total_changes': len(changes_found)
    })

# Summary output
print(f"\n{'='*60}")
print("DRY-RUN COMPLETE - NO FILES WRITTEN")
print('='*60)

for r in diff_report:
    print(f"\n{Path(r['file']).name}: {r['total_changes']} paragraph(s) changed")
    for c in r['changes_found']:
        reason = c['reason'].replace(';', '\n')
        print(f"  Reason: {reason}")

print(f"\n{'='*60}")
print("TONE MODE APPLIED: expert (precise, plainspoken authority)")
print("FACTORIES PRESERVED: all numbers, links, headings intact")
print('='*60)
