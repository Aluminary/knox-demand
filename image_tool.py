#!/usr/bin/env python3
"""
Knox Demand Image Generator + Page Auto-Adding Tool

Generates custom SVG images for each page and adds them to the HTML files
with proper meta tags (og:image, meta name="image", etc.).

Usage:
    python3 image_tool.py generate     # Generate all images
    python3 image_tool.py add          # Add images to all pages
    python3 image_tool.py deploy       # Deploy to Cloudflare
    python3 image_tool.py all          # Generate + add + deploy
"""

import os
import re
import subprocess
import sys
import json

BASE_URL = "https://7c622fa0.knox-demand.pages.dev"
CONTENT_DIR = "content"
PROJECT_NAME = "knox-demand"
CLOUDFLARE_API_TOKEN = "cfat_LRQSznPoSd6hDrmPtNJwgEX9b1AHZsO8ic1NHWeK49448911"
CLOUDFLARE_ACCOUNT_ID = "cde6c135fc967047a8c9e7232d70632c"


def get_image_topic(slug):
    """Determine the topic from the page slug"""
    slug = slug.lower()
    topics = {
        'afford': ('money', 'house', 'dollar'),
        'preapproval': ('money', 'house', 'signature'),
        'leaky-faucet': ('faucet', 'water', 'repair'),
        'hvac-filter': ('hvac', 'filter', 'air'),
        'unclog-sink': ('sink', 'drain', 'plumbing'),
        'electrical': ('light', 'switch', 'wire'),
        'toilet': ('toilet', 'bathroom', 'plumbing'),
        'hvac-system': ('hvac', 'system', 'vent'),
        'roof-gut': ('roof', 'gutter', 'home'),
        'lawn': ('lawn', 'grass', 'garden'),
        'pests': ('pest', 'bug', 'control'),
        'safety': ('safe', 'shield', 'check'),
        'paint': ('paint', 'wall', 'color'),
        'checklist': ('list', 'check', 'tasks'),
        'pipe': ('pipe', 'water', 'plumbing'),
        'bathroom-sink': ('sink', 'bathroom', 'plumbing'),
        'winterize': ('winter', 'home', 'cold'),
        'bed-bug-bites': ('bug', 'bite', 'bed'),
        'toddler-bed': ('bed', 'child', 'sleep'),
        'mattress': ('mattress', 'bed', 'sleep'),
        'raised-garden-bed': ('garden', 'plant', 'soil'),
    }
    for key, _ in topics.items():
        if key in slug:
            return topics[key]
    return ('home', 'tool', 'repair')


