// The 5 levels of "mate": the boss gets closer, the gauge goes red
const LV = [1.6, 3.5, 5.4, 7.3, 9.2], T_GATE = 10.4, T_CTA = 12.9, DUR = 17.2;
const CTA = ['CLOSE THE GATE.', '*TRACK THE DAY.*'];
const D = [
  { q: ['“Mate!”'], m: ['HAPPY TO SEE YOU'], bg: C.green, s: 1.1, c: C.greenL },
  { q: ['“Maaaaate.”'], m: ['YOU DID WELL'], bg: C.teal, s: 1.3, c: C.leaf },
  { q: ['“Mate?”'], m: ['WHERE WERE YOU?'], bg: C.yellow, s: 1.52, c: C.yellow },
  { q: ['“Look, mate…”'], m: ['BAD NEWS'], bg: C.sunset, s: 1.78, c: C.sunset },
  { q: [], m: [], bg: C.pdark, s: 2.75, c: C.primary },
];
function cow(x, y, s, t, i) {
  const a = sin(t * 9 + i * 2), leg = (X, k) => R(X + 16 * k * a - 13, -10 - 4 * abs(a), 26, 84, 8, C.cream, 8) + R(X + 16 * k * a - 13, 56 - 4 * abs(a), 26, 20, 5, C.ink);
  let b = leg(-104, 1) + leg(66, -1) + P(`M-150 -70 Q-196 -40 -182 ${20 + 8 * a}`, 'none', 9) + leg(-70, -1) + leg(100, 1) + R(-150, -110, 290, 130, 50, C.cream, 10) + P('M-110 -106 Q-60 -116 -46 -70 Q-70 -28 -116 -50 Q-140 -80 -110 -106Z M20 -106 Q80 -112 92 -72 Q70 -40 30 -52 Q4 -76 20 -106Z M-20 18 Q-10 -24 30 -8 Q46 8 36 18Z', C.ink) + E(-52, 22, 34, 20, C.orange, 8);
  b += G(at(168, -112 + 6 * a, 1, 6 * a), P('M-46 -34 L-86 -52 L-64 -10Z M46 -34 L86 -52 L64 -10Z', C.cream, 8) + L([[-28, -44], [-38, -74]], C.sun, 13) + L([[28, -44], [38, -74]], C.sun, 13) + R(-46, -48, 92, 116, 38, C.cream, 10) + P('M-44 -20 Q-46 -46 -10 -46 Q-4 -14 -30 0Z', C.ink) + E(-20, -8, 8, 10, C.ink, 4, '#fff') + E(20, -8, 8, 10, C.ink) + R(-42, 24, 84, 48, 24, C.orange, 9) + E(-16, 46, 6, 8, C.ink) + E(16, 46, 6, 8, C.ink));
  return G(at(x, y - 8 * abs(a), s), b);
}
function gauge(n, t) { // 5 steps, bottom = 1
  const h = 104; let s = R(856, 640, 88, 5 * h + 24, 26, C.ink); for (let i = 0; i < 5; i++) { const on = i < n; s += R(870, 652 + (4 - i) * h, 60, h - 10, 14, on ? D[i].c : '#5b5248') + T(900, 652 + (4 - i) * h + 66, String(i + 1), { size: 56, fill: on ? C.ink : '#8C7F6F', anchor: 'middle', chk: false }); }
  return G(n >= 5 ? `translate(${(5 * sin(t * 60)).toFixed(1)} 0)` : '', s);
}
const bossX = (x, y, z, o) => boss(x, y, z, o) + R(x - 230 * z, y + 408 * z, 460 * z, 1200, 0, C.sun, 10 * z) + R(x - 224 * z, y + 396 * z, 448 * z, 30 * z, 0, C.sun) + L([[x, y + 390 * z], [x, 1950]], C.ink, 8 * z);
const gate = () => [1470, 1590, 1710].map(y => R(-20, y, W + 40, 44, 8, '#C98A52', 11)).join('') + limb([[60, 1730], [1020, 1492]], '#C98A52', 34, 10) + [40, 980].map(x => R(x - 30, 1400, 74, 540, 10, '#8A5A3C', 11)).join('');
const paddock = (bg, t) => R(0, 0, W, H, 0, bg) + rays(480, 980, 1800, 16, C.cream, t * .08, .13) + R(0, 1300, W, 640, 0, 'rgba(20,17,13,.18)') + [0, 1, 2, 3, 4, 5].map(i => R(20 + i * 208, 1180, 28, 190, 6, '#8A5A3C', 8)).join('') + [1206, 1270].map(y => R(-10, y, W + 20, 22, 6, '#A9713F', 8)).join('');
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA);
  const n = LV.filter(x => t >= x).length, H1 = { size: 176, out: C.ink, ow: 24, hi: C.yellow, lh: 1.1 }; let s;
  if (!n) {
    s = paddock(C.primary, t) + bossX(470, 1040, 1.45, { t, talk: 1, mug: true, look: [0, 0], blink: blinkAt(t, 1.5) }) + gate() + header('EAZY88 · AUSSIE BOSS GUIDE');
    s += block(['THE 5 LEVELS', 'OF “MATE”'], 304, H1).svg + gauge(1 + Math.floor(t * 9) % 5, 0);
  } else {
    const L0 = D[n - 1], q = t - LV[n - 1], pv = n > 1 ? D[n - 2].s : 1.0, z = lerp(pv, L0.s, outBack(clamp(q / .26), 1.5)), last = n === 5;
    s = paddock(n > 1 ? D[n - 2].bg : C.primary, t) + `<circle cx="470" cy="980" r="${(1700 * outCubic(q / .3)).toFixed(0)}" fill="${L0.bg}"/>` + rays(470, 980, 1800, 16, C.cream, t * .08, .13);
    const shake = last && q < .5 ? 12 * sin(q * 70) * (1 - q / .5) : 0, by = last ? 1000 : 985;
    s += G(`translate(${shake.toFixed(1)} 0)`, bossX(470, by, z, { t, talk: q < .7 ? 1 : 0, mug: n <= 2, sip: n === 1 ? 0 : 0, look: [[0, 0], [0, .1], [.7 * sin(t * 5), 0], [0, .7], [0, 0]][n - 1], blink: last ? 1 : blinkAt(t, 2.3) }) + (last ? G(at(470, by, z), L([[-74, -36], [-14, -20]], C.pdark, 14) + L([[74, -36], [14, -20]], C.pdark, 14)) : gate()));
    s += header('EAZY88 · AUSSIE BOSS GUIDE', n !== 3);
    if (!last) {
      s += G(at(80, 0), chip(tw(`LEVEL ${n}`, 54) / 2 + 34, 342, `LEVEL ${n}`, { size: 54, f: 'a', fill: C.ink, padX: 34 }));
      const k = pop(q, .04, .24), sz = n === 4 ? 92 : n === 2 ? 104 : 128; s += G(at(446, 616, Math.max(.001, k)), G('translate(-446 -616)', bubble(446, 616, L0.q, 446, 696, { size: sz })));
      const f = q > .55 ? pop(q, .55, .24) : 0; if (f) { const sz2 = fit(L0.m, 128, 690), hh = L0.m.length * sz2 * 1.12 + 50, ww = Math.max(...L0.m.map(l => tw(l, sz2))) + 80; s += G(at(460, 1368 - hh / 2, f, -1.5), R(-ww / 2, -hh / 2, ww, hh, 28, C.cream, 11) + L0.m.map((l, i) => T(0, -hh / 2 + 25 + sz2 * (.96 + i * 1.12), l, { size: sz2, fill: C.ink, anchor: 'middle' })).join('')); }
    } else {
      const g = t - T_GATE;
      if (g < 0) s += G(at(510, 590, .8 + .2 * pop(q, 0, .2), 1.5 * sin(t * 30)), shout(0, 0, 'MATE.', { size: 290 }));
      else { s += block(['YOU LEFT THE', '*GATE* OPEN.'], 304, { ...H1, size: 200 }).svg; for (let i = 0; i < 4; i++) s += cow(-240 + 690 * g - i * 440, 1420 + (i % 2) * 130, 1.3, t, i); if (g > .35 && g < 2.4) s += G(at(640, 1235, pop(g, .35, .2), -5), chip(0, 0, 'MOOOO', { size: 72, f: 'a', fill: C.cream, col: C.ink, sw: 10 })); }
    }
    s += gauge(n, t);
  }
  return s + endCard(t, T_CTA, CTA);
}
