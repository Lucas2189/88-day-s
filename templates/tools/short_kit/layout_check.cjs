// node layout_check.cjs <work_dir> [step=0.25] — run after render.cjs (uses work_dir/www).
// Samples the scene and reports (issues shorter than 0.45 s are transitions and are skipped): text partly hidden by another shape (fully hidden = clipped on purpose), two texts on top of each other, text that is too small.
const { chromium } = require('playwright'), path = require('path');
(async () => {
  const [work, step = '0.25'] = process.argv.slice(2), br = await chromium.launch();
  const scan = async (k, n) => {
    const pg = await br.newPage({ viewport: { width: 1080, height: 1920 } });
    await pg.goto('file://' + path.join(path.resolve(work), 'www/page.html'));
    await pg.evaluate(async () => { await Promise.all([document.fonts.load('40px Anton'), document.fonts.load('800 40px Jakarta'), document.fonts.load('600 40px Jakarta')]); });
    const out = await pg.evaluate(([k, n, step]) => {
      const res = [];
      for (let i = k; i * step < DUR; i += n) {
        const t = Math.max(.03, i * step); document.getElementById('s').innerHTML = frame(t);
        const tx = [...document.querySelectorAll('text')].map(e => {
          let op = 1; for (let p = e; p && p.getAttribute; p = p.parentNode) { const o = p.getAttribute('opacity'); if (o !== null) op *= +o; }
          const m = e.getScreenCTM(), sc = Math.hypot(m.a, m.b), sz = +e.getAttribute('font-size') * sc, b = e.getBoundingClientRect(), s = e.textContent.trim();
          const cap = sz * .72, cy = m.b * +e.getAttribute('x') + m.d * +e.getAttribute('y') + m.f; // baseline on screen
          return { e, s, op, sz, chk: e.classList.contains('chk'), x0: b.left, x1: b.right, y0: cy - cap, y1: cy, tilt: Math.abs(Math.atan2(m.b, m.a)) };
        }).filter(o => o.s && o.op > .9 && o.sz > 4 && o.x1 > 0 && o.x0 < 1080);
        for (const o of tx.filter(o => o.chk)) {
          if (o.sz < 27.5 && !/^Illustration$|^Example$|^EAZY88 ·/.test(o.s)) res.push([t, 'small', o.s, Math.round(o.sz)]);
          let hid = 0, N = 0; const col = new Set();
          for (const v of [.12, .5, .88]) for (let a = 1; a < 16; a++) { const x = o.x0 + (o.x1 - o.x0) * a / 16, y = o.y0 + (o.y1 - o.y0) * v; if (x < 0 || x > 1079 || y < 0 || y > 1919) continue; N++; const h = document.elementFromPoint(x, y); if (h && !o.e.contains(h) && !h.closest('text')) { hid++; col.add(h.tagName); } }
          if (o.tilt < .3 && hid > 0 && hid < N) res.push([t, 'hidden', o.s, Math.round(100 * hid / N) + '% ' + [...col].join('|')]);
        }
        for (let a = 0; a < tx.length; a++) for (let b = a + 1; b < tx.length; b++) { const A = tx[a], B = tx[b]; if (!A.chk || !B.chk) continue; const w = Math.min(A.x1, B.x1) - Math.max(A.x0, B.x0), h = Math.min(A.y1, B.y1) - Math.max(A.y0, B.y0); if (w > 6 && h > 4) res.push([t, 'overlap', A.s + ' ✕ ' + B.s, `${Math.round(w)}x${Math.round(h)}`]); }
      }
      return res;
    }, [k, n, +step]);
    return out;
  };
  const all = (await Promise.all([0, 1, 2].map(k => scan(k, 3)))).flat().sort((a, b) => a[0] - b[0]), g = {};
  for (const [t, kind, s, d] of all) { const key = kind + ' | ' + s; (g[key] ??= { n: 0, from: t, worst: d }).n++; g[key].to = t; }
  await br.close();
  const rows = Object.entries(g).filter(([k, v]) => k.startsWith('small') || v.to - v.from > .45).map(([k, v]) => `${k} — ${v.from.toFixed(2)}–${v.to.toFixed(2)} s (${v.worst})`);
  console.log(rows.length ? rows.join('\n') : 'layout OK');
})().catch(e => { console.error(e); process.exit(1); });
