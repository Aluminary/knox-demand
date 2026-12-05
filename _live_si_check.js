const https = require('https');
const fs = require('fs');
const path = require('path');

function getJson(url) {
  return new Promise((resolve, reject) => {
    https.get(url, { headers: { 'User-Agent': 'Mozilla/5.0' } }, res => {
      let data = '';
      res.on('data', c => data += c);
      res.on('end', () => {
        try { resolve({ status: res.statusCode, data: JSON.parse(data) }); }
        catch (e) { resolve({ status: res.statusCode, data: null, raw: data.slice(0, 200) }); }
      });
    }).on('error', reject);
  });
}

const base = 'https://5cd66aa1.knox-demand.pages.dev';
getJson(base + '/search-index.json').then(r => {
  console.log('live SI status', r.status);
  const live = r.data && (r.data.pages || r.data);
  console.log('live pages', live && live.length);
  if (live) {
    const slugs = live.map(p => p.slug);
    console.log('first', live[0].slug);
    console.log('last', live[live.length - 1].slug);
    console.log('unique', new Set(slugs).size);
    fs.writeFileSync('_live_si_1204.json', JSON.stringify(r.data, null, 0));
  }
  const localPath = 'content/search-index.json';
  if (fs.existsSync(localPath)) {
    const local = JSON.parse(fs.readFileSync(localPath, 'utf8'));
    const ls = (local.pages || local).map(p => p.slug);
    console.log('local SI pages', ls.length);
    const lsSet = new Set(ls);
    if (live) {
      const missing = live.map(p => p.slug).filter(s => !lsSet.has(s));
      const extra = ls.filter(s => !new Set(live.map(p => p.slug)).has(s));
      console.log('in live not local SI:', missing.length, missing.slice(0, 20));
      console.log('in local SI not live:', extra.length, extra.slice(0, 20));
    }
  }
  const dir = fs.readdirSync('content');
  const html = dir.filter(f => f.endsWith('.html') && !f.startsWith('.'));
  console.log('html files in content:', html.length);
  if (live) {
    const liveSet = new Set(live.map(p => p.slug));
    const missingPages = html.filter(f => !liveSet.has(f));
    console.log('html not in live SI:', missingPages.length, missingPages.slice(0, 30));
  }
}).catch(e => { console.error('ERR', e.message); process.exit(1); });