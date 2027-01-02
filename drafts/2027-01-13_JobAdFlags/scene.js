// Farm job messages: red flag or green flag? (5 rounds)
const T0 = 1.75, RD = 2.95, REV = 1.75, TQ = T0 + 5 * RD, T_CTA = TQ + 1.5, DUR = Math.round((T_CTA + 3.9) * 30) / 30;
const CTA = ['GREEN FLAGS ONLY.', '*TRACK YOUR WORK DAYS.*'], O = { size: 200, out: C.ink, ow: 26, hi: C.yellow, lh: 1.09 }, RED = '#D7331F', GRN = C.green;
const QS = [
  { m: ['“Pay $200 and', 'the job is yours.”'], g: 0, r: "ILLEGAL. DON'T PAY FOR A JOB." },
  { m: ["“I'll text you the", 'pay rate in writing.”'], g: 1, r: 'KEEP THAT MESSAGE.' },
  { m: ['“Meet me at the bus', 'stop. Bring cash', 'for the bond.”'], g: 0, r: 'FAIR WORK WARNS ABOUT THIS.' },
  { m: ["“You'll get a pay slip", 'every pay day.”'], g: 1, r: 'EVERY EMPLOYEE GETS ONE.' },
  { m: ['“Cash in hand, mate.', 'No pay slip,', 'no worries!”'], g: 0, r: 'NO PAY SLIP? WORRY.' },
];
// flag on a pole held at (0,0); wave = amplitude
function flag(x, y, s, col, t, o = {}) {
  const { rot = 0, amp = 16, ph = 0, len = 520 } = o, w = k => amp * sin(t * 9 - k * 1.3 + ph), X = [0, 90, 180, 270], top = X.map((v, i) => [v + 12, -len + 10 + w(i) * (i / 3)]), bot = X.map((v, i) => [v + 12, -len + 200 + w(i + .3) * (i / 3)]);
  const d = `M${top[0]} C${top[1][0]} ${top[1][1]} ${top[2][0]} ${top[2][1]} ${top[3][0]} ${top[3][1]} L${bot[3][0]} ${bot[3][1]} C${bot[2][0]} ${bot[2][1]} ${bot[1][0]} ${bot[1][1]} ${bot[0][0]} ${bot[0][1]}Z`;
  return G(at(x, y, s, rot), P(d, col, 12) + R(-12, -len - 20, 24, len + 110, 10, '#C98A52', 10) + E(0, -len - 26, 20, 20, C.yellow, 9));
}
function paddock(t, c0 = C.sunset, c1 = C.sun) {
  let s = `<defs><linearGradient id="pd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${c0}"/><stop offset=".7" stop-color="${c1}"/></linearGradient></defbs>`.replace('defbs', 'defs') + R(0, 0, W, 1560, 0, 'url(#pd)') + rays(510, 900, 1800, 16, C.cream, t * .1, .18);
  s += P('M-10 1560 Q260 1480 540 1540 T1090 1510 L1090 1940 L-10 1940Z', C.greenD, 10); for (let i = 0; i < 18; i++) { const X = (i * 317) % 1080, Y = 1640 + (i * 211) % 260; s += P(`M${X - 16} ${Y} L${X - 8} ${Y - 26} L${X} ${Y} L${X + 9} ${Y - 30} L${X + 18} ${Y}`, 'none', 6, C.green); }
  return s;
}
// two judges: Kevin has the red flag, you have the green one
function judges(t, up, rev, k) { // up: [red, green] 0-1 raised
  const a = up[0], b = up[1], ry = lerp(1740, 1800, a), gy = lerp(1740, 1800, b);
  return flag(430, ry, lerp(.5, .9, a), RED, t, { rot: lerp(-16, 2, a), ph: 1, amp: lerp(10, 22, a) }) + kevin(240, 1690, .92, { t, look: [.5, -.9], mood: rev ? (a > .5 ? 'scream' : 'happy') : 'happy', blink: blinkAt(t, 2.2) }) + E(430, lerp(1770, 1690, a), 28, 26, '#8A5A3C', 9)
    + flag(900, gy, lerp(.5, .9, b), GRN, t, { rot: lerp(16, -2, b), amp: lerp(10, 20, b) }).replace(/^<g transform="([^"]*)">/, (m, tr) => `<g transform="${tr} scale(-1 1)">`) + you(720, 1690, 1.2, { t, mood: rev ? (b > .5 ? 'happy' : 'worry') : 'flat', look: [-.3, -.9], blink: blinkAt(t, 2.6) }) + limb([[840, 1940], [890, 1850], [900, lerp(1780, 1700, b)]], C.green, 42, 10) + E(900, lerp(1772, 1690, b), 30, 28, C.cream, 9);
}
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA);
  const hd = r => header('EAZY88 · FARM JOB CHECK', false, r); let s;
  if (t < T0) {
    const sw = a => 5 * sin(t * 6 + a); s = paddock(t) + hd('Illustration') + block(['FARM JOB TEXTS:', '*RED* OR GREEN FLAG?'], 300, { ...O, size: 220, hi: '#FF6B57' }).svg;
    s += flag(250, 1330, 1.12, RED, t, { rot: -6 + sw(0), amp: 24 }) + flag(820, 1330, 1.12, GRN, t, { rot: 6 + sw(2), amp: 24, ph: 2 }).replace(/^<g transform="([^"]*)">/, (m, tr) => `<g transform="${tr} scale(-1 1)">`);
    s += kevin(250, 1680, 1, { t, look: [.4, -1], blink: blinkAt(t, 2.2) }) + you(790, 1690, 1.3, { t, mood: 'smug', look: [-.4, -.9], blink: blinkAt(t, 2.6) });
    return s + G(at(510, 1000 + 8 * sin(t * 5), 1, -3), chip(0, 0, '5 TEXTS. CAN YOU GET 5/5?', { size: 64, f: 'a', fill: C.cream, col: C.ink, sw: 11, padX: 34 }));
  }
  if (t < TQ) {
    const k = Math.min(4, Math.floor((t - T0) / RD)), r = QS[k], q = t - T0 - k * RD, rev = q >= REV, u = rev ? outBack((q - REV) / .28, 1.4) : 0;
    s = paddock(t, rev ? (r.g ? '#3FC370' : '#DB6530') : C.sunset, rev ? (r.g ? '#CDEFD9' : C.sun) : C.sun) + hd(`${k + 1} / 5`) + judges(t, [r.g ? 0 : u, r.g ? u : 0], rev, k);
    s += (rev ? G(at(0, 0), block([r.g ? 'GREEN FLAG' : 'RED FLAG'], 300, { ...O, size: 236, fill: r.g ? '#8FF0B4' : '#FF6B57' }).svg) : block(['RED OR', 'GREEN FLAG?'], 300, { ...O, size: 150 }).svg);
    // phone with the message
    const ln = r.m.length, z = fit(r.m, 84, 690, 'j', 800), bh = ln * z * 1.2 + 64, y0 = 640;
    s += G(at(510, 620 + 420 * (1 - outCubic(q / .25)), 1, 0), G(at(-510, -620), R(90, y0, 840, 500, 56, C.ink) + R(112, y0 + 22, 796, 456, 40, C.n1) + R(112, y0 + 22, 796, 84, 40, C.greenD) + R(112, y0 + 70, 796, 40, 0, C.greenD) + E(168, y0 + 66, 27, 27, C.sun, 6) + T(212, y0 + 85, 'FARM JOB', { size: 54 }) + T(878, y0 + 82, 'Example', { size: 32, f: 'j', wt: 700, anchor: 'end', ls: 0 })
      + G('', P(`M162 ${y0 + 150 + bh - 40} L128 ${y0 + 150 + bh + 18} L214 ${y0 + 150 + bh - 10}Z`, '#fff', 8) + R(146, y0 + 136, 730, bh, 40, '#fff', 8) + R(168, y0 + 150 + bh - 46, 60, 22, 0, '#fff') + r.m.map((l, i) => T(182, y0 + 136 + 32 + z * .9 + i * z * 1.2, l, { size: z, f: 'j', wt: 800, fill: C.ink, ls: 0 })).join(''))));
    if (!rev) s += R(80, 1190, 860, 40, 20, C.ink) + R(89, 1199, 842 * (1 - clamp(q / REV)), 22, 11, q > REV - .6 ? C.yellow : C.cream);
    else s += G(at(510, 1206, pop(q, REV + .1, .22), -1), chip(0, 0, r.r, { size: fit([r.r], 76, 770), f: 'a', fill: C.cream, col: C.ink, sw: 11, padX: 36, h: 132 }));
    return s;
  }
  s = paddock(t, C.teal, C.tealL) + hd('Illustration') + block(['HOW MANY', '*DID YOU GET?*'], 300, { ...O, size: 220 }).svg + judges(t, [1, 1], true, 9);
  s += [0, 1, 2, 3, 4, 5].map(i => G(at(150 + i * 144, 980 - 26 * abs(sin(t * 7 - i * .5)), pop(t - TQ, .05 + i * .06, .2), -5 + i * 2), R(-60, -84, 120, 168, 22, i === 5 ? C.yellow : C.cream, 11) + T(0, 46, String(i), { size: 130, fill: C.ink, anchor: 'middle', chk: false }))).join('');
  return s + endCard(t, T_CTA, CTA);
}
