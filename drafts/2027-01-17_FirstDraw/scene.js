// Tomorrow: the first draw for 2nd and 3rd-year WHVs (417 & 462). Publish on 17 January 2027 only.
const A = k => VO[k][0];
const T_CTA = A('d08') - .12, DUR = Math.round((VO_END + 1.5) * 30) / 30;
const CTA = ['THE DRAW IS LUCK.', "YOUR WORK DAYS *AREN'T.*"];
const CAPS = [C.primary, C.green, C.yellow, C.teal, C.sunset, C.leaf];
const ball = (x, y, r, i, t, mood = 'happy') => G(at(x, y, r / 46, 24 * sin(t * 5 + i)), E(0, 0, 46, 46, C.cream, 8) + P('M-44 -12 Q-40 -46 0 -46 Q40 -46 44 -12 Q0 -26 -44 -12Z', CAPS[i % 6], 7) + E(-14, 4, 5, 6, C.ink) + E(14, 4, 5, 6, C.ink) + (mood === 'happy' ? P('M-13 18 Q0 31 13 18', 'none', 6) : E(0, 22, 7, 8, C.ink)));
function machine(t, cx, cy, r, fast, out = -9) {
  let s = P(`M${cx - 150} ${cy + r + 130} L${cx - 110} ${cy + r - 30} L${cx + 110} ${cy + r - 30} L${cx + 150} ${cy + r + 130}Z`, C.primary, 11) + R(cx - 70, cy + r + 36, 140, 66, 14, C.ink) + E(cx, cy, r, r, 'rgba(254,244,230,.55)', 13);
  s += `<clipPath id="gl"><circle cx="${cx}" cy="${cy}" r="${r - 6}"/></clipPath><g clip-path="url(#gl)">`; const v = fast ? 9 : 4.2;
  for (let i = 0; i < 15; i++) { const a = t * v * (.5 + (i % 4) * .13) * (i % 2 ? 1 : -1) + i * 1.7, k = r - 52, R1 = k * (.35 + .62 * abs(sin(i * 2.4 + t * v * .23))); s += ball(cx + R1 * cos(a), cy + 24 + (R1 - 18) * sin(a), 42, i, t); }
  s += '</g>' + P(`M${cx - r * .7} ${cy - r * .45} Q${cx - r * .5} ${cy - r * .78} ${cx - r * .12} ${cy - r * .84}`, 'none', 14, '#fff');
  if (out >= 0) { const p = clamp(out / .35), q = out - .35; s += q < 0 ? ball(cx, lerp(cy + r + 60, cy + r + 66, p), 34 * p + 2, 0, 0) : ball(cx + 300 * clamp(q / .5), cy + r + 66 - 200 * sin(clamp(q / .5) * PI) * .7 + 30 * clamp(q / .5), 46 + 22 * clamp(q / .5), 0, t); }
  return s;
}
const paper = (x, y, w, h, title, body, rot = 0) => G(at(x, y, 1, rot), R(-w / 2 + 12, -h / 2 + 14, w, h, 22, 'rgba(51,45,38,.25)') + R(-w / 2, -h / 2, w, h, 22, '#fff', 11) + R(-w / 2, -h / 2, w, 78, 22, C.greenD, 11) + T(0, -h / 2 + 58, title, { size: fit([title], 54, w - 50), anchor: 'middle', chk: false }) + body);
const lines = (w, y0, n) => [...Array(n)].map((_, i) => R(-w / 2 + 34, y0 + i * 46, (w - 68) * (i % 3 === 2 ? .55 : 1), 22, 8, C.n2)).join('');
function frame(t) {
  const caps = captions(t, Object.values(VO).map((c, i, a) => [i ? c[0] - .05 : 0, i + 1 < a.length ? Math.min(a[i + 1][0] - .05, c[1] + .5) : DUR, c[2]]), 1306);
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA, '', 1000) + caps;
  const D = { fill: C.ink, hi: C.pdark, lh: 1.12 }, O = { out: C.ink, ow: 26, hi: C.yellow };
  let s = R(0, 0, W, H, 0, C.tealL) + rays(510, 900, 1800, 16, C.cream, t * .06, .16) + header('EAZY88 · BACKPACKER TIPS', false, '2nd + 3rd-year visas · 417 & 462'), mood = 'worry', look = [-.2, -1], scream = false;
  if (t < A('d03') - .1) {
    const rnd2 = t >= A('d02') - .05;
    if (!rnd2) s += block(['TOMORROW:'], 314, { ...O, size: 214 }).svg + block(['THE FIRST DRAW FOR', '2ND + 3RD-YEAR VISAS'], 524, { ...D, size: 106 }).svg; else s += block(["IT'S *RANDOM.*"], 330, { ...O, size: 230 }).svg;
    s += machine(t, 510, rnd2 ? 880 : 968, rnd2 ? 250 : 186, rnd2, rnd2 ? t - A('d02') - .1 : -9); if (rnd2) mood = 'scream';
  } else if (t < A('d04') - .1) {
    s += block(['TO ENTER:', 'REGISTER.'], 300, { ...D, size: 150 }).svg; const q = A('d03');
    s += paper(510, 890, 640, 520, 'REGISTRATION · EXAMPLE', T(-286, -110, 'WHERE:  *IMMIACCOUNT*', { size: 60, fill: C.ink, hi: C.greenD, chk: false }) + lines(640, -74, 2) + T(-286, 118, 'FEE:', { size: 100, fill: C.ink, chk: false }) + T(-110, 124, '$25', { size: 150, fill: C.primary, chk: false, op: prog(t, q + 2.1, .15) || .001 }), -2);
    s += stampMark(t, q + 3.35, 540, 1106, 'NON-REFUNDABLE', C.primary, { size: 96, rot: -4 }); mood = t > q + 3.35 ? 'worry' : 'flat';
  } else if (t < A('d05') - .1) {
    s += block(['REGISTER TWICE,', 'SAME CATEGORY?'], 300, { ...D, size: 140 }).svg; const q = A('d04');
    for (const i of [0, 1]) s += G(at(0, 0, 1), paper(i ? 720 : 300, 900 + 6 * sin(t * 3 + i * 2), 370, 470, i ? 'REGISTRATION 2' : 'REGISTRATION 1', lines(370, -110, 6), i ? 4 : -4)) + stampMark(t, q + 2.3 + i * .28, i ? 720 : 300, 930, 'INVALID', C.primary, { size: 110, rot: i ? 8 : -9 });
    mood = t > q + 2.3 ? 'scream' : 'smug';
  } else if (t < A('d06') - .1) {
    const q = A('d05'); s += block(['AN INVITATION', 'IS *NOT* A VISA.'], 300, { ...D, size: 150, hi: C.primary }).svg;
    s += G(at(510, 830 + 8 * sin(t * 2.4), 1, 3 * sin(t * 2)), P('M-250 -60 L0 -210 L250 -60Z', C.sun, 11) + R(-190, -170, 380, 260, 14, '#fff', 10) + T(0, -80, "YOU'RE INVITED", { size: 62, fill: C.greenD, anchor: 'middle', chk: false }) + T(0, -36, 'EXAMPLE', { size: 28, f: 'j', wt: 800, fill: '#8C7F6F', anchor: 'middle', chk: false }) + P('M-250 -60 L0 80 L250 -60 L250 160 L-250 160Z', C.orange, 11) + L([[-246, 156], [-60, 46]], C.ink, 9) + L([[246, 156], [60, 46]], C.ink, 9));
    [['STILL DO THE WORK', q + 1.75], ['STILL APPLY', q + 2.95]].forEach(([l, a], i) => { if (t > a) s += G(at(150, 1090 + i * 92, pop(t, a, .22)), R(-60, -54, 720, 82, 22, C.cream, 9) + E(-18, -13, 24, 24, C.primary, 7) + T(26, 13, l, { size: 66, fill: C.ink })); });
    mood = 'flat';
  } else {
    const q = A('d06'), direct = t >= A('d07') - .05; s += block(direct ? ['APPLY DIRECTLY.', '*WITHOUT THE DRAW.*'] : ['ALREADY DONE', 'YOUR DAYS?'], 300, { ...D, size: 150 }).svg;
    s += G(at(510, 900, Math.max(.001, pop(t, q - .05, .3)), 2 * sin(t * 2)), R(-210 + 12, -240 + 14, 420, 480, 30, 'rgba(51,45,38,.25)') + R(-210, -240, 420, 480, 30, '#fff', 12) + R(-210, -240, 420, 130, 30, C.primary, 12) + [-120, 0, 120].map(k => limb([[k, -268], [k, -216]], C.n3, 12, 7)).join('') + T(0, -142, 'FEBRUARY 2027', { size: 66, anchor: 'middle', chk: false }) + T(0, 118, '28', { size: 250, fill: C.ink, anchor: 'middle', chk: false }));
    if (direct) s += stampMark(t, A('d07') + .9, 520, 1112, 'UNTIL 28 FEB', C.greenD, { size: 110, rot: -4 }); mood = 'happy';
  }
  s += kevin(255, 1660 + 6 * sin(t * 2), .82, { t, look: [.4, -.9], blink: blinkAt(t, 2.1), wave: mood === 'happy' ? 1 : 0 }) + you(745, 1665, 1.32, { mood, look, blink: blinkAt(t, 2.6), t });
  const F = 'UK passport holders exempt. Other requirements apply. Check Home Affairs. As of Dec 2026.'; let z = 24; while (tw(F, z, 'j', 700, 0) > 800) z -= .5;
  s += R(80, 1376, 860, 42, 21, C.ink) + T(510, 1397 + z * .36, F, { size: z, f: 'j', wt: 700, anchor: 'middle', ls: 0 });
  return s + endCard(t, T_CTA, CTA, '', 1000) + caps;
}
