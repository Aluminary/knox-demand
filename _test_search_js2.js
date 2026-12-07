const d = require('/tmp/si_live.json');
const pages = d.pages;
console.log('count', pages.length);
for (const i of [0, 1, 20, 21, 22, 691]) {
  const p = pages[i];
  console.log('\nentry', i, 'keys', Object.keys(p));
  console.log('  keywords type:', Array.isArray(p.keywords) ? 'array' : typeof p.keywords, JSON.stringify(p.keywords).slice(0, 120));
  console.log('  body_keywords type:', Array.isArray(p.body_keywords) ? 'array' : typeof p.body_keywords, JSON.stringify(p.body_keywords).slice(0, 120));
  console.log('  description type:', typeof p.description, 'id:', p.id);
}
const q = 'faucet';
try {
  const matches = pages.map(p => {
    const score = (p.keywords || []).filter(k => k.includes(q)).length;
    const bodyScore = (p.body_keywords || []).filter(k => k.includes(q)).length;
    const titleScore = p.title.toLowerCase().includes(q) ? 5 : 0;
    const descScore = p.description.toLowerCase().includes(q) ? 2 : 0;
    return { ...p, score: (titleScore * 10) + (descScore * 5) + (score * 2) + bodyScore };
  }).filter(x => x.score > 0).sort((a, b) => b.score - a.score).slice(0, 12);
  console.log('\nOK matches', matches.length);
} catch (e) {
  console.log('\nTHREW:', e.message);
  // find first index that throws
  for (let i = 0; i < pages.length; i++) {
    try {
      const p = pages[i];
      (p.keywords || []).filter(k => k.includes(q));
      (p.body_keywords || []).filter(k => k.includes(q));
      p.description.toLowerCase();
    } catch (e2) {
      console.log('first throw at index', i, 'slug', pages[i].slug, ':', e2.message);
      break;
    }
  }
}
