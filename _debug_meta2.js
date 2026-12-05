const https = require('https');
function get(url, depth) {
  if (depth > 5) return;
  https.get(url, { headers: { 'User-Agent': 'Mozilla/5.0 (compatible; SEOAudit/1.0)' } }, res => {
    res.resume();
    if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
      let next = res.headers.location;
      if (next.startsWith('/')) next = new URL(next, url).href;
      return get(next, depth + 1);
    }
    let data = '';
    res.on('data', c => data += c);
    res.on('end', () => {
      const idx = data.indexOf('name="description"');
      console.log('len', data.length, 'idx', idx);
      console.log('RAW BEFORE:', JSON.stringify(data.slice(Math.max(0, idx - 120), idx)));
      console.log('RAW AFTER:', JSON.stringify(data.slice(idx, idx + 400)));
      console.log('count <meta:', (data.match(/<meta/gi) || []).length);
      console.log('count name="description":', (data.match(/name="description"/g) || []).length);
      console.log('title count:', (data.match(/<title/gi) || []).length);
    });
  }).on('error', e => console.error('ERR', e.message));
}
get('https://5cd66aa1.knox-demand.pages.dev/page01-afford.html', 0);