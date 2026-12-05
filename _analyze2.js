const fs = require('fs');
const r = JSON.parse(fs.readFileSync('_live_audit_5cd66aa1.json', 'utf8'));

const org = r.filter(x => x.ldTypes.includes('Organization'));
console.log('Organization pages:', org.length, org.map(x => x.slug));
const faq = r.filter(x => x.ldTypes.includes('FAQPage'));
console.log('\nFAQ pages:', faq.length);
faq.forEach(x => console.log(' ', x.slug, '| ldCount', x.ldCount, '| meta?', !!x.meta, '| title', x.title));
const onlyArticle = r.filter(x => x.ldTypes.length === 1 && x.ldTypes[0] === 'Article');
console.log('\nArticle-only:', onlyArticle.length);
const search = r.filter(x => x.ldTypes.includes('SearchPage'));
console.log('\nSearchPage:', search.map(x => x.slug));

console.log('\n=== TITLE LENGTHS ===');
const tl = r.map(x => [x.title.length, x.slug]);
tl.sort((a, b) => a[0] - b[0]);
console.log('shortest:', tl.slice(0, 8));
console.log('longest:', tl.slice(-8));
console.log('title >60:', tl.filter(x => x[0] > 60).length, '>70:', tl.filter(x => x[0] > 70).length);

console.log('\n=== META LENGTHS (nonempty) ===');
const ml = r.filter(x => x.meta).map(x => [x.meta.length, x.slug]);
ml.sort((a, b) => a[0] - b[0]);
console.log('shortest:', ml.slice(0, 8));
console.log('longest:', ml.slice(-8));
console.log('meta <120:', ml.filter(x => x[0] < 120).length, '>160:', ml.filter(x => x[0] > 160).length);

console.log('\n=== DUPLICATE TITLES ===');
const byTitle = {};
for (const x of r) { const k = (x.title || '').trim().toLowerCase(); (byTitle[k] = byTitle[k] || []).push(x.slug); }
const dups = Object.entries(byTitle).filter(([k, v]) => v.length > 1);
console.log('duplicate title groups:', dups.length);
dups.slice(0, 20).forEach(([k, v]) => console.log(' ', k.slice(0, 80), '=>', v.slice(0, 5)));

console.log('\n=== H1 lengths ===');
const hl = r.map(x => [x.h1.length, x.slug]).sort((a, b) => a[0] - b[0]);
console.log('shortest:', hl.slice(0, 8));
console.log('longest:', hl.slice(-5));