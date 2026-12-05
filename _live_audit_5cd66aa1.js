const https = require('https');
const http = require('http');
const fs = require('fs');
const path = require('path');

const BASE = 'https://5cd66aa1.knox-demand.pages.dev';
const CONCURRENCY = 12;

function fetchHtml(url) {
  return new Promise((resolve) => {
    const lib = url.startsWith('https') ? https : http;
    let done = false;
    const req = lib.get(url, { headers: { 'User-Agent': 'Mozilla/5.0 (compatible; SEOAudit/1.0)' } }, (res) => {
      const code = res.statusCode || 0;
      if (code >= 300 && code < 400 && res.headers.location && !done) {
        res.resume();
        let next = res.headers.location;
        if (next.startsWith('/')) next = url.replace(/\/[^/]*$/, '/') + next.replace(/^\//, '');
        else if (!next.startsWith('http')) next = url.replace(/[^/]*$/, '') + next;
        return resolve(fetchHtml(next));
      }
      let data = '';
      res.on('data', c => data += c);
      res.on('end', () => { done = true; resolve({ url, status: code, html: data }); });
    });
    req.on('error', e => { if (!done) { done = true; resolve({ url, status: 0, html: '', error: e.message }); } });
    req.setTimeout(20000, () => { if (!done) { done = true; req.destroy(); resolve({ url, status: 0, html: '', error: 'timeout' }); } });
  });
}

function stripTags(s) {
  return (s || '').replace(/<[^>]*>/g, ' ').replace(/\s+/g, ' ').trim();
}

function extract(html) {
  const titleM = html.match(/<title[^>]*>([\s\S]*?)<\/title>/i);
  const metaM = html.match(/<meta[^>]+name=["']description["'][^>]*content=["']([^"']*)["']/i)
             || html.match(/<meta[^>]+content=["']([^"']*)["'][^>]*name=["']description["']/i);
  const h1M = html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i);
  const ldBlocks = [];
  const re = /<script[^>]*type=["']application\/ld\+json["'][^>]*>([\s\S]*?)<\/script>/gi;
  let m;
  while ((m = re.exec(html)) !== null) {
    const raw = m[1].trim();
    let types = [];
    let ok = true;
    try {
      const obj = JSON.parse(raw);
      const arr = Array.isArray(obj) ? obj : [obj];
      for (const o of arr) {
        if (o && o['@type']) types = types.concat(Array.isArray(o['@type']) ? o['@type'] : [o['@type']]);
        else if (o && o['@graph']) types = types.concat(o['@graph'].map(g => g['@type']).filter(Boolean));
      }
    } catch (e) { ok = false; }
    ldBlocks.push({ ok, types, len: raw.length });
  }
  return {
    title: titleM ? stripTags(titleM[1]) : '',
    meta: metaM ? stripTags(metaM[1]) : '',
    h1: h1M ? stripTags(h1M[1]) : '',
    h1Count: (html.match(/<h1/gi) || []).length,
    ldCount: ldBlocks.length,
    ldOk: ldBlocks.every(b => b.ok),
    ldTypes: ldBlocks.flatMap(b => b.types),
    ldValidCount: ldBlocks.filter(b => b.ok).length
  };
}

(async () => {
  const siPath = path.join(__dirname, 'content/search-index.json');
  const si = JSON.parse(fs.readFileSync(siPath, 'utf8'));
  const pages = (si.pages || si).map(p => ({ slug: p.slug, title: p.title, description: p.description }));
  const extra = ['about.html', 'glossary.html', 'search.html', 'page08-electrical.html'];
  const all = [];
  for (const e of extra) all.push({ slug: e, title: '', description: '', extra: true });
  for (const p of pages) all.push({ slug: p.slug, title: p.title, description: p.description });

  const results = [];
  let i = 0;
  async function worker() {
    while (i < all.length) {
      const item = all[i++];
      const url = BASE + '/' + item.slug;
      const r = await fetchHtml(url);
      const meta = r.html ? extract(r.html) : null;
      results.push({
        slug: item.slug,
        requested: url,
        status: r.status,
        finalUrl: r.url,
        error: r.error || '',
        title: meta ? meta.title : '',
        meta: meta ? meta.meta : '',
        h1: meta ? meta.h1 : '',
        h1Count: meta ? meta.h1Count : 0,
        ldCount: meta ? meta.ldCount : 0,
        ldOk: meta ? meta.ldOk : false,
        ldValidCount: meta ? meta.ldValidCount : 0,
        ldTypes: meta ? meta.ldTypes : [],
        siTitle: item.title || '',
        siDesc: item.description || ''
      });
      if (results.length % 100 === 0) {
        const ok = results.filter(x => x.status === 200).length;
        console.error('progress', results.length, 'ok200', ok);
      }
    }
  }
  await Promise.all(Array.from({ length: CONCURRENCY }, worker));

  fs.writeFileSync('_live_audit_5cd66aa1.json', JSON.stringify(results, null, 1));
  const statusCounts = {};
  for (const r of results) statusCounts[r.status] = (statusCounts[r.status] || 0) + 1;
  console.log('total', results.length);
  console.log('status', statusCounts);
  console.log('title empty', results.filter(r => !r.title).length);
  console.log('meta empty', results.filter(r => !r.meta).length);
  console.log('h1 empty', results.filter(r => !r.h1).length);
  console.log('h1 >1', results.filter(r => r.h1Count > 1).length);
  console.log('no ld', results.filter(r => r.ldCount === 0).length);
  console.log('ld invalid', results.filter(r => !r.ldOk).length);
  console.log('ld types', [...new Set(results.flatMap(r => r.ldTypes))].join(', '));
  console.log('non200', results.filter(r => r.status !== 200).slice(0, 30).map(r => [r.slug, r.status, r.error]));
})();