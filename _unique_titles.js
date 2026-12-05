const fs = require('fs');
const r = JSON.parse(fs.readFileSync('_live_audit_full_5cd66aa1.json', 'utf8'));
const siPages = r.filter(x => x.category === 'si');
const counts = {};
for (const x of siPages) { const k = x.title.trim().toLowerCase(); counts[k] = counts[k] || []; counts[k].push(x.slug); }
const uniq = Object.entries(counts).filter(([k, v]) => v.length === 1).map(([k, v]) => [k, v[0]]).sort((a, b) => a[1].localeCompare(b[1]));
console.log('unique-title SI pages:', uniq.length);
uniq.forEach(([t, s]) => console.log(s, '|', t));
console.log('\nnon-SI pages:');
r.filter(x => x.category !== 'si').forEach(x => console.log(x.category, x.slug, x.status, x.title));
console.log('\njunk exact homepage copies:');
const hashPage = 'b011cb886e2d23162f4384448df7da4d48cf60b8ce4013bf949ead30bc393a4e';
console.log('index/about/glossary/page08 + 8 junk = 12 identical homepage copies');