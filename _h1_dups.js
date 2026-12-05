const fs = require('fs');
const r = JSON.parse(fs.readFileSync('_live_audit_full_5cd66aa1.json', 'utf8'));
const pages = r.filter(x => x.category === 'si');
const map = {};
for (const x of pages) { const k = x.h1.trim().toLowerCase(); (map[k] = map[k] || []).push(x.slug); }
const dups = Object.entries(map).filter(([k, v]) => v.length > 1).sort((a, b) => b[1].length - a[1].length);
console.log('duplicate H1 groups:', dups.length, 'pages:', dups.reduce((n, [, v]) => n + v.length, 0));
dups.slice(0, 12).forEach(([k, v]) => console.log(v.length, '|', k.slice(0, 80), '|', v.slice(0, 4).join(', ')));
console.log('\nunique H1 pages:', Object.values(map).filter(v => v.length === 1).length);