const fs = require('fs');
const r = JSON.parse(fs.readFileSync('_live_audit_5cd66aa1.json', 'utf8'));

const noMeta = r.filter(x => !x.meta);
const noH1 = r.filter(x => !x.h1);
console.log('=== NO META (' + noMeta.length + ') ===');
for (const x of noMeta) console.log(x.slug, '|', x.status, '|', JSON.stringify(x.siTitle), '| ld', x.ldCount, x.ldTypes.join('/'));

console.log('\n=== NO H1 (' + noH1.length + ') ===');
for (const x of noH1) console.log(x.slug, '|', x.status, '|', JSON.stringify(x.title), '| h1Count', x.h1Count);

console.log('\n=== TITLE MISMATCH vs SI ===');
let tm = 0;
for (const x of r) {
  const a = (x.title || '').trim();
  const b = (x.siTitle || '').trim();
  if (a && b && a.toLowerCase() !== b.toLowerCase()) { tm++; if (tm <= 20) console.log(x.slug, '\n  live:', a, '\n  si  :', b); }
}
console.log('title mismatches', tm);

console.log('\n=== META MISMATCH vs SI ===');
let mm = 0;
for (const x of r) {
  const a = (x.meta || '').trim();
  const b = (x.siDesc || '').trim();
  if (a && b && a !== b) { mm++; if (mm <= 20) console.log(x.slug, '\n  live:', a.slice(0, 120), '\n  si  :', b.slice(0, 120)); }
}
console.log('meta mismatches', mm);

console.log('\n=== LD TYPES COUNTS ===');
const counts = {};
for (const x of r) for (const t of x.ldTypes) counts[t] = (counts[t] || 0) + 1;
console.log(counts);

console.log('\n=== PAGES BY LD COUNT/TYPE ===');
const combo = {};
for (const x of r) { const k = x.ldCount + ':' + x.ldTypes.join('+'); combo[k] = (combo[k] || 0) + 1; }
console.log(combo);

console.log('\n=== EXTRA PAGES ===');
for (const x of r) if (x.slug === 'about.html' || x.slug === 'glossary.html' || x.slug === 'search.html' || x.slug === 'page08-electrical.html') {
  console.log(x.slug, x.status, 'title=', x.title, '| h1=', x.h1, '| ld=', x.ldTypes.join('/'));
}

console.log('\n=== EMPTY/MISSING ANY ===');
console.log('status not 200:', r.filter(x => x.status !== 200).length);
console.log('ld invalid:', r.filter(x => !x.ldOk).length);
console.log('ld count 0:', r.filter(x => x.ldCount === 0).length);
console.log('ld valid count < ld count:', r.filter(x => x.ldValidCount < x.ldCount).length);

console.log('\n=== LONGEST/SIZE ===');
console.log('total pages', r.length);
const emptyFields = r.filter(x => !x.title || !x.meta || !x.h1 || x.ldCount === 0).map(x => [x.slug, 'T' + !!x.title, 'M' + !!x.meta, 'H' + !!x.h1, 'L' + x.ldCount]);
console.log('pages with any empty/missing:', emptyFields.length);
console.log(emptyFields.map(e => e.join(' ')).join('\n'));