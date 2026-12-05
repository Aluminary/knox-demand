const fs = require('fs');
const path = require('path');
const files = ['page01-afford.html','page02-preapproval.html','page03-leaky-faucet.html','page04-hvac-filter.html','page05-unclog-sink.html','page06-electrical.html','page07-toilet.html','page08-electrical.html','page09-hvac-system.html','page10-roof-gut.html','page11-lawn.html','page12-pests.html','page13-safety.html','page14-paint.html','page15-checklist.html','page16-pipe.html','page17-bathroom-sink.html','page18-winterize.html','page19-bed-bug-bites.html','page19-garden-bed.html','page20-toddler-bed.html','page21-mattress.html'];
for (const f of files) {
  const p = path.join('content', f);
  if (!fs.existsSync(p)) { console.log('MISSING', f); continue; }
  const html = fs.readFileSync(p, 'utf8');
  const valid = /<meta[^>]*name=["']description["'][^>]*>/i.test(html);
  const occ = (html.match(/name=["']description["']/gi) || []).length;
  const broken = occ > 0 && !valid;
  const h1 = (html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i) || [])[1] ? 'yes' : 'no';
  const ld = (html.match(/application\/ld\+json/gi) || []).length;
  console.log((broken ? 'BROKEN' : valid ? 'OK    ' : 'NONE  '), occ, f, 'h1=' + h1, 'ld=' + ld);
}