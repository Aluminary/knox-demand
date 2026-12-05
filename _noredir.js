const fs = require('fs');
const r = JSON.parse(fs.readFileSync('_live_audit_full_5cd66aa1.json', 'utf8'));
const noRedir = r.filter(x => !x.finalUrl || x.finalUrl === x.requested);
console.log('no redirect:', noRedir.length);
noRedir.forEach(x => console.log(x.category, x.slug, x.status, x.requested, '=>', x.finalUrl));
console.log('\nredirect count:', r.length - noRedir.length);