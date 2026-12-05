const fs = require('fs');
const r = JSON.parse(fs.readFileSync('_live_audit_full_5cd66aa1.json', 'utf8'));
const si = new Set(JSON.parse(fs.readFileSync('content/search-index.json', 'utf8')).pages.map(p => p.slug));

const rows = r.map(x => {
  const issues = [];
  if (x.status !== 200) issues.push('HTTP ' + x.status);
  if (x.brokenMeta > 0) issues.push('broken meta tag');
  if (!x.metaTagExists) issues.push('no meta tag');
  if (!x.h1) issues.push('no H1');
  if (x.h1Count > 1) issues.push('multiple H1');
  if (x.ldCount === 0) issues.push('no JSON-LD');
  if (!x.ldOk) issues.push('invalid JSON-LD');
  if (!x.ldTypes.length) issues.push('no schema type');
  const badUrl = (() => {
    const s = JSON.stringify(x.ldBlocks.map(b => b.obj).filter(Boolean));
    return /https:\/\/https:\/\//.test(s);
  })();
  if (badUrl) issues.push('malformed schema URL');
  if (!si.has(x.slug)) issues.push('not in SI');
  return { slug: x.slug, status: x.status, title: x.title, h1: x.h1, meta: x.meta ? (x.brokenMeta ? 'BROKEN TAG' : 'OK') : 'MISSING', schema: x.ldTypes.join('+') || 'NONE', si: si.has(x.slug) ? 'yes' : 'no', issues: issues.join('; ') };
});

const issueRows = rows.filter(x => x.issues);
const clean = rows.filter(x => !x.issues);
console.log('total', rows.length, 'clean', clean.length, 'issue pages', issueRows.length);
console.log('by issue:');
const counts = {};
for (const x of issueRows) for (const i of x.issues.split('; ')) counts[i] = (counts[i] || 0) + 1;
console.log(counts);

console.log('\n=== ISSUE PAGES ===');
for (const x of issueRows.sort((a, b) => a.slug.localeCompare(b.slug))) {
  console.log([x.slug, x.status, JSON.stringify(x.title).slice(0, 80), JSON.stringify(x.h1).slice(0, 60), x.meta, x.schema, x.si, x.issues].join(' | '));
}

console.log('\n=== CLEAN PAGES SAMPLE ===');
console.log(clean.slice(0, 10).map(x => x.slug).join(', '));
console.log('...');
console.log(clean.slice(-5).map(x => x.slug).join(', '));

// write csv
const esc = v => '"' + String(v || '').replace(/"/g, '""') + '"';
const lines = [['Page', 'HTTP', 'Title', 'H1', 'Meta', 'Schema', 'InSI', 'Status', 'Issues'], ...rows.map(x => [x.slug, x.status, x.title, x.h1, x.meta, x.schema, x.si, x.issues ? 'ISSUE' : 'OK', x.issues])];
fs.writeFileSync('_live_audit_report_5cd66aa1.csv', lines.map(l => l.map(esc).join(',')).join('\n'));
console.log('\nwrote _live_audit_report_5cd66aa1.csv', lines.length, 'rows');