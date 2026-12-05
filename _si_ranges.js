const fs = require('fs');
const si = JSON.parse(fs.readFileSync('content/search-index.json', 'utf8'));
const pages = si.pages || si;
const slugs = pages.map(p => p.slug);
console.log('SI pages', slugs.length);
const nums = {};
for (const s of slugs) {
  const m = s.match(/^page(\d+)/);
  if (m) { const n = parseInt(m[1], 10); nums[n] = (nums[n] || 0) + 1; }
}
const keys = Object.keys(nums).map(Number).sort((a, b) => a - b);
console.log('numeric page prefixes count:', keys.length, 'min', keys[0], 'max', keys[keys.length - 1]);
console.log('last 30 prefixes:', keys.slice(-30).join(','));
console.log('page100 entries:', (nums[100] || 0), 'page500:', (nums[500] || 0), 'page501:', (nums[501] || 0));

const dir = fs.readdirSync('content');
const html = dir.filter(f => f.endsWith('.html') && !f.startsWith('.'));
console.log('\ncontent html', html.length);
const siSet = new Set(slugs);
const notSi = html.filter(f => !siSet.has(f));
console.log('not in SI:', notSi.length, notSi);
const siNotHtml = slugs.filter(s => !html.includes(s));
console.log('in SI not content html:', siNotHtml.length, siNotHtml.slice(0, 20));

// sample page100
console.log('\npage100 in SI?', slugs.includes('page100_appliances-appliance-repairs-near-me.html'));
console.log('first 5 slugs', slugs.slice(0, 5));
console.log('last 5 slugs', slugs.slice(-5));