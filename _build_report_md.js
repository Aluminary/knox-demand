const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const audit = JSON.parse(fs.readFileSync('_live_audit_full_5cd66aa1.json', 'utf8'));
const si = JSON.parse(fs.readFileSync('content/search-index.json', 'utf8'));
const siPages = si.pages || si;
const siSet = new Set(siPages.map(p => p.slug));

const siAudit = audit.filter(x => x.category === 'si');
const nonSi = audit.filter(x => x.category !== 'si');

function trunc(s, n) { s = (s || '').replace(/\|/g, '/'); return s.length > n ? s.slice(0, n - 1) + '…' : s; }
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
  if (!siSet.has(x.slug)) issues.push('not in SI');
  return issues.length ? issues.join('; ') : 'OK';
}
function row(x) {
  return `| ${x.slug} | ${x.status} | ${trunc(x.title, 70)} | ${trunc(x.h1, 50) || '—'} | ${x.brokenMeta > 0 ? 'MISSING (broken tag)' : x.meta ? 'OK' : 'MISSING'} | ${schemaInfo(x)}${badUrl(x) ? ' (bad URL)' : ''} | ${status(x)} |`;
}
function dupGroups(list, key) {
  const map = {};
  for (const x of list) { const k = (x[key] || '').trim().toLowerCase(); if (k) (map[k] = map[k] || []).push(x.slug); }
  return Object.entries(map).filter(([, v]) => v.length > 1).map(([k, v]) => [k, v]).sort((a, b) => b[1].length - a[1].length);
}
const titleDups = dupGroups(siAudit, 'title');
const h1Dups = dupGroups(siAudit, 'h1');

const siIssue = siAudit.filter(x => status(x) !== 'OK').sort((a, b) => a.slug.localeCompare(b.slug));
const nonSiSorted = nonSi.slice().sort((a, b) => a.slug.localeCompare(b.slug));

// schema counts
const ldDist = {};
for (const x of audit) { const k = x.ldTypes.join('+') || 'NONE'; ldDist[k] = (ldDist[k] || 0) + 1; }
const badUrlPages = audit.filter(badUrl).map(x => x.slug);