def generate_svg(slug, category):
    """Generate a simple SVG image for the page"""
    slug_lower = slug.lower()
    colors = {
        'home': ('#E8560F', '#2d3436'),
        'money': ('#2D3436', '#E8560F'),
        'water': ('#0077B6', '#2D3436'),
        'air': ('#00B4D8', '#2D3436'),
        'wall': ('#55EFCE', '#2D3436'),
        'faucet': ('#E8560F', '#2D3436'),
        'filter': ('#7B2CBF', '#2D3436'),
        'sink': ('#00B4D8', '#2D3436'),
        'light': ('#F12711', '#2D3436'),
        'switch': ('#F5A623', '#2D3436'),
        'wire': ('#70E0D0', '#2D3436'),
        'bathroom': ('#0077B6', '#2D3436'),
        'plumbing': ('#00B4D8', '#2D3436'),
        'roof': ('#E8560F', '#2D3436'),
        'gutter': ('#F57C00', '#2D3436'),
        'garden': ('#4CAF50', '#2D3436'),
        'plant': ('#8BC34A', '#2D3436'),
        'pest': ('#F44336', '#2D3436'),
        'bug': ('#FF6F00', '#2D3436'),
        'control': ('#607D8B', '#2D3436'),
        'safe': ('#4CAF50', '#2D3436'),
        'check': ('#607D8B', '#2D3436'),
        'paint': ('#E040FB', '#2D3436'),
        'list': ('#607D8B', '#2D3436'),
        'tasks': ('#00BCD4', '#2D3436'),
        'tool': ('#F57C00', '#2D3436'),
        'repair': ('#E8560F', '#2D3436'),
        'sleep': ('#3F51B5', '#2D3436'),
        'child': ('#7C4DFF', '#2D3436'),
        'bed': ('#3F51B5', '#2D3436'),
        'mattress': ('#26A69A', '#2D3436'),
        'soil': ('#4CAF50', '#2D3436'),
        'shape': ('#2D3436', '#E8560F'),
        'default': ('#2D3436', '#E8560F'),
    }

    color_key = 'default'
    for key in colors:
        if key in slug_lower:
            color_key = key
            break

    bg, fg = colors[color_key]

    # Determine shape
    shape_type = 'default'
    for key in ['house', 'roof', 'home', 'lawn', 'plant', 'garden']:
        if key in slug_lower:
            shape_type = 'house'
            break
    for key in ['faucet', 'sink', 'pipe', 'toilet', 'plumbing']:
        if key in slug_lower:
            shape_type = 'faucet'
            break
    for key in ['light', 'switch', 'wire', 'electrical', 'plug']:
        if key in slug_lower:
            shape_type = 'light'
            break
    for key in ['hvac', 'air', 'filter', 'vent', 'climate']:
        if key in slug_lower:
            shape_type = 'hvac'
            break
    for key in ['mattress', 'bed', 'sleep', 'toddler']:
        if key in slug_lower:
            shape_type = 'bed'
            break
    for key in ['pest', 'bug', 'insect', 'roach', 'mouse']:
        if key in slug_lower:
            shape_type = 'pest'
            break
    for key in ['roof', 'gutter', 'rain']:
        if key in slug_lower:
            shape_type = 'roof'
            break

    parts = []

    if shape_type == 'house':
        parts.append(f'''
  <rect width="200" height="200" rx="15" fill="{bg}" stroke="#E8560F" stroke-width="4"/>
  <rect x="30" y="40" width="140" height="120" rx="8" fill="{fg}" opacity="0.85"/>
  <rect x="50" y="70" width="100" height="70" rx="5" fill="#2d3436"/>
  <rect x="50" y="100" width="30" height="25" rx="3" fill="#E8560F"/>
  <rect x="120" y="100" width="30" height="25" rx="3" fill="#E8560F"/>
  <circle cx="85" cy="155" r="4" fill="#E8560F"/>
  <circle cx="115" cy="155" r="4" fill="#E8560F"/>
  <rect x="70" y="120" width="60" height="8" rx="3" fill="#2d3436"/>
            ''')
    elif shape_type == 'faucet':
        parts.append(f'''
  <rect width="200" height="200" rx="15" fill="{bg}" stroke="#E8560F" stroke-width="4"/>
  <rect x="50" y="40" width="100" height="100" rx="8" fill="{fg}" opacity="0.8"/>
  <rect x="65" y="120" width="70" height="80" rx="8" fill="#2d3436"/>
  <rect x="80" y="70" width="40" height="60" rx="5" fill="#E8560F"/>
  <rect x="65" y="100" width="40" height="30" rx="5" fill="#E8560F"/>
  <rect x="95" y="110" width="15" height="25" rx="3" fill="#2d3436"/>
  <rect x="60" y="145" width="80" height="10" rx="3" fill="#E8560F" opacity="0.6"/>
            ''')
    elif shape_type == 'light':
        parts.append(f'''
  <rect width="200" height="200" rx="15" fill="{bg}" stroke="#E8560F" stroke-width="4"/>
  <rect x="30" y="40" width="140" height="60" rx="8" fill="{fg}" opacity="0.7"/>
  <rect x="40" y="100" width="120" height="15" rx="5" fill="#E8560F"/>
  <rect x="50" y="125" width="20" height="20" rx="3" fill="#E8560F"/>
  <rect x="130" y="125" width="20" height="20" rx="3" fill="#E8560F"/>
  <rect x="60" y="150" width="80" height="10" rx="3" fill="#E8560F" opacity="0.5"/>
  <circle cx="100" cy="70" r="15" fill="#E8560F" opacity="0.8"/>
            ''')
    elif shape_type == 'hvac':
        parts.append(f'''
  <rect width="200" height="200" rx="15" fill="{bg}" stroke="#E8560F" stroke-width="4"/>
  <rect x="30" y="40" width="140" height="120" rx="8" fill="{fg}" opacity="0.7"/>
  <rect x="40" y="100" width="60" height="40" rx="5" fill="#E8560F"/>
  <rect x="100" y="100" width="60" height="40" rx="5" fill="#E8560F"/>
  <rect x="50" y="150" width="100" height="10" rx="3" fill="#2d3436"/>
  <circle cx="70" cy="70" r="10" fill="#00B4D8"/>
  <circle cx="130" cy="70" r="10" fill="#00B4D8"/>
            ''')
    elif shape_type == 'bed':
        parts.append(f'''
  <rect width="200" height="200" rx="15" fill="{bg}" stroke="#E8560F" stroke-width="4"/>
  <rect x="30" y="50" width="140" height="90" rx="8" fill="{fg}" opacity="0.8"/>
  <rect x="40" y="110" width="120" height="80" rx="8" fill="#2d3436"/>
  <rect x="60" y="140" width="80" height="8" rx="3" fill="#E8560F" opacity="0.6"/>
  <rect x="80" y="155" width="40" height="15" rx="3" fill="#E8560F"/>
  <circle cx="100" cy="80" r="15" fill="#E8560F" opacity="0.7"/>
            ''')
    elif shape_type == 'pest':
        parts.append(f'''
  <rect width="200" height="200" rx="15" fill="{bg}" stroke="#E8560F" stroke-width="4"/>
  <rect x="40" y="50" width="120" height="120" rx="8" fill="{fg}" opacity="0.7"/>
  <circle cx="70" cy="80" r="20" fill="#F44336" opacity="0.8"/>
  <circle cx="130" cy="80" r="18" fill="#8BC34A" opacity="0.7"/>
  <circle cx="100" cy="150" r="15" fill="#F44336" opacity="0.6"/>
  <rect x="60" y="100" width="80" height="15" rx="3" fill="#E8560F" opacity="0.5"/>
            ''')
    elif shape_type == 'roof':
        parts.append(f'''
  <rect width="200" height="200" rx="15" fill="{bg}" stroke="#E8560F" stroke-width="4"/>
  <polygon points="30,50 100,20 170,50" fill="{fg}" opacity="0.8"/>
  <rect x="20" y="90" width="160" height="100" rx="8" fill="#2d3436"/>
  <rect x="20" y="100" width="20" height="40" rx="3" fill="#E8560F" opacity="0.6"/>
  <rect x="160" y="100" width="20" height="40" rx="3" fill="#E8560F" opacity="0.6"/>
  <rect x="50" y="150" width="100" height="20" rx="3" fill="#E8560F" opacity="0.4"/>
  <circle cx="100" cy="70" r="10" fill="#E8560F"/>
            ''')
    else:
        parts.append(f'''
  <rect width="200" height="200" rx="15" fill="{bg}" stroke="#E8560F" stroke-width="4"/>
  <rect x="30" y="40" width="140" height="120" rx="8" fill="{fg}" opacity="0.85"/>
  <rect x="50" y="70" width="100" height="70" rx="5" fill="#2d3436"/>
  <rect x="50" y="100" width="30" height="25" rx="3" fill="#E8560F"/>
  <rect x="120" y="100" width="30" height="25" rx="3" fill="#E8560F"/>
  <circle cx="85" cy="155" r="4" fill="#E8560F"/>
  <circle cx="115" cy="155" r="4" fill="#E8560F"/>
            ''')

    parts.append(f'  <title>{slug} - Knox Demand Home Guide</title>')
    parts.append(f'  <text x="100" y="190" text-anchor="middle" fill="white" font-size="12" font-family="Arial" font-weight="bold">{slug}</text>')

    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="200" height="200">{"".join(parts)}</svg>'


