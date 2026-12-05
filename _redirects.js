const fs = require('fs');
const r = JSON.parse(fs.readFileSync('_live_audit_full_5cd66aa1.json', 'utf8'));
const redirects = r.filter(x => x.finalUrl && x.finalUrl !== x.requested);
console.log('redirects:', redirects.length, 'of', r.length);
const byHost = {};
for (const x of redirects) { const u = new URL(x.finalUrl); byHost[u.host + u.pathname.replace(/\.html$/, '') + (u.pathname.endsWith('.html') ? ' .html' : '')] = (byHost[u.host + u.pathname.replace(/\.html$/, '') + (u.pathname.endsWith('.html') ? ' .html' : '')] || 0) + 1; }
console.log('sample:');
redirects.slice(0, 10).forEach(x => console.log(x.slug, '=>', x.finalUrl));
console.log('last:');
redirects.slice(-5).forEach(x => console.log(x.slug, '=>', x.finalUrl));