const fs = require('fs');
const path = require('path');
const dir = 'content';
const files = fs.readdirSync(dir).filter(f => /^page\d{2,3}_.*\.html$/.test(f)).sort();
console.log('content page files', files.length);
for (const f of files.slice(0, 30)) {
  const html = fs.readFileSync(path.join(dir, f), 'utf8');
  const title = (html.match(/<title[^>]*>([\s\S]*?)<\/title>/i) || [])[1] || '';
  const metaTag = html.match(/<meta[^>]+name=["']description["'][^>]*>/i);
  const broken = html.includes('name="description"') && !metaTag;
  const ldCount = (html.match(/application\/ld\+json/gi) || []).length;
  const h1 = (html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i) || [])[1] || '';
  console.log(f, '| title:', title.slice(0, 60), '| meta:', metaTag ? 'OK' : (broken ? 'BROKEN' : 'NONE'), '| ld:', ldCount, '| h1:', h1.slice(0, 50));
}