const fs = require('fs');
const path = require('path');
const dir = 'content';
const files = fs.readdirSync(dir).filter(f => f.endsWith('.html') && !f.startsWith('.'));
function tag(html, re) { const m = html.match(re); return m ? m[1].replace(/\s+/g, ' ').trim() : ''; }
const rows = [];
for (const f of files) {
  const html = fs.readFileSync(path.join(dir, f), 'utf8');
  rows.push({ file: f, title: tag(html, /<title[^>]*>([\s\S]*?)<\/title>/i), h1: tag(html, /<h1[^>]*>([\s\S]*?)<\/h1>/i), meta: tag(html, /<meta[^>]*name=["']description["'][^>]*content=["']([^"']*)["']/i) });
}
function dupStats(key) {
  const map = {};
  for (const x of rows) { const k = x[key].trim().toLowerCase(); if (k) (map[k] = map[k] || []).push(x.file); }
  const dups = Object.entries(map).filter(([, v]) => v.length > 1);
  return { total: rows.length, unique: Object.values(map).filter(v => v.length === 1).length, dupGroups: dups.length, dupPages: dups.reduce((n, [, v]) => n + v.length, 0), top: dups.sort((a, b) => b[1].length - a[1].length).slice(0, 5) };
}
console.log('local html files', rows.length);
console.log('titles:', dupStats('title'));
console.log('h1s:', dupStats('h1'));
console.log('\npage100-110 titles/h1s:');
for (const x of rows.filter(x => /^page1(0[0-9]|10)_/.test(x.file)).slice(0, 15)) console.log(x.file, '|', x.title, '|', x.h1);