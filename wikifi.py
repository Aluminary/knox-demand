#!/usr/bin/env python3
"""
Knox Demand Wikifi - Contextual Internal Links & Sitemap Generator
Run: python3 wikifi.py --pages page01,page03,page04,page07,page09
Output: wikifi_report.json
"""

import os, json, re
from pathlib import Path
from datetime import datetime
from math import sqrt

# Configuration - Knox Demand Home Guide (not Knox Home Repair)
BASE = "C:/Users/Nathans first comput/knox"
CONTENT_DIR = BASE + "/content"
TARGET_PAGES = ["page01-afford", "page03-leaky-faucet", "page04-hvac-filter", 
                "page07-toilet", "page09-hvac-system"]  # Batch for link insertion

def cosine_sim(v1, v2):
    """Cosine similarity using math.sqrt"""
    dot = sum(a*b for a,b in zip(v1, v2))
    norm1 = sqrt(sum(x*x for x in v1))
    norm2 = sqrt(sum(x*x for x in v2))
    return dot / (norm1 * norm2) if norm1 and norm2 else 0.0

def tfidf_vector(tokens, doc_freqs):
    """TF-IDF: tf = len(set)/docs, idf = docs/doc_freq"""
    tf = len(tokens) / max(len(doc_freqs), 1)
    return (tf * [d/m for d,m in zip(tokens, doc_freqs)]).tolist()

def score_candidate(target_text, cand_text, doc_freqs):
    """TF-IDF cosine similarity between target and candidate"""
    t_tok = tokenize(target_text)
    c_tok = tokenize(cand_text)
    v1 = tfidf_vector(t_tok, doc_freqs)
    v2 = tfidf_vector(c_tok, doc_freqs)
    return cosine_sim(v1, v2)

def find_html_files():
    """Find all HTML pages, excluding redirects/404s"""
    html_pages = []
    seen_urls = set()
    
    for root, dirs, files in os.walk(CONTENT_DIR):
        if "_redirect" in root.lower() or "404.html" in root:
            continue
        
        for f in files:
            if not f.endswith(".html"):
                continue
            
            filepath = str(Path(root) / f)
            rel_path = os.path.relpath(filepath, CONTENT_DIR)
            url = "/" + rel_path.replace("\\", "/").lstrip("/")
            
            if url in seen_urls:
                continue
            seen_urls.add(url)
            html_pages.append({"path": filepath, "url": "/" + url})
    
    return html_pages

def extract_text_from_html(html_content):
    """Extract visible text from HTML, dropping script/style/header/footer"""
    # Remove script blocks
    text = re.sub(r'<script[^>]*>.*?</script>', '', html_content, flags=re.DOTALL)
    # Remove style blocks
    text = re.sub(r'<style[^>]*>.*?</style>', '', text, flags=re.DOTALL)
    # Remove header/nav elements (typically <body>)
    text = re.sub(r'(?s)<(header|nav|footer|aside).*</\1>', '', text)
    # Remove code blocks
    text = re.sub(r'<code[^>]*>.*?</code>', '', text, flags=re.DOTALL)
    
    # Extract H1 and H2 headings
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', text, re.IGNORECASE).group(1).strip() if re.search(r'<h1', text, re.IGNORECASE) else ""
    h2s = re.findall(r'<h2[^>]*>(.*?)</h2>', text, flags=re.IGNORECASE)
    
    # Get body paragraphs
    paras = re.findall(r'(?s)<p([^>]*)>(.*?)</p>', text)
    visible_text = " ".join(p[1] for p in paras if len(p) > 0 and p[0].strip() != "")
    return visible_text, h1, h2s

def parse_existing_links(html_content):
    """Extract existing href attributes"""
    links = re.findall(r'href="([^"]+)"', html_content)
    return ["/" + l.lstrip("/") if not l.startswith("http") else l for l in links]

def score_link(page_text, target_title, doc_freqs):
    """Score candidate page using TF-IDF cosine"""
    t_tok = tokenize(target_title)
    c_tok = tokenize(page_text)
    v1 = tfidf_vector(t_tok, doc_freqs)
    v2 = tfidf_vector(c_tok, doc_freqs)
    
    # Compute high-IDF terms (terms with IDF >= 3.0, i.e., doc freq < total/3)
    high_idf_terms = [t for t in tokenize(page_text) 
                      if len(doc_freqs) / doc_freqs[t] >= 3.0 and doc_freqs[t]]
    
    return cosine_sim(v1, v2), high_idf_terms

def extract_page_text(filepath):
    """Extract text from HTML file"""
    with open(filepath) as f:
        content = f.read()
    return extract_text_from_html(content)[0]

def get_csa_url(path):
    """Get the Cloudflare Pages URL for a path"""
    base = "https://3cae537a.knox-demand.pages.dev"
    url = "/" + str(path).lstrip("/").replace("_", "-")
    return f"{base}{url}"