def generate_images():
    """Generate all images for pages"""
    html_files = [f for f in os.listdir(CONTENT_DIR) if f.endswith('.html') and f.startswith('page')]
    print(f"📸 Generating images for {len(html_files)} pages...")

    for fname in sorted(html_files):
        slug = fname.replace('.html', '')
        svg = generate_svg(slug, 'home')
        img_path = os.path.join(CONTENT_DIR, f'shape-{slug}.svg')
        with open(img_path, 'w') as f:
            f.write(svg)
        if len(html_files) % 100 == 0:
            print(f"  📸 {len(html_files)}...")

    print(f"✅ Generated {len(html_files)} images: shape-{slug}.svg")


def add_images_to_pages():
    """Add images to all HTML pages with meta tags"""
    html_files = [f for f in os.listdir(CONTENT_DIR) if f.endswith('.html') and f.startswith('page')]
    added = 0

    for fname in sorted(html_files):
        path = os.path.join(CONTENT_DIR, fname)
        with open(path, 'r') as f:
            content = f.read()

        slug = fname.replace('.html', '')
        image_url = f"{BASE_URL}/shape-{slug}.svg"

        # Skip if already has image
        if '<img' in content:
            continue

        # Create image block
        image_block = f'''
<div style="text-align:center;padding:20px;background:#f8f9fa;border-radius:8px;margin:20px 0;">
<img src="{image_url}" alt="{slug} - Knox Demand Home Guide" width="200" style="max-width:100%;" />
</div>'''

        # Add meta tags for image
        meta_tags = f'''
<meta name="image" content="{image_url}" />
<meta property="og:image" content="{image_url}" />
<meta property="og:type" content="article" />'''

        # Insert image before </body> (or before </article> if exists)
        if '</body>' in content:
            content = content.replace('</body>', image_block + '\n' + meta_tags + '\n</body>')
        elif '</article>' in content:
            content = content.replace('</article>', image_block + '\n' + meta_tags + '\n</article>')
        else:
            content = content.replace('</body>', image_block + '\n' + meta_tags + '\n</body>')

        with open(path, 'w') as f:
            f.write(content)
        added += 1

    print(f"✅ Added images to {added}/{len(html_files)} pages")


