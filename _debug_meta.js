const https = require('https');
const url = 'https://5cd66aa1.knox-demand.pages.dev/page01-afford.html';
https.get(url, { headers: { 'User-Agent': 'Mozilla/5.0 (compatible; SEOAudit/1.0)' } }, res => {
  let data = '';
  res.on('data', c => data += c);
  res.on('end', () => {
    console.log('status', res.statusCode, 'len', data.length);
    console.log('--- first 1200 ---');
    console.log(data.slice(0, 1200));
    const m = data.match(/<meta[^>]+name=["']description["'][^>]*content=["']([^"']*)["']/i);
    console.log('meta match:', m ? m[1].slice(0, 200) : null);
    const m2 = data.match(/<meta[^>]*name=["']description["'][^>]*>/i);
    console.log('tag:', m2 && m2[0]);
    const idx = data.indexOf('name="description"');
    console.log('idx', idx, 'around:', JSON.stringify(data.slice(Math.max(0, idx - 80), idx + 300)));
  });
}).on('error', e => console.error('ERR', e.message));