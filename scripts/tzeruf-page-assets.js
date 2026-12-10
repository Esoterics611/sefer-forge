// The pictures of the site's page "The wisdom of the Name" (site/tzeruf.html, he/tzeruf.html),
// taken from the course's own app (discourses/009-chochmat-hatzeruf/app), so each shows exactly
// what the app computes and draws.  node scripts/tzeruf-page-assets.js
// Writes site/assets/tzeruf/<station>.png and the recording rec/*.webm; then, by hand:
//   PNG to WebP at 1100 px wide (the reckonings cropped to their first 1500 px);
//   ffmpeg -ss 3.5 -i rec/*.webm -t 21.5 -vf crop=852:574:377:147 -c:v libx264 -pix_fmt yuv420p -crf 26 -an -movflags +faststart body.mp4
//   and the poster body.jpg from second 17.  Arguments: only these stations.
const { chromium } = require('playwright');
const path = require('path');
const APP = 'file://' + path.resolve(__dirname, '../discourses/009-chochmat-hatzeruf/app/');
const OUT = path.resolve(__dirname, '../site/assets/tzeruf');
const STATIONS = ['twelve', 'weave', 'f54', 'grid', 'ten', 'seals', 'body', 'circles', 'reckon'];
// The stations that build their figure step by step are given time to finish.
const WAIT = { weave: 3000, body: 20000 };
// The weave is shown at its 27th name, ירת, a third of the table built.
const SET = { weave: ['#weave-k', 27] };
const ONLY = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1400, height: 1000 }, deviceScaleFactor: 2 });
  await p.goto(APP + '/index.html'); await p.waitForTimeout(1500);
  const tabs = await p.$$('#tabs button, #tabs a');
  const ids = await p.$$eval('section.station', s => s.map(x => x.id.replace(/^s-/, '')));
  for (const id of STATIONS) {
    if (ONLY.length && !ONLY.includes(id)) continue;
    const i = ids.indexOf(id); if (i < 0) { console.log('missing', id); continue; }
    await tabs[i].click(); await p.waitForTimeout(1500);
    if (SET[id]) await p.$eval(SET[id][0], (e, v) => { e.value = v; e.dispatchEvent(new Event('input')); }, SET[id][1]);
    await p.waitForTimeout(WAIT[id] || 6000);
    const fig = await p.$(`#s-${id} .fig`);
    await fig.screenshot({ path: `${OUT}/${id}.png` });
    console.log('wrote', id);
  }
  await p.close();
  if (ONLY.length) { await b.close(); return; }
  // The recitation on the body: the first circle, each letter on its point (1.183-1.195).
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 },
    recordVideo: { dir: OUT + '/rec', size: { width: 1280, height: 900 } } });
  const q = await ctx.newPage();
  await q.goto(APP + '/hazkara.html'); await q.waitForTimeout(1500);
  await q.$eval('#pace', e => { e.value = 2; e.dispatchEvent(new Event('input')); });
  await q.click('.rg[data-r="0"] path'); await q.waitForTimeout(500);
  const t = await q.textContent('#play'); if (!/עצור/.test(t)) await q.click('#play');
  await q.waitForTimeout(26000);
  await ctx.close(); await b.close();
})();