def deploy():
    """Deploy to Cloudflare Pages"""
    print("🚀 Deploying to Cloudflare Pages...")
    result = subprocess.run([
        os.path.join('node_modules', '.bin', 'wrangler'),
        'pages', 'deploy', CONTENT_DIR,
        '--project-name', PROJECT_NAME
    ], capture_output=True, text=True, cwd=CONTENT_DIR)

    # Run from knox directory
    result = subprocess.run([
        'node_modules/.bin/wrangler',
        'pages', 'deploy', CONTENT_DIR,
        '--project-name', PROJECT_NAME
    ], capture_output=True, text=True)

    print(result.stdout)
    print(result.stderr)
    print("✅ Deployment complete!")
    return result.returncode == 0


def generate_and_add():
    """Generate images and add to pages"""
    print("=" * 50)
    print("📸 KNOCK DEMAND IMAGE TOOL")
    print("=" * 50)
    print("\nStep 1/2: Generating images...")
    generate_images()
    print("\nStep 2/2: Adding images to pages...")
    add_images_to_pages()
    print("\n✅ Done! Run 'python3 image_tool.py deploy' to publish.")


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 image_tool.py [generate|add|deploy|all]")
        print("\nCommands:")
        print("  generate   Generate SVG images for all pages")
        print("  add        Add images to all HTML pages with meta tags")
        print("  deploy     Deploy to Cloudflare Pages")
        print("  all        Generate + add + deploy (recommended)")
        return

    command = sys.argv[1].lower()

    if command == 'generate':
        generate_images()
    elif command == 'add':
        add_images_to_pages()
    elif command == 'deploy':
        deploy()
    elif command == 'all':
        generate_and_add()
        deploy()
    else:
        print(f"❌ Unknown command: {command}")
        print("Usage: python3 image_tool.py [generate|add|deploy|all]")


if __name__ == '__main__':
    main()
