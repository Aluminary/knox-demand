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
        if (next.startsWith('/')) next = new URL(next, url).href;
        else if (!next.startsWith('http')) next = new URL(next, url).href;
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
  const metaM = html.match(/<meta[^>]*name=["']description["'][^>]*content=["']([^"']*)["']/i)
             || html.match(/<meta[^>]*content=["']([^"']*)["'][^>]*name=["']description["']/i);
  const h1M = html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i);
  const ldBlocks = [];
  const re = /<script[^>]*type=["']application\/ld\+json["'][^>]*>([\s\S]*?)<\/script>/gi;
  let m;
  while ((m = re.exec(html)) !== null) {
    const raw = m[1].trim();
    let types = [], ok = true, obj = null;
    try { obj = JSON.parse(raw); }
    catch (e) { ok = false; }
    if (ok) {
      const arr = Array.isArray(obj) ? obj : [obj];
      for (const o of arr) {
        if (o && o['@type']) types = types.concat(Array.isArray(o['@type']) ? o['@type'] : [o['@type']]);
        else if (o && o['@graph']) types = types.concat(o['@graph'].map(g => g['@type']).filter(Boolean));
      }
    }
    ldBlocks.push({ ok, types, len: raw.length, obj });
  }
  // broken description tags: name="description" not preceded by <meta
  const attrRe = /name=["']description["']/gi;
  let broken = 0; let mm;
  while ((mm = attrRe.exec(html)) !== null) {
    const before = html.slice(Math.max(0, mm.index - 30), mm.index);
    if (!/<meta\s*$/i.test(before)) broken++;
  }
  return {
    title: titleM ? stripTags(titleM[1]) : '',
    meta: metaM ? stripTags(metaM[1]) : '',
    h1: h1M ? stripTags(h1M[1]) : '',
    h1Count: (html.match(/<h1/gi) || []).length,
    ldCount: ldBlocks.length,
    ldOk: ldBlocks.every(b => b.ok),
    ldTypes: ldBlocks.flatMap(b => b.types),
    ldValidCount: ldBlocks.filter(b => b.ok).length,
    brokenMeta: broken,
    metaTagExists: !!metaM,
    ldBlocks
  };
}

(async () => {
  const si = JSON.parse(fs.readFileSync(path.join(__dirname, 'content/search-index.json'), 'utf8'));
  const pages = (si.pages || si).map(p => ({ slug: p.slug, title: p.title, description: p.description }));
  const extras = ['about.html', 'glossary.html', 'search.html', 'page08-electrical.html'];
  const junk = ['dummy_check.html', 'live_home.html', 'live_p01.html', 'live_p03.html', 'live_p19.html', 'live_page01.html', 'page500-story-home-journey.html.html', 'page501-story-home-fixes-planting.html.html'];
  const all = [];
  for (const p of pages) all.push({ slug: p.slug, title: p.title, description: p.description, category: 'si' });
  for (const e of extras) all.push({ slug: e, title: '', description: '', category: 'extra' });
  for (const j of junk) all.push({ slug: j, title: '', description: '', category: 'junk' });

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
        category: item.category,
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
        brokenMeta: meta ? meta.brokenMeta : 0,
        metaTagExists: meta ? meta.metaTagExists : false,
        ldBlocks: meta ? meta.ldBlocks : []
      });
      if (results.length % 100 === 0) console.error('progress', results.length);
    }
  }
  await Promise.all(Array.from({ length: CONCURRENCY }, worker));

  fs.writeFileSync('_live_audit_full_5cd66aa1.json', JSON.stringify(results, null, 1));
  const statusCounts = {};
  for (const r of results) statusCounts[r.status] = (statusCounts[r.status] || 0) + 1;
  console.log('total', results.length, 'status', statusCounts);
  console.log('brokenMeta', results.filter(x => x.brokenMeta > 0).map(x => x.slug));
  console.log('no metaTag', results.filter(x => !x.metaTagExists).map(x => x.slug));
  console.log('no h1', results.filter(x => !x.h1).map(x => x.slug));
  console.log('ld 0', results.filter(x => x.ldCount === 0).map(x => x.slug));
  console.log('ld invalid', results.filter(x => !x.ldOk).map(x => x.slug));
})();