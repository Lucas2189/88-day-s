// node render.cjs <scene.js> <work_dir> [workers=4] [times=comma list → stills only]
// scene.js defines DUR and frame(t) → SVG string. Frames: work_dir/f_00000.jpg ; checks text against the safe area.
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const [scene, work, nw = '4', times] = process.argv.slice(2), kit = __dirname, root = path.resolve(kit, '../../..');
  const www = path.join(work, 'www'); fs.mkdirSync(www, { recursive: true });
  fs.cpSync(path.join(root, 'brand/fonts'), path.join(www, 'fonts'), { recursive: true });
  for (const f of ['kit.js', 'page.html']) fs.copyFileSync(path.join(kit, f), path.join(www, f));
  fs.copyFileSync(scene, path.join(www, 'scene.js'));
  fs.copyFileSync(path.join(root, 'brand/logos/eazy88_app-icon_994px_from-website_2026-11-07.png'), path.join(www, 'icon.png'));
  if (fs.existsSync(path.join(work, 'cues.js'))) fs.appendFileSync(path.join(www, 'kit.js'), '\n' + fs.readFileSync(path.join(work, 'cues.js')));
  const worker = async (pick) => {
    const br = await chromium.launch(), pg = await br.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
    const errs = []; pg.on('pageerror', e => errs.push(String(e)));
    await pg.goto('file://' + path.join(www, 'page.html'));
    await pg.evaluate(async () => { await Promise.all([document.fonts.load("40px Anton"), document.fonts.load("800 40px Jakarta"), document.fonts.load("600 40px Jakarta"), document.fonts.load("700 40px Jakarta")]); const i = new Image(); i.src = 'icon.png'; await i.decode(); });
    if (errs.length) throw new Error(errs.join('\n'));
    const DUR = await pg.evaluate(() => DUR), n = Math.round(DUR * 30), list = pick(n), bad = [];
    for (const [i, t, name] of list) {
      const v = await pg.evaluate(t => { document.getElementById('s').innerHTML = frame(t); return [...document.querySelectorAll('text.chk')].filter(e => { let p = e, op = 1; while (p && p.getAttribute) { const o = p.getAttribute('opacity'); if (o !== null) op *= +o; p = p.parentNode; } return op > .5 && e.textContent.trim(); }).map(e => [e.textContent, e.getBoundingClientRect()]).filter(([s, r]) => r.left < 74 || r.right > 950 || r.top < 200 || r.bottom > 1410).map(([s, r]) => [s, Math.round(r.left), Math.round(r.right), Math.round(r.top), Math.round(r.bottom)]); }, t);
      if (v.length) bad.push([t.toFixed(2), v]);
      await pg.screenshot({ path: path.join(work, name), type: 'jpeg', quality: 95 });
    }
    await br.close(); return bad;
  };
  const N = +nw; let res;
  if (times) res = [await worker(() => times.split(',').map((x, i) => [i, +x, `s_${(+x).toFixed(2)}.jpg`]))];
  else res = await Promise.all([...Array(N).keys()].map(k => worker(n => { const a = []; for (let i = k; i < n; i += N) a.push([i, i / 30, `f_${String(i).padStart(5, '0')}.jpg`]); return a; })));
  const bad = res.flat(); const seen = {}; for (const [t, v] of bad) for (const x of v) (seen[x[0]] ??= [t, ...x.slice(1)]);
  fs.writeFileSync(path.join(work, 'safe.json'), JSON.stringify(seen)); console.log('text outside safe area:', JSON.stringify(seen));
})().catch(e => { console.error(e); process.exit(1); });
