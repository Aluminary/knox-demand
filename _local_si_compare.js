const fs = require('fs');
const path = require('path');
const si = JSON.parse(fs.readFileSync('content/search-index.json', 'utf8'));
const pages = si.pages || si;
const bySlug = new Map(pages.map(p => [p.slug, p]));

function titleOf(html) {
  const m = html.match(/<title[^>]*>([\s\S]*?)<\/title>/i);
  return m ? m[1].replace(/\s+/g, ' ').trim() : '';
}
function metaOf(html) {
  const m = html.match(/<meta[^>]*name=["']description["'][^>]*content=["']([^"']*)["']/i);
  return m ? m[1].replace(/\s+/g, ' ').trim() : '';
}

const samples = ['page01-afford.html', 'page04-hvac-filter.html', 'page19-bed-bug-bites.html', 'page100_appliances-appliance-repairs-near-me.html', 'page134_appliances-appliance-repair.html', 'page23_hvac-furnace-repair.html'];
console.log('=== local HTML vs local SI ===');
for (const s of samples) {
  const p = path.join('content', s);
  if (!fs.existsSync(p)) { console.log(s, 'local html MISSING'); continue; }
  const html = fs.readFileSync(p, 'utf8');
  const siEntry = bySlug.get(s);
  console.log('\n' + s);
  console.log(' html title:', titleOf(html));
  console.log(' si title  :', siEntry ? siEntry.title : '(not in SI)');
  console.log(' html meta :', metaOf(html).slice(0, 100));
  console.log(' si desc   :', siEntry ? (siEntry.description || '').slice(0, 100) : '(not in SI)');
}

console.log('\n=== count local SI titles that are generic ===');
const generic = pages.filter(p => / — Knox Demand Guide$/i.test(p.title || '') || /^\d+ \w+ \w+.*\| Knox Demand$/i.test(p.title || ''));
console.log('generic-looking SI titles:', generic.length, 'of', pages.length);
console.log(generic.slice(0, 10).map(p => p.slug + ' => ' + p.title).join('\n'));

console.log('\n=== local SI slug count ===', pages.length);
console.log('local SI last 5:', pages.slice(-5).map(p => p.slug));