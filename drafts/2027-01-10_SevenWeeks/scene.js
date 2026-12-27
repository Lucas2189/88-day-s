// 7 weeks left on the 88-day rule (second-year WHV, 417 & 462). Publish on 10 January 2027 only.
const A = k => VO[k][0], B = k => VO[k][1];
const T_CTA = A('b09') - .12, DUR = Math.round((VO_END + 1.5) * 30) / 30;
const X0 = 150, CW = 103, Y0 = 768, RH = 58; // 7 rows (Mon 11 Jan → Sun 28 Feb 2027) x 7 days
function room(t) {
  let s = R(0, 0, W, H, 0, '#F9B27E'); for (let i = 0; i < 9; i++) s += R(i * 130 - 20, 0, 60, H, 0, '#F7A971');
  return s + rays(510, 980, 1500, 14, C.cream, t * .05, .10);
}
const cellDate = i => { const d = 11 + i; return d <= 31 ? [d, 0] : [d - 31, 1]; };
function calendar(t, o = {}) {
  let s = R(X0 - 34 + 12, Y0 - 96 + 14, 7 * CW + 68, 7 * RH + 136, 26, 'rgba(51,45,38,.25)') + R(X0 - 34, Y0 - 96, 7 * CW + 68, 7 * RH + 136, 26, '#fff', 11) + R(X0 - 34, Y0 - 96, 7 * CW + 68, 66, 26, C.primary, 11);
  for (let i = 0; i < 8; i++) s += limb([[X0 + 30 + i * 94, Y0 - 128], [X0 + 30 + i * 94, Y0 - 100]], C.n3, 10, 6);
  s += T(X0 + 3.5 * CW, Y0 - 42, 'JANUARY → FEBRUARY 2027', { size: 38, anchor: 'middle', chk: false });
  for (let r = 0; r < 7; r++) {
    const on = o.flash && t > o.flash + r * .16, last = o.flash && between(t, o.flash + r * .16, o.flash + r * .16 + .18);
    if (on) s += R(X0 - 18, Y0 - 12 + r * RH, 7 * CW + 36, RH - 6, 14, last ? C.yellow : C.sun);
    for (let c = 0; c < 7; c++) { const i = r * 7 + c, [d, m] = cellDate(i); s += T(X0 + (c + .5) * CW, Y0 + r * RH + 33, String(d), { size: 40, fill: m ? C.ink : '#8C7F6F', anchor: 'middle', chk: false }); }
    if (on && o.count) s += G(at(X0 + 7 * CW + 26, Y0 + r * RH + 18, pop(t, o.flash + r * .16, .2)), E(0, 0, 30, 30, C.pdark, 7) + T(0, 15, String(r + 1), { size: 40, anchor: 'middle', chk: false }));
  }
  if (o.circle && t > o.circle) { const p = outCubic((t - o.circle) / .45), cx = X0 + 6.5 * CW, cy = Y0 + 6 * RH + 18; s += `<path d="M${cx - 50} ${cy + 6} C${cx - 52} ${cy - 44} ${cx + 52} ${cy - 46} ${cx + 52} ${cy} C${cx + 52} ${cy + 46} ${cx - 56} ${cy + 44} ${cx - 44} ${cy - 16}" fill="none" stroke="${C.primary}" stroke-width="11" stroke-linecap="round" pathLength="1" stroke-dasharray="${p.toFixed(3)} 1"/>`; }
  return s;
}
function watchers(t, mood, look) {
  const kv = G(at(255, 1660 + 6 * sin(t * 2)), kevin(0, 0, .82, { t, look: [look[0], -.8], blink: blinkAt(t, 2.1), wave: mood === 'happy' ? 1 : 0 }));
  return kv + you(745, 1665, 1.32, { mood, look: [-.3, look[1]], blink: blinkAt(t, 2.6), t });
}
const paper = (y, h, col, title) => R(98 + 12, y + 14, 824, h, 30, 'rgba(51,45,38,.25)') + R(98, y, 824, h, 30, '#fff', 11) + R(98, y, 824, 84, 30, col, 11) + T(510, y + 62, title, { size: 56, anchor: 'middle' });
function frame(t) {
  const cta = ['HOW MANY DAYS', 'HAVE *YOU* DONE?'], caps = captions(t, Object.values(VO).map((c, i, a) => [i ? c[0] - .05 : 0, i + 1 < a.length ? Math.min(a[i + 1][0] - .05, c[1] + .5) : DUR, c[2]]), 1306);
  if (t >= T_CTA + .45) return endCard(t, T_CTA, cta, '', 1000) + caps;
  let s = room(t) + header('EAZY88 · BACKPACKER TIPS', false, '2nd-year visa · 417 & 462');
  const D = { fill: C.ink, hi: C.pdark }, IN = { fill: C.cream, hi: C.cream, out: C.ink, ow: 24 };
  let mood = 'flat', look = [0, -1];
  if (t < A('b03') - .1) {
    s += block(['7 WEEKS LEFT'], 316, { ...IN, size: 176 }).svg + block(['ON THE *88-DAY RULE.*'], 520, { ...D, size: 124 }).svg;
    s += calendar(t, { flash: t < A('b02') ? 0 : A('b02') + .1, count: true });
    if (t < A('b02')) { const p = t * 2.2, r = Math.floor(p) % 7; s += R(X0 - 24, Y0 - 16 + r * RH, 7 * CW + 48, RH + 2, 16, 'none', 9, C.primary); }
    mood = t > A('b02') + .8 ? 'worry' : 'flat';
  } else if (t < A('b05') - .1) {
    const q = t - A('b03');
    s += block(['BY *28 FEBRUARY:*'], 316, { ...D, size: 132 }).svg;
    const rows = [[A('b03') + .25, '88 DAYS DONE'], [A('b03') + 1.5, 'VALID APPLICATION LODGED']];
    rows.forEach(([a, l], i) => { if (t > a) s += G(at(118, 522 + i * 78, pop(t, a, .22)), E(0, -22, 28, 28, C.greenD, 7) + L([[-13, -22], [-3, -11], [14, -34]], C.cream, 8)) + T(164, 522 + i * 78, l, { size: 66, fill: C.ink, op: prog(t, a, .15) }); });
    s += calendar(t, { flash: -9, circle: A('b04') + .15 });
    if (t > A('b04') + 1.7) s += stampMark(t, A('b04') + 1.75, 490, 985, 'NO INVITATION NEEDED', C.greenD, { size: 92, rot: -7 });
    mood = t > A('b04') + 1.7 ? 'happy' : 'flat';
  } else if (t < A('b07') - .1) {
    const q = t - A('b05'), n = Math.round(lerp(88, 120, smooth(prog(t, A('b05') + 1.2, .75))));
    s += block(['FROM *1 MARCH:*'], 316, { ...D, size: 150 }).svg;
    s += G(at(0, 40 * (1 - smooth(prog(q, -.05, .25)))), paper(530, 640, C.pdark, 'TO APPLY, YOU NEED'));
    s += G(at(510, 882, 1 + .12 * sin(clamp(prog(t, A('b05') + 1.2, .9)) * PI)), T(0, 0, String(n), { size: 262, fill: n > 88 ? C.primary : '#B8AD9C', anchor: 'middle' }) + (n === 88 ? L([[-150, -60], [lerp(-150, 150, prog(q, .5, .3)), lerp(-60, -165, prog(q, .5, .3))]], C.primary, 20) : '')) + T(510, 962, 'DAYS OF SPECIFIED WORK', { size: 54, fill: C.ink, anchor: 'middle' });
    if (t > A('b06')) { const k = A('b06') + .1; s += G(at(510, 1078, pop(t, k, .28)), R(-370, -70, 740, 140, 26, C.sun, 10) + G(at(-280, 0, 1, 4 * sin(t * 9)), R(-54, -36, 108, 74, 10, C.cream, 8) + L([[-50, -32], [0, 10], [50, -32]], C.ink, 8)) + T(50, 27, '+ AN *INVITATION*', { size: 76, fill: C.ink, hi: C.primary, anchor: 'middle' })); }
    mood = n > 88 ? 'scream' : 'flat'; if (t > A('b06')) mood = 'worry';
  } else if (t < A('b08') - .1) {
    const q = t - A('b07'), p = smooth(prog(q, .1, .6)), w = 720;
    s += block(['DAYS ALREADY DONE', '*STILL COUNT.*'], 316, { ...D, size: 130 }).svg + G(at(0, 40 * (1 - smooth(prog(q, -.05, .25)))), paper(650, 470, C.greenD, 'EXAMPLE'));
    s += R(150, 800, w, 110, 24, C.n2, 10) + `<clipPath id="bar"><rect x="150" y="800" width="${w}" height="110" rx="24"/></clipPath><g clip-path="url(#bar)">` + R(150, 800, w * 88 / 120 * p, 110, 0, C.green) + '</g>' + R(150, 800, w, 110, 24, 'none', 10);
    s += T(150 + w * 44 / 120, 876, '88 DONE', { size: 62, anchor: 'middle', op: prog(q, .45, .2) });
    if (q > .7) s += G(at(150 + w * 104 / 120, 855, pop(q, .7, .25)), T(0, 21, '+32', { size: 66, fill: C.primary, anchor: 'middle' }));
    if (q > .8) s += T(510, 1030, '88 + 32 = *120*', { size: 100, fill: C.ink, hi: C.primary, anchor: 'middle', op: prog(q, .8, .2) });
    mood = 'happy';
  } else {
    const q = t - A('b08');
    s += block(['UK PASSPORT?'], 316, { ...D, size: 160 }).svg;
    s += G(at(510, 860, pop(q, 0, .3), 3 * sin(t * 2)), R(-190, -270, 380, 520, 30, C.greenD, 12) + R(-160, -240, 320, 460, 20, 'none', 5, C.yellow) + T(0, -130, 'PASSPORT', { size: 74, fill: C.yellow, anchor: 'middle', chk: false }) + E(0, 30, 92, 92, 'none', 9, C.yellow) + E(0, 30, 42, 92, 'none', 7, C.yellow) + L([[-92, 30], [92, 30]], C.yellow, 7) + T(0, 190, 'EXAMPLE', { size: 38, f: 'j', wt: 800, fill: C.yellow, anchor: 'middle', chk: false }));
    s += stampMark(t, A('b08') + 1.1, 500, 900, "DOESN'T AFFECT YOU", C.primary, { size: 104, rot: -8 });
    mood = 'smug'; look = [.3, -1];
  }
  s += watchers(t, mood, look);
  s += R(110, 1376, 800, 40, 20, C.ink) + T(510, 1404, 'Other visa requirements apply. Check Home Affairs. As of December 2026.', { size: 23, f: 'j', wt: 700, anchor: 'middle', ls: 0 });
  return s + endCard(t, T_CTA, cta, '', 1000) + caps;
}