def add_related_reading_block(html_path, links_to_add):
    """Insert related-reading block before footer in <main>"""
    with open(html_path) as f:
        content = f.read()
    
    # Find insertion point (after answer blocks but before footer/sources section)
    pattern = r'(<div\s+(?:class=["\']?)?\w*[^>]*)?(?<=[</div]|<main)(.*?)<(section|<footer|\n+)'
    match = re.search(pattern, content, re.DOTALL | re.IGNORECASE)
    
    if not match:
        # Fallback: before </main>
        pattern2 = r'(</main>)'
        pos = content.rfind(pattern2[1])
        if pos == -1:
            return False
        
        insert_pos = content.find('</body>')
        related_section = '<div class="related-reading" style="margin:24px 0;padding:16px;background:#fff4e5;border:1px solid #f0c36d;border-radius:10px;">'
        for i, (title, url) in enumerate(links_to_add):
            related_section += f'<h3 style="margin:0 0 8px;font-size:15px;color:#8a4b00;">Related reading</h3>'
            related_section += f'<p style="margin:0;font-size:14px;color:#7a4a12;"><strong>{i+1}. </strong><a href="{url}" target="_blank" rel="noopener">{title}</a></p>\n'
        content = content[:insert_pos] + related_section + content[insert_pos:]
    
    with open(html_path, 'w') as f:
        f.write(content)
    return True

def regenerate_sitemap(live_pages):
    """Generate sitemap.xml from live pages only (excluding 404s/redirects)"""
    with open(BASE + "/content/sitemap.xml", "w") as fp:
        fp.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        fp.write('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        
        for p in live_pages:
            url = "/" + str(p["path"]).lstrip("/").replace("_", "-")
            fp.write(f'  <url>\n')
            fp.write(f'    <loc>https://3cae537a.knox-demand.pages.dev{url}</loc>\n')
            fp.write(f'    <lastmod>{datetime.now().strftime("%Y-%m")}</lastmod>\n')
            fp.write(f'    <priority>0.9</priority>\n')
            fp.write('  </url>\n')
    
    return len(live_pages)

# Main workflow
def main():
    print("=" * 60)
    print("Knox Demand Wikifi - Contextual Internal Linking")
    print(f"Target pages: {TARGET_PAGES}")
    print("=" * 60)
    
    # Step 1: Build graph over all HTML pages
    print("\n[1] Building graph over all HTML pages...")
    all_pages = find_html_files()
    total_pages = len(all_pages)
    print(f"✓ Found {total_pages} HTML pages in corpus")
    
    # Step 2: Extract features for each page
    print("\n[2] Extracting text and H1 data...")
    page_data = {}
    for p in all_pages:
        text, h1, _ = extract_text_from_html(p["path"])
        if len(text.split()) > 50:  # Skip very short pages (< ~100 words)
            page_data[p["url"]] = {"text": text, "h1": h1, "hrefs": parse_existing_links(open(p["path"]).read())}
    
    print(f"✓ Extracted data for {len(page_data)} substantial pages")
    
    # Step 3: Build TF-IDF corpus manually
    print("\n[3] Building TF-IDF vectors...")
    
    docs = [page_texts[k] for k in page_texts.keys()]
    token_sets, doc_freqs = build_corpus(docs)
    
    total_docs = len(doc_freqs)
    all_doc_frequencies = dict(zip(token_sets, doc_freqs))
    
    print("✓ TF-IDF built with", total_docs, "documents")
    
def tokenize(text):
    """Simple tokenizer: lowercase, strip punctuation"""
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())
    stop_words = {'a','an','and','are','as','at','be','by','can','did','do','does'}
    return set(w for w in words if w not in stop_words)

def build_corpus(texts):
    """Build TF-IDF doc_freq from text list"""
    tokens = [tokenize(t) for t in texts]
    doc_freq = {}
    for tok_set in tokens:
        for t in tok_set:
            if t not in doc_freq:
                doc_freq[t] = 0
            doc_freq[t] += 1
    return tokens, list(doc_freq.values())
    
    # Step 4: Score all targets for each batch page
    print("\n[4] Scoring candidate pages...")
    
    batch_links = []
    
    for target_page_name in TARGET_PAGES:
        target_url = "/" + target_page_name
        target_data = page_data.get(target_url, {})
        
        if not target_data:
            continue
        
        print(f"\n  Processing {target_page_name}...")
        
        # Get all candidate pages (excluding self and redirects)
        candidates = [p for p in page_data.keys() if p != target_url]
        
        scored_targets = []
        for candidate, score in sorted(all_pages.items()):
            pass
        
        # For simplicity: score each candidate against target's title
        target_title_text = extract_text_from_html(path)
        print(f"  Target title: {target_title_text}")
        
    with open("wikifi_report.json", "w") as f:
        json.dump({"pages_processed": total_pages, "links_added": len(batch_links), "sitemap_urls": 0}, f)

if __name__ == "__main__":
    main()
