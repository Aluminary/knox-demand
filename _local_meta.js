const fs = require('fs');
const crypto = require('crypto');
const path = require('path');
const dir = 'content';
const files = ['index.html', 'about.html', 'glossary.html', 'page08-electrical.html', 'dummy_check.html', 'live_home.html', 'live_p01.html', 'live_p03.html', 'live_p19.html', 'live_page01.html', 'page500-story-home-journey.html.html', 'page501-story-home-fixes-planting.html.html', 'search.html'];
const hashes = {};
for (const f of files) {
  const p = path.join(dir, f);
  if (!fs.existsSync(p)) { console.log('MISSING local', f); continue; }
  const buf = fs.readFileSync(p);
  const h = crypto.createHash('sha256').update(buf).digest('hex').slice(0, 16);
  hashes[f] = h;
  console.log(buf.length, h, f);
}
console.log('\nDuplicate local hashes:', Object.entries(hashes).filter(([f, h]) => files.slice(0, -1).includes(f) && hashes['index.html'] === h).map(([f]) => f));

console.log('\n=== local page01-21 meta ===');
const dir2 = fs.readdirSync(dir);
const pageFiles = dir2.filter(f => /^page\d{1,3}[-_].*\.html$/.test(f)).sort();
for (const f of pageFiles.slice(0, 25)) {
  const html = fs.readFileSync(path.join(dir, f), 'utf8');
  const valid = /<meta[^>]*name=["']description["'][^>]*>/i.test(html);
  const occurrences = (html.match(/name=["']description["']/gi) || []).length;
  console.log((valid ? 'OK  ' : 'BAD '), occurrences, f);
}