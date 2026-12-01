#!/usr/bin/env python3
"""Update page titles for key pages."""
import re

pages = {
    'page01-afford.html': 'How Much House Can I Afford in Knoxville? (2026 Guide)',
    'page03-leaky-faucet.html': 'How to Fix a Leaky Faucet in 30 Minutes (No Plumber Needed)',
    'page04-hvac-filter.html': 'How to Change Your HVAC Air Filter (Step-by-Step)',
    'page09-hvac-system.html': 'How Your HVAC System Actually Works (Plain English)',
    'page13-safety.html': 'Home Safety Checklist: 45 Things to Check This Weekend',
    'page17-bathroom-sink.html': 'How to Fix a Bathroom Sink Leak (No Plumber Needed)',
}

for filename, new_title in pages.items():
    path = f'content/{filename}'
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Update title
    content = re.sub(r'<title>.*?</title>', f'<title>{new_title}</title>', content, count=1)
    
    # Update og:title
    content = re.sub(r'<meta property="og:title" content=".*?\">', f'<meta property="og:title" content="{new_title}">', content, count=1)
    
    # Update meta description if it's the old generic one
    if 'Written for real homeowners, not AI' in content:
        content = re.sub(r'<meta name="description" content=".*?</meta>', 
            f'<meta name="description" content="Practical guide to {filename.split("-")[0]} written for real homeowners." />', content, count=1)
    
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated {filename}: {new_title}")
