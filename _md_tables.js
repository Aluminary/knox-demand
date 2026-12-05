const fs = require('fs');
const r = JSON.parse(fs.readFileSync('_live_audit_full_5cd66aa1.json', 'utf8'));
const si = new Set(JSON.parse(fs.readFileSync('content/search-index.json', 'utf8')).pages.map(p => p.slug));

function trunc(s, n) { s = (s || '').replace(/\|/g, '\\|'); return s.length > n ? s.slice(0, n - 1) + '…' : s; }
function schemaInfo(x) {
  if (x.ldTypes.includes('Organization') && x.ldTypes.includes('Article')) return 'Organization+Article';
  if (x.ldTypes.includes('FAQPage')) return 'FAQPage';
  if (x.ldTypes.includes('Article')) return 'Article';
  if (x.ldTypes.includes('SearchPage')) return 'SearchPage';
  return x.ldTypes.join('+') || 'NONE';
}
function badUrl(x) {
  const s = JSON.stringify(x.ldBlocks.map(b => b.obj).filter(Boolean));
  return /https:\/\/https:\/\//.test(s);
}
function status(x) {
  const issues = [];
  if (x.brokenMeta > 0) issues.push('broken meta');
  if (!x.h1) issues.push('no H1');
  if (badUrl(x)) issues.push('bad schema URL');
  if (!si.has(x.slug)) issues.push('not in SI');
  if (issues.length === 0) return 'OK';
  return issues.join('; ');
}
function row(x) {
  return `| ${x.slug} | ${x.status} | ${trunc(x.title, 70)} | ${trunc(x.h1, 50) || '—'} | ${x.brokenMeta > 0 ? 'MISSING (broken tag)' : x.meta ? 'OK' : 'MISSING'} | ${schemaInfo(x)}${badUrl(x) ? ' (bad URL)' : ''} | ${status(x)} |`;
}

const siIssue = r.filter(x => x.category === 'si' && status(x) !== 'OK').sort((a, b) => a.slug.localeCompare(b.slug));
const nonSi = r.filter(x => x.category !== 'si').sort((a, b) => a.slug.localeCompare(b.slug));

console.log('### SI pages with issues (' + siIssue.length + ')\n');
console.log('| Page | HTTP | Title | H1 | Meta | Schema | Status |');
console.log('|---|---|---|---|---|---|---|');
siIssue.forEach(x => console.log(row(x)));

console.log('\n### Non-SI pages (' + nonSi.length + ')\n');
console.log('| Page | HTTP | Title | H1 | Meta | Schema | Status |');
console.log('|---|---|---|---|---|---|---|');
nonSi.forEach(x => console.log(row(x)));

console.log('\nCounts: siIssue=' + siIssue.length, 'nonSi=' + nonSi.length, 'total=' + (siIssue.length + nonSi.length));