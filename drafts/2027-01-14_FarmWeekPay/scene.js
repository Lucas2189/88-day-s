// $32.18 an hour: what actually lands in your bank? (worked example on a drawn payslip, no app screen)
const A = k => VO[k][0];
const T_CTA = A('p09') - .12, DUR = Math.round((VO_END + 1.5) * 30) / 30;
const CTA = ['FIRST PAYSLIP?', 'KEEP IT. *TRACK IT.*'];
const GROSS = 1222.84, TAX = 183.43, NET = 1039.41, SUP = 146.74;
const usd = v => '$' + v.toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
const T_G = A('p02') + 1.9, T_T = A('p03') + .9, T_N = A('p04') + .1, T_S = A('p05') + 1.6;
function field(t) {
  let s = `<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.sunset}"/><stop offset=".6" stop-color="${C.sun}"/></linearGradient></defs>` + R(0, 0, W, 1450, 0, 'url(#sk)') + rays(860, 1180, 1700, 16, C.cream, t * .05, .2) + E(860, 1180, 180, 180, C.cream);
  s += P('M0 1330 Q250 1270 520 1320 T1080 1300 L1080 1500 L0 1500Z', '#C96A3B') + R(0, 1390, W, 600, 0, C.greenD); for (let i = -7; i <= 7; i++) s += P(`M${540 + i * 40} 1390 L${540 + i * 40 + 18} 1390 L${540 + i * 210 + 90} 1920 L${540 + i * 210 - 20} 1920Z`, C.green);
  return s;
}
function piggy(x, y, s, t, happy, full) {
  return G(at(x, y, s, happy ? 3 * sin(t * 12) : 0), [-86, 70].map(k => R(k - 22, 92, 46, 66, 14, C.pdark, 9)).join('') + P('M150 -20 q50 -20 40 24', 'none', 11) + E(0, 0, 170, 126, C.orange, 11) + P('M-118 -92 L-130 -164 L-54 -122Z', C.primary, 10) + E(-150, 14, 40, 46, C.primary, 10) + E(-162, 4, 6, 11, C.ink) + E(-140, 4, 6, 11, C.ink) + (happy ? P('M-98 -26 q14 -20 28 0', 'none', 9) : E(-84, -26, 11, 13, C.ink)) + P('M-104 44 q22 18 44 -4', 'none', 8) + R(-24, -118, 96, 16, 8, C.ink) + E(40, 20, 50, 50, C.cream, 8) + T(40, 50, '$', { size: 78, fill: C.greenD, anchor: 'middle', chk: false }));
}
const coin = (x, y, r = 34, rot = 0) => G(at(x, y, 1, rot), E(0, 0, r, r, C.yellow, 8) + E(0, 0, r * .6, r * .6, 'none', 5, C.sunset));
function row(y, l, v, t, t0, o = {}) {
  if (t < t0) return R(150, y - 40, 330, 20, 8, C.n2) + R(720, y - 40, 150, 20, 8, C.n2);
  const q = t - t0; return (o.bg ? R(118, y - 74, 784, 92, 16, o.bg) : '') + G(at(0, 14 * (1 - outCubic(q / .2))), T(142, y - 6, l, { size: o.size ?? 58, fill: C.ink, hi: C.primary }) + T(878, y - 6, v, { size: (o.size ?? 58) + 8, fill: o.col ?? C.ink, anchor: 'end' }), prog(q, 0, .12));
}
function slip(t) {
  let s = R(102 + 12, 690 + 14, 816, 530, 26, 'rgba(51,45,38,.25)') + R(102, 690, 816, 530, 26, '#fff', 11) + R(102, 690, 816, 86, 26, C.greenD, 11) + T(136, 754, 'PAY SLIP', { size: 58 }) + T(884, 746, 'EXAMPLE · 4–10 JAN 2027', { size: 30, f: 'j', wt: 800, anchor: 'end', ls: 0 });
  s += row(868, '38 H × $32.18', usd(GROSS), t, T_G) + row(966, 'TAX *15%*', '−' + usd(TAX), t, T_T, { col: C.primary }) + row(1068, 'IN YOUR BANK', usd(NET), t, T_N, { bg: C.greenL, size: 64 }) + L([[130, 1104], [890, 1104]], C.n3, 5) + row(1178, 'SUPER *12%*, ON TOP', '+' + usd(SUP), t, T_S, { size: 52, col: C.greenD });
  return s;
}
function count(t) { // big running number
  if (t < T_G) return 0; if (t < T_T) return GROSS * smooth(prog(t, T_G, 1.5)); return GROSS - TAX * smooth(prog(t, T_T + .1, .9));
}
function frame(t) {
  const caps = captions(t, Object.values(VO).map((c, i, a) => [i ? c[0] - .05 : 0, i + 1 < a.length ? Math.min(a[i + 1][0] - .05, c[1] + .5) : DUR, c[2]]), 1306);
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA, '', 1000) + caps;
  let s = field(t) + header('EAZY88 · BACKPACKER MATHS', false, 'Example'), mood = 'flat', look = [-.3, -1];
  const hook = t < A('p02') - .1, ask = t >= A('p06') - .1 && t < A('p07') - .1, app = t >= A('p07') - .1;
  if (hook) {
    s += block(['$32.18 AN HOUR.'], 306, { size: 210, out: C.ink, ow: 28 }).svg + block(['WHAT *ACTUALLY* LANDS', 'IN YOUR BANK?'], 520, { size: 122, fill: C.ink, hi: C.pdark, lh: 1.12 }).svg;
    s += piggy(510, 1030, 1.18, t, false); for (let i = 0; i < 3; i++) { const p = (t * .8 + i / 3) % 1; s += p < .86 ? coin(538 + 60 * sin(i * 2 + t), 800 + 90 * p / .86, 30, p * 300) : ''; }
    s += [0, 1].map(i => T(205 + i * 610, 900 + (i % 2) * 40 + 14 * sin(t * 4 + i * 2), '?', { size: 150, fill: C.yellow, out: C.ink, ow: 20, anchor: 'middle', chk: false })).join('');
  } else {
    let l1 = 'ONE FULL WEEK, 38 HOURS', big = t < T_G ? '38 × $32.18' : usd(count(t)), col = C.cream;
    if (t >= A('p03') - .1) l1 = 'TAX TAKES *15%*'; if (t >= A('p04') - .1) { l1 = 'IN YOUR BANK'; col = C.greenL; } if (t >= A('p05') - .1) { l1 = 'YOUR EMPLOYER ADDS *12%* SUPER'; big = t < T_S ? '+12%' : '+' + usd(SUP * smooth(prog(t, T_S, .8))); col = C.yellow; }
    if (ask) s += block(['LOOKS DIFFERENT?'], 306, { size: 150, fill: C.ink }).svg + block(['ASK: *WHICH RATE?*'], 470, { size: 170, out: C.ink, ow: 26, hi: C.yellow }).svg;
    else if (app) s += block([t < A('p08') - .05 ? 'ADD YOUR PAYSLIP.' : 'YOU CHECK IT.'], 306, { size: 150, fill: C.ink }).svg + block([t < A('p08') - .05 ? 'IT READS THE *PAY.*' : '*THEN* YOU SAVE.'], 470, { size: 170, out: C.ink, ow: 26, hi: C.yellow }).svg;
    else s += T(80, 400, l1, { size: fit([l1], 104, 850), fill: C.ink, hi: C.pdark }) + G(at(80, 620, 1 + (between(t, T_N, T_N + .4) ? .06 * sin((t - T_N) / .4 * PI) : 0)), T(0, 0, big, { size: Math.min(216, fit([big], 216, 836)), fill: col, out: C.ink, ow: 28 }));
    s += slip(t);
    if (between(t, T_T, A('p04') - .1)) { // Kevin walks off with the tax slice
      const p = (t - T_T) / (A('p04') - .1 - T_T); s += G(at(880 + 420 * Math.pow(p, 2.2), 1000 - 20 * abs(sin(t * 16))), kevin(0, 0, .72, { t, run: p > .25 ? 1 : 0, look: [.6, -.3], pack: false }) + G(at(0, -150, 1, 5 * sin(t * 14)), R(-120, -58, 240, 116, 12, C.greenL, 9) + E(-86, 0, 12, 12, C.greenD) + E(86, 0, 12, 12, C.greenD) + T(0, 31, '15%', { size: 72, fill: C.greenD, anchor: 'middle', chk: false })));
    }
    if (ask) s += G(at(760 + 16 * sin(t * 3), 850, 1), E(0, 0, 100, 100, 'rgba(255,255,255,.12)', 16) + limb([[68, 68], [140, 140]], C.primary, 24, 9)) ;
    if (app) { // highlighter marks on the paper, in time with the voice
      const m = [[A('p07') + 2.75, 664, 706, 236, 56], [A('p07') + 3.25, 132, 798, 330, 78], [A('p07') + 3.7, 600, 994, 294, 90]];
      s += m.map(([a, x, y, w, h]) => t < a ? '' : R(x, y, w * outCubic((t - a) / .22), h, 14, 'rgba(251,184,23,.38)', 9, C.yellow)).join('');
      s += G(at(280, 1640, Math.max(.001, pop(t, A('p07') + .3, .3)), -4 + 2 * sin(t * 2.4)), icon(-140, -140, 280));
      if (t > A('p08')) s += G(at(540, 1530, pop(t, A('p08') + .1, .25)), E(0, 0, 84, 84, C.greenD, 11) + L([[-38, 2], [-10, 32], [42, -30]], C.cream, 20));
    }
  }
  if (t >= T_N) mood = 'happy'; if (between(t, T_T, T_N)) mood = 'worry'; if (between(t, T_G, T_T)) mood = 'happy'; if (ask) { mood = 'smug'; }
  s += you(760, 1610, 1.3, { mood, look, blink: blinkAt(t, 2.4), t });
  if (!hook && !(app && t > A('p07') + .3)) { s += piggy(280, 1640, .98, t, t > T_N && t < A('p06'), 0); if (between(t, T_N, A('p05') - .1)) for (let i = 0; i < 6; i++) { const p = ((t - T_N) * 1.3 + i / 6) % 1; s += p < .8 ? coin(300 + 26 * sin(i * 3), 1380 + 150 * p / .8, 28, p * 400) : ''; } }
  if (!hook) { const F = 'Horticulture Award, level 1 adult casual, July 2026. WHM tax with a TFN, registered employer.'; let q = 24; while (tw(F, q, 'j', 700, 0) > 800) q -= .5; s += R(80, 1378, 860, 42, 21, C.ink) + T(510, 1399 + q * .36, F, { size: q, f: 'j', wt: 700, anchor: 'middle', ls: 0 }); }
  return s + endCard(t, T_CTA, CTA, '', 1000) + caps;
}