// SI metadata stats vs local HTML
function titleOf(html) { const m = html.match(/<title[^>]*>([\s\S]*?)<\/title>/i); return m ? m[1].replace(/\s+/g, ' ').trim() : ''; }
function metaOf(html) { const m = html.match(/<meta[^>]*name=["']description["'][^>]*content=["']([^"']*)["']/i); return m ? m[1].replace(/\s+/g, ' ').trim() : ''; }
let siTitleMismatchLocal = 0, siDescEmpty = 0;
for (const p of siPages) {
  const fp = path.join('content', p.slug);
  if (!fs.existsSync(fp)) continue;
  const html = fs.readFileSync(fp, 'utf8');
  if ((p.title || '').trim() && titleOf(html) && (p.title || '').trim().toLowerCase() !== titleOf(html).toLowerCase()) siTitleMismatchLocal++;
  if (!(p.description || '').trim()) siDescEmpty++;
}

// local HTML duplicate stats
const localFiles = fs.readdirSync('content').filter(f => f.endsWith('.html') && !f.startsWith('.'));
const localRows = localFiles.map(f => {
  const html = fs.readFileSync(path.join('content', f), 'utf8');
  return { file: f, title: titleOf(html), h1: (html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i) || [])[1] ? 'yes' : 'no' };
});
function localDups(key) {
  const map = {};
  for (const x of localRows) { const k = (x[key] || '').trim().toLowerCase(); if (k) (map[k] = map[k] || []).push(x.file); }
  const dups = Object.entries(map).filter(([, v]) => v.length > 1);
  return { unique: Object.values(map).filter(v => v.length === 1).length, dupPages: dups.reduce((n, [, v]) => n + v.length, 0), groups: dups.length };
}
const localTitleDups = localDups('title');
const localH1Dups = localDups('h1');

const md = [];
md.push('# SEO Audit — Knox Demand (5cd66aa1)');
md.push('');
md.push('**URL:** https://5cd66aa1.knox-demand.pages.dev  ');
md.push('**Run:** 2026-12-04  ');
md.push('**Scope:** 704 HTML URLs (692 search-index pages + 12 non-index HTML files), plus live `search-index.json`.');
md.push('');
md.push('## Bottom line');
md.push('');
md.push('- **HTTP:** 704/704 URLs return **200** (including the 11 duplicate homepage copies and search.html).');
md.push('- **Structure:** 671/692 search-index pages are structurally clean (title, meta, H1, valid JSON-LD). **21 SI pages have issues**; all 12 non-SI files also have issues.');
md.push('- **Biggest SEO problem:** only **22/692 SI pages have unique titles**; **670/692 (96.8%) share one of 53 duplicate title groups** (and the same 53 duplicate H1 groups). Only **page04** is both uniquely titled and structurally clean.');
md.push('- **search-index.json:** all **692/692 content slugs** are present and return 200, but **12 HTML files are not referenced** (11 exact homepage copies + search.html). The SI is also stale: **671/692 descriptions are empty** and **690/692 titles differ from the updated local HTML**.');
md.push('- **Schema:** all 704 pages have valid JSON-LD, but **29 pages contain malformed `https://https://49ac77ed...` URLs** (old host + double scheme); page10 also has a `knnx-demand` typo.');
md.push('- **Root cause:** 5cd66aa1 is serving an old build. The local `content/` HTML has 690/704 unique titles and corrected meta, but the live build and `search-index.json` still carry the old generic templates. Rebuild the SI and redeploy.');
md.push('');
md.push('## Page-level results — SI pages with issues (21)');
md.push('');
md.push('| Page | HTTP | Title | H1 | Meta | Schema | Status |');
md.push('|---|---|---|---|---|---|---|');
siIssue.forEach(x => md.push(row(x)));
md.push('');
md.push('## Page-level results — non-SI pages (12)');
md.push('');
md.push('| Page | HTTP | Title | H1 | Meta | Schema | Status |');
md.push('|---|---|---|---|---|---|---|');
nonSiSorted.forEach(x => md.push(row(x)));
md.push('');
md.push('The 11 non-SI homepage copies are byte-identical to `index.html` (7,188 bytes, SHA-256 `b011cb88…`): about.html, glossary.html, page08-electrical.html, dummy_check.html, live_home.html, live_p01.html, live_p03.html, live_p19.html, live_page01.html, page500-story-home-journey.html.html, page501-story-home-fixes-planting.html.html. They are not linked from the homepage and not in the SI.');
md.push('');
md.push('## Duplicate titles / H1s (692 SI pages)');
md.push('');
md.push('| Duplicate group | Pages | Example slugs |');
md.push('|---|---:|---|');
titleDups.slice(0, 12).forEach(([k, v]) => {
  md.push(`| ${trunc(k, 70)} | ${v.length} | ${v.slice(0, 4).map(s => '`' + s + '`').join(', ')}${v.length > 4 ? ' …' : ''} |`);
});
md.push('');
md.push(`**Totals:** ${titleDups.length} duplicate title groups covering ${titleDups.reduce((n, [, v]) => n + v.length, 0)} pages; ${h1Dups.length} duplicate H1 groups covering the same pages. ${siPages.length - titleDups.reduce((n, [, v]) => n + v.length, 0)} SI pages have unique titles (22); the other 670 are in duplicate groups.`);
md.push('');
md.push('Top groups: 40 HVAC pages (`home hvac repair — knox demand guide`), 30 `home home repair`, 30 `home home improvement`, then 20 each for appliances, fabric, repair service, maintenance, handyman, DIY, and clothing repair.');
md.push('');
md.push('## search-index.json coverage and metadata');
md.push('');
md.push('| Check | Result |');
md.push('|---|---|');
md.push(`| Slug coverage | ${siPages.length}/692 content slugs present; every one returns 200 |`);
md.push(`| Pages not in SI | 12/704 HTML files (11 homepage copies + search.html) |`);
md.push(`| SI descriptions empty | ${siDescEmpty}/692 |`);
md.push(`| SI title ≠ local HTML title | ${siTitleMismatchLocal}/692 (local HTML has been updated; SI has not) |`);
md.push(`| SI generic/duplicate titles | 670/692 |`);
md.push(`| Live SI vs live HTML title mismatches | 2 (page19-bed-bug-bites, page19-garden-bed) |`);
md.push(`| Live SI vs live HTML description mismatches | 4 (page04-hvac-filter, page19-bed-bug-bites, page20-toddler-bed, page21-mattress) |`);
md.push(`| Live SI vs local SI | byte-identical (same stale file) |`);
md.push('');
md.push('The live `search-index.json` is the same file as `content/search-index.json` (SHA-256 `f1df6f74…`). It has all the right slugs but stale/empty metadata for the generated pages.');
md.push('');
md.push('## JSON-LD schema');
md.push('');
md.push('| Type | Pages (of 704) |');
md.push('|---|---:|');
for (const [k, v] of Object.entries(ldDist).sort((a, b) => b[1] - a[1])) md.push(`| ${k} | ${v} |`);
md.push('');
md.push(`All 704 pages have at least one JSON-LD block and all blocks parse. **${badUrlPages.length} pages contain malformed URLs** of the form \`https://https://49ac77ed.knox-demand.pages.dev.knox-demand.pages.dev/…\` (double scheme + duplicated host). This affects 12 Organization+Article pages, search.html, and 16 FAQ/Article pages (06, 07, 09–21). page10 also has \`knnx-demand\` in one URL.`);
md.push('');
md.push('The 12 Organization+Article pages are index.html, about.html, glossary.html, page08-electrical.html, the 8 stray test files, and the 11 homepage copies (index is the original; the other 11 are copies). The Organization block uses the old `49ac77ed` host.');
md.push('');
md.push('## Additional issues');
md.push('');
md.push('- `/sitemap.xml` returns the homepage HTML (200, `text/html`, 7,188 bytes), not an XML sitemap. `/robots.txt` also returns the homepage HTML (200, `text/html`).');
md.push('- Sampled pages (page01, page100, index) have no `<link rel="canonical">` and no `og:url`. The local files have canonical/OG URLs pointing to an old host (`3cae537a` / `49ac77ed`).');
md.push('- The 11 duplicate homepage copies are not linked from the homepage, but they return 200 and have no `noindex`, so they are indexable if discovered.');
md.push('');
md.push('## Recommended fixes (priority)');
md.push('');
md.push('1. **Rebuild `search-index.json` from the updated `content/*.html`** and redeploy. This fixes the 670 duplicate titles, 671 empty descriptions, and the SI/HTML title mismatches. The local HTML already has 690/704 unique titles.');
md.push('2. **Fix the 15 broken meta tags** (page01–17 except page04/page08). The local files already contain correct `<meta name="description">` tags; the live build is stale.');
md.push('3. **Fix the schema URL template**: remove the double `https://`, replace the old `49ac77ed` host with the canonical host, and fix the `knnx-demand` typo on page10.');
md.push('4. **Remove or noindex the 11 homepage copies** and delete the 8 stray test files (`dummy_check.html`, `live_*.html`, `page500/501…html.html`). They are not in the SI and not linked.');
md.push('5. **Add a real XML sitemap and robots.txt** (currently both return the homepage), plus canonical/OG URLs on all pages.');
md.push('6. **Add an H1 to search.html**; decide whether about/glossary/search should be noindex if they are utility pages.');
md.push('');
md.push('## Artifacts');
md.push('');
md.push('- Per-page CSV: `_live_audit_report_5cd66aa1.csv` (704 rows + header).');
md.push('- Raw JSON: `_live_audit_full_5cd66aa1.json`.');
md.push('');

fs.writeFileSync('_seo_audit_5cd66aa1.md', md.join('\n'));
console.log('wrote _seo_audit_5cd66aa1.md', md.length, 'lines');
console.log('siIssue', siIssue.length, 'nonSi', nonSiSorted.length, 'titleDups', titleDups.length, 'dupPages', titleDups.reduce((n, [, v]) => n + v.length, 0));
console.log('ldDist', ldDist);
console.log('badUrlPages', badUrlPages.length);
console.log('siDescEmpty', siDescEmpty, 'siTitleMismatchLocal', siTitleMismatchLocal);
console.log('localTitleDups', localTitleDups, 'localH1Dups', localH1Dups);