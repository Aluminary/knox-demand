const fs = require('fs');
const r = JSON.parse(fs.readFileSync('_live_audit_full_5cd66aa1.json', 'utf8'));

function show(slug) {
  const x = r.find(p => p.slug === slug);
  console.log('\n=====', slug, 'status', x.status, 'title:', x.title);
  console.log('meta:', x.meta ? x.meta.slice(0, 160) : '(none)', '| brokenMeta:', x.brokenMeta, '| h1:', x.h1);
  console.log('ldCount', x.ldCount, 'types', x.ldTypes.join('/'), 'ldOk', x.ldOk);
  for (const b of x.ldBlocks) {
    console.log('--- block', b.len, 'bytes, types', b.types.join('/'));
    if (b.obj) {
      const o = b.obj;
      console.log(JSON.stringify({
        '@type': o['@type'],
        headline: o.headline,
        description: o.description,
        url: o.url,
        '@id': o['@id'],
        mainEntityCount: o.mainEntity ? (Array.isArray(o.mainEntity) ? o.mainEntity.length : 'object') : undefined,
        publisher: o.publisher && o.publisher.name,
        author: o.author && o.author.name
      }, null, 1));
    }
  }
}

['index.html', 'page01-afford.html', 'page04-hvac-filter.html', 'page19-bed-bug-bites.html', 'page100_appliances-appliance-repairs-near-me.html', 'about.html', 'glossary.html', 'page08-electrical.html', 'search.html'].forEach(show);

// schema URL sanity
const badUrls = [];
for (const x of r) {
  for (const b of x.ldBlocks) {
    const s = JSON.stringify(b.obj || {});
    const matches = s.match(/https:\/\/https:\/\//g) || [];
    if (matches.length) badUrls.push([x.slug, matches.length]);
  }
}
console.log('\npages with double https:// in JSON-LD:', badUrls.length, badUrls.slice(0, 10));

// distribution by ld types
const dist = {};
for (const x of r) { const k = x.ldTypes.join('+') || 'NONE'; dist[k] = (dist[k] || 0) + 1; }
console.log('\nLD distribution:', dist);

// categories
const cat = {};
for (const x of r) cat[x.category] = (cat[x.category] || 0) + 1;
console.log('categories:', cat);

// junk pages detail
console.log('\n=== JUNK/EXTRA PAGES ===');
for (const x of r.filter(p => p.category !== 'si')) {
  console.log(x.category, x.slug, x.status, 'title=', JSON.stringify(x.title), 'h1=', JSON.stringify(x.h1), 'ld=', x.ldTypes.join('/'), 'meta?', !!x.meta);
}