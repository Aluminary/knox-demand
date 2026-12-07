const d = require('/tmp/si_live.json');
const q = 'faucet';
try {
  const matches = d.pages.map(p => {
    const score = (p.keywords || []).filter(k => k.includes(q)).length;
    const bodyScore = (p.body_keywords || []).filter(k => k.includes(q)).length;
    const titleScore = p.title.toLowerCase().includes(q) ? 5 : 0;
    const descScore = p.description.toLowerCase().includes(q) ? 2 : 0;
    return { ...p, score: (titleScore * 10) + (descScore * 5) + (score * 2) + bodyScore };
  }).filter(x => x.score > 0).sort((a, b) => b.score - a.score).slice(0, 12);
  console.log('OK matches', matches.length);
} catch (e) {
  console.log('THREW:', e.message);
}
