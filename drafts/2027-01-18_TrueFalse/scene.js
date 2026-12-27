// True or false: Australia edition (4 statements, all of them false)
const T0 = 1.7, RD = 3.5, REV = 2.0, TQ = T0 + 4 * RD, T_CTA = TQ + 1.8, DUR = 21.9;
const CTA = ["TRUE: EAZY88 IS FREE.", '*TRACK YOUR WORK DAYS.*'];
const GREY = '#A79C8F', GREYL = '#DDD4C5';
function koala(x, y, s, o = {}) { // evil = drop bear
  const { evil = 0, t = 0, look = [0, 0], fall = 0, rot = 0, blink = 1, body = 1 } = o; let b = '';
  if (body) {
    b += P('M-92 60 Q-132 240 0 250 Q132 240 92 60Z', GREY, 10) + E(0, 165, 60, 66, GREYL);
    for (const k of [-1, 1]) { const h = fall ? [k * 190, -30 + 16 * sin(t * 20 + k)] : [k * 74, 176]; b += limb([[k * 82, 96], fall ? [k * 140, 60] : [k * 128, 150], h], GREY, 42, 9) + [-1, 0, 1].map(i => L([[h[0] + i * 13, h[1] + (fall ? -18 : 14)], [h[0] + i * 17, h[1] + (fall ? -48 : 40)]], C.ink, 8)).join(''); }
  }
  for (const k of [-1, 1]) b += G(at(k * 122, -56, 1, k * 5 * sin(t * 3)), P(fuzzy(66, 62, 20, .16, 3), GREY, 9) + E(0, 6, 34, 32, GREYL));
  b += P(fuzzy(124, 104, 30, .05, 8), GREY, 10) + eyes(0, -20, 58, evil ? 26 : 22, look, blink, evil ? .34 : .62);
  if (evil) b += L([[-100, -66], [-34, -38]], C.ink, 14) + L([[100, -66], [34, -38]], C.ink, 14);
  b += R(-28, -26, 56, 82, 28, C.ink) + E(-9, -8, 8, 14, '#6B6155');
  b += evil ? P('M-50 62 Q0 98 50 62', 'none', 9) + P('M-40 70 L-30 116 L-12 80Z M40 70 L30 116 L12 80Z', '#fff', 7) : P('M-26 70 Q0 86 26 70', 'none', 8);
  return G(at(x, y, s, rot), b);
}
const slip = t => G(at(0, 0, 1, 3 * sin(t * 3)), R(-150, -180, 300, 360, 16, '#fff', 11) + R(-150, -180, 300, 82, 16, C.greenD, 11) + T(0, -118, 'PAY SLIP', { size: 58, anchor: 'middle', chk: false }) + T(0, -40, 'EXAMPLE', { size: 48, fill: C.n3, anchor: 'middle', chk: false }) + [0, 1, 2, 3].map(i => R(-116, -8 + i * 42, 232 - (i % 2) * 70, 20, 7, C.n3)).join('')) + G(at(170, -130 + 6 * sin(t * 4), 1, 12), chip(0, 0, 'CASUAL', { size: 42, f: 'a', fill: C.yellow, col: C.ink, sw: 9 }));
const tfn = t => G(at(0, 0, 1, -3 * sin(t * 3)), R(-160, -180, 320, 360, 16, '#fff', 11) + R(-160, -180, 320, 82, 16, C.teal, 11) + T(0, -120, 'TAX FILE NUMBER', { size: 42, anchor: 'middle', chk: false }) + [0, 1, 2].map(i => R(-124, -64 + i * 74, 248, 48, 10, C.n2, 6)).join('')) + G(at(168, 110, 1, 10 + 8 * sin(t * 5)), P('M-96 0 L-52 -56 L104 -56 L104 56 L-52 56Z', C.yellow, 10) + E(-54, 0, 11, 11, C.ink) + T(28, 32, '$ ?', { size: 88, fill: C.ink, anchor: 'middle', chk: false }));
function sea(t, rev) {
  let s = `<clipPath id="sc"><rect x="-330" y="-186" width="660" height="372" rx="40"/></clipPath><g clip-path="url(#sc)">` + R(-340, -190, 680, 390, 0, C.tealL) + P('M-120 -190 L70 -190 Q40 0 96 130 L-150 130 Q-90 0 -120 -190Z', C.teal);
  for (let r = 0; r < 4; r++) for (const k of [-1, 1]) for (let i = 0; i < 4; i++) { const X = k * (150 + i * 62) + (k < 0 ? -20 : 0), Y = -150 + r * 72 + 9 * sin(t * 3 + r + i); s += P(`M${X - 34} ${Y} q17 -26 34 0 t34 0`, 'none', 13, '#fff'); }
  s += P('M-340 130 Q-170 100 0 134 T340 122 L340 200 L-340 200Z', C.sun, 9);
  if (rev) for (const i of [0, 1, 2]) { const p = (t * 1.1 + i / 3) % 1, Y = lerp(100, -170, p); s += G(at(-22, Y, 1, 0), P('M0 -34 L34 6 L13 6 L13 36 L-13 36 L-13 6 L-34 6Z', C.cream, 7), sin(p * PI)); }
  else s += T(-20, -20 + 8 * sin(t * 4), '?', { size: 170, anchor: 'middle', chk: false });
  return s + '</g>' + R(-330, -186, 660, 372, 40, 'none', 12);
}
const tree = (t, rev, q) => { const f = rev ? 1 : 0; return limb([[-330, -112], [330, -140]], '#8A5A3C', 40, 10) + [[-250, -150, -20], [250, -176, 16], [-130, -144, 30]].map(a => G(at(a[0], a[1], 1, a[2] + 5 * sin(t * 2)), P('M0 0 Q30 -60 0 -110 Q-30 -60 0 0Z', C.leaf, 8))).join('') + koala(0, 12 + (f ? 0 : 5 * sin(t * 3)), 1.02, { evil: rev && q > REV + .55 ? 1 : 0, t, look: rev ? [0, 0] : [.7 * sin(t * 2), .1], blink: blinkAt(t, 1.8) }); };
const QS = [
  { s: ["“CASUALS DON'T", 'GET PAY SLIPS.”'], a: 'EVERY EMPLOYEE GETS ONE.', art: slip, bg: C.teal },
  { s: ['“YOU PAY TO APPLY FOR', 'A TAX FILE NUMBER.”'], a: "APPLYING IS FREE. ATO WEBSITE.", art: tfn, bg: C.primary },
  { s: ['“CALM, DARK WATER IS THE', 'SAFEST SPOT TO SWIM.”'], a: 'IT CAN BE A RIP.', art: sea, bg: C.sunset },
  { s: ['“DROP BEARS', 'ARE REAL.”'], a: '…OR ARE THEY?', art: tree, bg: C.greenD },
];
function btn(x, y, lab, col, dk, press, op = 1) { return G(at(x, y), R(-196, -30, 392, 126, 36, dk, 11) + G(at(0, 46 * press), R(-196, -88, 392, 128, 36, col, 11) + T(0, 12, lab, { size: 92, anchor: 'middle' })), op); }
const crowd = (t, mk, mood, look) => kevin(255, 1655 + 6 * sin(t * 2.2), .9, { t, look, mood: mk, blink: blinkAt(t, 2.1), wave: mk === 'happy' && mood === 'happy' ? 1 : 0 }) + you(760, 1650, 1.3, { t, mood, look, blink: blinkAt(t, 2.7) });
function frame(t) {
  let s = '';
  if (t < T0) {
    s += R(0, 0, W, H, 0, C.primary) + rays(510, 900, 1800, 16, C.sun, t * .2, .24) + header('EAZY88 · AUSTRALIA QUIZ');
    const w = i => 6 * sin(t * 8 + i);
    s += G(at(300, 480, 1, -4 + .4 * w(0)), R(-216, -128, 432, 236, 34, C.greenD, 13) + T(0, 72, 'TRUE', { size: 210, anchor: 'middle' })) + G(at(700, 690, 1, 4 + .4 * w(2)), R(-240, -128, 480, 236, 34, C.pdark, 13) + T(0, 72, 'FALSE', { size: 210, anchor: 'middle' })) + G(at(612, 452, 1, w(1)), E(0, 0, 66, 66, C.cream, 11) + T(0, 24, 'OR', { size: 68, fill: C.ink, anchor: 'middle' }));
    s += block(['AUSTRALIA', 'EDITION'], 850, { size: 200, anchor: 'middle', out: C.ink, ow: 26, lh: 1.1 }).svg;
    return s + G(at(510, 1336 + 6 * sin(t * 5)), chip(0, 0, '4 questions. Can you get 4/4?', { size: 44, fill: C.cream, col: C.ink, sw: 8 })) + crowd(t, 'happy', 'smug', [.1, -.9]);
  }
  if (t < TQ) {
    const k = Math.min(3, Math.floor((t - T0) / RD)), r = QS[k], q = t - T0 - k * RD, rev = q >= REV;
    s += R(0, 0, W, H, 0, k ? QS[k - 1].bg : C.primary) + `<circle cx="540" cy="1300" r="${(1900 * outCubic(q / .3)).toFixed(0)}" fill="${r.bg}"/>` + rays(510, 860, 1700, 14, C.cream, t * .12, .08) + header('EAZY88 · AUSTRALIA QUIZ', true, `${k + 1} / 4`);
    s += G(at(0, 24 * (1 - outCubic(q / .22))), block(r.s, 312, { size: 146, out: C.ink, ow: 22, lh: 1.14 }).svg, prog(q, .0, .12));
    s += G(at(510, 855, 1.08 * Math.max(.001, pop(q, .12, .3))), r.art(t, rev, q));
    if (rev) s += stampMark(q, REV, k === 2 ? 660 : k === 3 ? 770 : 510, k === 3 ? 930 : k === 2 ? 960 : 905, 'FALSE.', C.primary, { size: k === 3 ? 116 : k === 2 ? 130 : 190, rot: -8 });
    if (!rev) s += R(80, 1100, 860, 34, 17, C.ink) + R(88, 1108, 844 * (1 - clamp(q / REV)), 18, 9, q > REV - .8 ? C.yellow : C.cream);
    else if (q > REV + (k === 3 ? .55 : .25)) s += G(at(510, 1112, pop(q, REV + (k === 3 ? .55 : .25), .22)), chip(0, 0, r.a, { size: 66, f: 'a', fill: C.cream, col: C.ink, sw: 9, padX: 34 }));
    const pr = rev ? 1 - .25 * smooth(prog(q, REV + .3, .3)) : 0;
    s += btn(290, 1284, 'TRUE', C.green, C.greenD, 0, rev ? .4 : 1) + btn(730, 1284, 'FALSE', C.primary, C.pdark, pr);
    s += crowd(t, rev ? (k === 3 ? 'scream' : 'happy') : 'happy', rev ? (k === 3 && q > REV + .5 ? 'scream' : 'happy') : 'worry', rev ? [0, -1] : [.2 * sin(t * 3), -1]);
  } else {
    const q = t - TQ, y = lerp(-300, 1360, clamp(q / .42) ** 2), land = q > .42;
    s += R(0, 0, W, H, 0, C.greenD) + rays(510, 1100, 1800, 16, C.cream, t * .14, .1) + header('EAZY88 · AUSTRALIA QUIZ');
    s += block(['THEY WERE', 'ALL *FALSE.*'], 312, { size: 214, out: C.ink, ow: 26, hi: C.yellow, lh: 1.1 }).svg + (q > .6 ? G(at(510, 890, pop(q, .6, .22)), chip(0, 0, 'DID YOU GET 4/4?', { size: 88, f: 'a', fill: C.cream, col: C.ink, sw: 10, padX: 40 })) : '');
    const sq = land ? Math.exp(-(q - .42) * 7) * cos((q - .42) * 28) : 0;
    s += kevin(230, 1690, .85, { t, look: [.9, -.5], mood: land ? 'scream' : 'happy' }) + G(`translate(640 1660) scale(${(1 + .1 * sq).toFixed(3)} ${(1 - .14 * sq).toFixed(3)})`, you(0, 0, 1.45, { mood: land ? 'scream' : 'flat', look: [0, -1] }));
    s += koala(640, land ? 1330 + 12 * sq : y, 1.15, { evil: 1, t, fall: land ? 0 : 1, look: [0, .3] });
  }
  return s + endCard(t, T_CTA, CTA);
}
