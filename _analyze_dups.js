const fs = require('fs');
const r = JSON.parse(fs.readFileSync('_live_audit_full_5cd66aa1.json', 'utf8'));
const pages = r.filter(x => x.category === 'si');

function dupGroups(keyFn) {
  const map = {};
  for (const x of pages) {
    const k = keyFn(x);
    if (!k) continue;
    (map[k] = map[k] || []).push(x.slug);
  }
  return Object.entries(map).filter(([k, v]) => v.length > 1).map(([k, v]) => [k, v]);
}

const titleDups = dupGroups(x => x.title.trim().toLowerCase());
const h1Dups = dupGroups(x => x.h1.trim().toLowerCase());
console.log('SI pages', pages.length);
console.log('unique titles', new Set(pages.map(x => x.title.trim().toLowerCase())).size);
console.log('duplicate title groups', titleDups.length);
console.log('pages in duplicate title groups', titleDups.reduce((n, [, v]) => n + v.length, 0));
console.log('duplicate H1 groups', h1Dups.length, 'pages', h1Dups.reduce((n, [, v]) => n + v.length, 0));

console.log('\nTop title duplicates:');
titleDups.sort((a, b) => b[1].length - a[1].length).slice(0, 15).forEach(([k, v]) => {
  console.log(v.length, '|', k.slice(0, 90), '|', v.slice(0, 6).join(', '), v.length > 6 ? '...' : '');
});

console.log('\nTitle length stats (SI):');
const tl = pages.map(x => x.title.length);
console.log('min', Math.min(...tl), 'max', Math.max(...tl), 'avg', (tl.reduce((a, b) => a + b, 0) / tl.length).toFixed(1));
console.log('>60', tl.filter(n => n > 60).length, '>70', tl.filter(n => n > 70).length, '<30', tl.filter(n => n < 30).length);

console.log('\nMeta length stats (SI, nonempty):');
const ml = pages.filter(x => x.meta).map(x => x.meta.length);
console.log('min', Math.min(...ml), 'max', Math.max(...ml), 'avg', (ml.reduce((a, b) => a + b, 0) / ml.length).toFixed(1));
console.log('<120', ml.filter(n => n < 120).length, '<80', ml.filter(n => n < 80).length, '>160', ml.filter(n => n > 160).length);
console.log('missing', pages.filter(x => !x.meta).length, 'broken tags', pages.filter(x => x.brokenMeta > 0).length);

console.log('\nH1 stats (SI):');
const hl = pages.map(x => x.h1.length);
console.log('min', Math.min(...hl), 'max', Math.max(...hl), 'avg', (hl.reduce((a, b) => a + b, 0) / hl.length).toFixed(1));
console.log('missing', pages.filter(x => !x.h1).length, '>1 h1', pages.filter(x => x.h1Count > 1).length);

console.log('\nSchema types (SI):');
const dist = {};
for (const x of pages) { const k = x.ldTypes.join('+') || 'NONE'; dist[k] = (dist[k] || 0) + 1; }
console.log(dist);
console.log('pages with 0 ld', pages.filter(x => x.ldCount === 0).length, 'invalid', pages.filter(x => !x.ldOk).length);

console.log('\nBroken meta pages (SI):');
console.log(pages.filter(x => x.brokenMeta > 0 || !x.meta).map(x => x.slug).join(', '));

console.log('\nMissing H1 (SI):');
console.log(pages.filter(x => !x.h1).map(x => x.slug).join(', ') || 'none');