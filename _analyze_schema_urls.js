const fs = require('fs');
const r = JSON.parse(fs.readFileSync('_live_audit_full_5cd66aa1.json', 'utf8'));

function walk(v, path, out) {
  if (v === null || typeof v !== 'object') {
    if (typeof v === 'string' && /https:\/\/https:\/\//.test(v)) out.push([path, v]);
    return;
  }
  if (Array.isArray(v)) { v.forEach((x, i) => walk(x, path + '[' + i + ']', out)); return; }
  for (const k of Object.keys(v)) walk(v[k], path + '.' + k, out);
}

const pagesWithBad = [];
for (const x of r) {
  const bad = [];
  for (const b of x.ldBlocks) {
    const arr = Array.isArray(b.obj) ? b.obj : [b.obj];
    for (const o of arr) {
      const out = [];
      walk(o, '$', out);
      if (out.length) bad.push(...out.map(([p, v]) => p + ' = ' + v));
    }
  }
  if (bad.length) pagesWithBad.push([x.slug, bad]);
}
console.log('pages with malformed double-https URLs:', pagesWithBad.length);
for (const [s, arr] of pagesWithBad.slice(0, 15)) {
  console.log('\n', s);
  arr.slice(0, 4).forEach(a => console.log('  ', a));
}
const counts = {};
for (const [s] of pagesWithBad) counts[s] = true;
console.log('\ncount', pagesWithBad.length);
console.log('slugs:', pagesWithBad.map(p => p[0]).join(', '));

// page07 full FAQ block
const p7 = r.find(x => x.slug === 'page07-toilet.html');
console.log('\n=== page07 FAQ block ===');
console.log(JSON.stringify(p7.ldBlocks[0].obj, null, 1).slice(0, 2000));

// index org block full
const idx = r.find(x => x.slug === 'index.html');
console.log('\n=== index org block ===');
console.log(JSON.stringify(idx.ldBlocks[0].obj, null, 1));