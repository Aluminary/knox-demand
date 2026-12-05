const https = require('https');
function get(url, depth) {
  if (depth > 5) { console.log('too many redirects'); return; }
  https.get(url, { headers: { 'User-Agent': 'Mozilla/5.0 (compatible; SEOAudit/1.0)' } }, res => {
    console.log('hop', depth, res.statusCode, url, '->', res.headers.location);
    res.resume();
    if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
      let next = res.headers.location;
      if (next.startsWith('/')) next = new URL(next, url).href;
      get(next, depth + 1);
    } else if (res.statusCode === 200) {
      let data = '';
      res.on('data', c => data += c);
      res.on('end', () => {
        console.log('final len', data.length);
        console.log(data.slice(0, 900));
        const m = data.match(/<meta[^>]+name=["']description["'][^>]*content=["']([^"']*)["']/i);
        console.log('meta match:', m ? m[1].slice(0, 200) : null);
        const m2 = data.match(/<meta[^>]*name=["']description["'][^>]*>/i);
        console.log('tag:', m2 && m2[0]);
      });
    }
  }).on('error', e => console.error('ERR', e.message));
}
get('https://5cd66aa1.knox-demand.pages.dev/page01-afford.html', 0);