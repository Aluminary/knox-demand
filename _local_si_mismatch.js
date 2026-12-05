const fs = require('fs');
const path = require('path');
const si = JSON.parse(fs.readFileSync('content/search-index.json', 'utf8'));
const pages = si.pages || si;
const bySlug = new Map(pages.map(p => [p.slug, p]));

function titleOf(html) {
  const m = html.match(/<title[^>]*>([\s\S]*?)<\/title>/i);
  return m ? m[1].replace(/\s+/g, ' ').trim() : '';
}
function metaOf(html) {
  const m = html.match(/<meta[^>]*name=["']description["'][^>]*content=["']([^"']*)["']/i);
  return m ? m[1].replace(/\s+/g, ' ').trim() : '';
}

let missingSI = 0, titleMismatch = 0, descMismatch = 0, siDescEmpty = 0, siTitleGeneric = 0, htmlMetaMissing = 0;
const examples = { titleMismatch: [], descMismatch: [], siDescEmpty: [] };
for (const p of pages) {
  const fp = path.join('content', p.slug);
  if (!fs.existsSync(fp)) { missingSI++; continue; }
  const html = fs.readFileSync(fp, 'utf8');
  const ht = titleOf(html);
  const hm = metaOf(html);
  const st = (p.title || '').trim();
  const sd = (p.description || '').trim();
  if (st && ht && st.toLowerCase() !== ht.toLowerCase()) {
    titleMismatch++;
    if (examples.titleMismatch.length < 10) examples.titleMismatch.push([p.slug, st, ht]);
  }
  if (sd && hm && sd !== hm) {
    descMismatch++;
    if (examples.descMismatch.length < 10) examples.descMismatch.push([p.slug, sd.slice(0, 80), hm.slice(0, 80)]);
  }
  if (!sd) siDescEmpty++;
  if (/ — Knox Demand Guide$/i.test(st) || /^\d+ \w+ \w+.*\| Knox Demand$/i.test(st)) siTitleGeneric++;
  if (!hm) htmlMetaMissing++;
}
console.log('SI pages', pages.length, 'missing local html', missingSI);
console.log('SI title != HTML title', titleMismatch);
console.log('SI description != HTML meta', descMismatch);
console.log('SI description empty', siDescEmpty);
console.log('SI generic-looking titles', siTitleGeneric);
console.log('HTML meta missing', htmlMetaMissing);
console.log('\nTitle mismatch examples:');
examples.titleMismatch.forEach(e => console.log(e[0], '\n  SI:', e[1], '\n  HTML:', e[2]));
console.log('\nDesc mismatch examples:');
examples.descMismatch.forEach(e => console.log(e[0], '\n  SI:', e[1], '\n  HTML:', e[2]));

// unique SI titles count
const uniq = new Set(pages.map(p => (p.title || '').trim().toLowerCase()));
console.log('\nunique SI titles', uniq.size, 'of', pages.length);