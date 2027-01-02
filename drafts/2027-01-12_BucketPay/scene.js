// Paid per bucket? There's still a minimum for the day (worked example, no app screen)
const A = k => VO[k][0];
const T_CTA = A('p07') - .1, DUR = Math.round((VO_END + 1.3) * 30) / 30;
const CTA = ['COUNT YOUR BUCKETS.', '*TRACK YOUR DAYS.*'], O = { size: 200, out: C.ink, ow: 26, hi: C.yellow, lh: 1.09 };
const MIN = 257.44, BK = 150, UP = 107.44, usd = v => '$' + v.toFixed(2);
const X0 = 480, X1 = 760, Y0 = 1190, PX = 1.62, Yv = v => Y0 - v * PX; // pay bar: 1.62 px per dollar
function orchard(t) {
  let s = `<defs><linearGradient id="ok" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.sunset}"/><stop offset=".62" stop-color="${C.sun}"/></linearGradient></defs>` + R(0, 0, W, 1480, 0, 'url(#ok)') + rays(860, 1000, 1700, 16, C.cream, t * .06, .2);
  s += R(0, 1420, W, 600, 0, C.greenD) + R(0, 1416, W, 9, 0, C.ink); for (let i = -7; i <= 7; i++) s += P(`M${540 + i * 40} 1424 L${540 + i * 40 + 18} 1424 L${540 + i * 210 + 90} 1920 L${540 + i * 210 - 20} 1920Z`, C.green);
  return s;
}
const orange = (x, y, r = 30) => E(x, y, r, r, C.sunset, 8) + P(`M${x} ${y - r} q10 -18 26 -16 q-4 16 -26 16Z`, C.leaf, 5) + E(x - r * .3, y - r * .3, r * .18, r * .14, C.cream);
const tree = (x, y, s, t) => G(at(x, y, s), R(-34, -60, 68, 240, 16, '#8A5A3C', 11) + [[-130, -150, 120], [130, -150, 120], [0, -250, 150], [0, -120, 130]].map(c => E(c[0], c[1], c[2] + 9, c[2] * .86 + 9, C.ink)).join('') + [[-130, -150, 120], [130, -150, 120], [0, -250, 150], [0, -120, 130]].map(c => E(c[0], c[1], c[2], c[2] * .86, C.green)).join('') + [[-170, -170], [-90, -90], [-40, -260], [60, -310], [40, -150], [150, -200], [180, -110]].map((p, i) => orange(p[0], p[1] + 4 * sin(t * 3 + i), 27)).join(''));
const bucket = (x, y, s, full = 1, r = 0) => G(at(x, y, s, r), (full ? [[-62, -76], [-4, -90], [56, -76], [-34, -112], [28, -116]].map(p => orange(p[0], p[1], 34)).join('') : '') + P('M-116 -66 L116 -66 L88 110 L-88 110Z', '#CFC4B4', 12) + R(-128, -84, 256, 34, 15, '#EDE6DA', 11) + P('M-104 -84 Q-90 -6 0 0 Q90 -6 104 -84', 'none', 8) + P('M-98 22 L98 22', 'none', 7, '#A79C8F'));
const coin = (x, y, r = 40, rot = 0) => G(at(x, y, 1, rot), E(0, 0, r, r, C.yellow, 9) + T(0, r * .42, '$', { size: r * 1.2, fill: C.pdark, anchor: 'middle', chk: false }));
// stacked pay bar with the daily minimum as a dashed line
function bar(t, v, o = {}) {
  const { line = 0, top = 0 } = o, hv = Math.max(0, v) * PX; let s = R(X0 - 90, Y0, X1 - X0 + 180, 20, 8, C.ink) + R(X0, Yv(330), X1 - X0, Y0 - Yv(330), 24, 'rgba(20,17,13,.12)');
  s += `<clipPath id="bc"><rect x="${X0}" y="${Y0 - hv}" width="${X1 - X0}" height="${hv}"/></clipPath><g clip-path="url(#bc)">` + R(X0, Y0 - hv, X1 - X0, hv, 0, C.sunset); for (let r = 0; r < 8; r++) for (let c = 0; c < 5; c++) s += E(X0 + 30 + c * 56 + (r % 2) * 26, Y0 - 34 - r * 62, 25, 25, C.orange, 6); s += '</g>';
  if (top) { const h = top * PX; s += R(X0, Yv(BK) - h, X1 - X0, h, 0, C.greenL) + L([[X0, Yv(BK)], [X1, Yv(BK)]], C.ink, 9); }
  const tot = hv + top * PX; s += R(X0, Y0 - tot, X1 - X0, tot, 10, 'none', 12);
  if (line) { const w = 860 * outCubic(line); s += `<path d="M80 ${Yv(MIN)} h${w}" stroke="${C.ink}" stroke-width="22" stroke-linecap="round"/><path d="M80 ${Yv(MIN)} h${w}" stroke="${C.yellow}" stroke-width="10" stroke-dasharray="34 20" stroke-linecap="round"/>`; }
  return s;
}
function frame(t) {
  const caps = captions(t, Object.values(VO).map((c, i, a) => [i ? c[0] - .05 : 0, i + 1 < a.length ? Math.min(a[i + 1][0] - .05, c[1] + .5) : DUR, c[2]]), 1306);
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA, '', 1000) + caps;
  const hd = header('EAZY88 · BACKPACKER MATHS', false, 'Example'); let s;
  if (t < A('p02') - .1) { // hook
    const p = (t * 1.5) % 1; s = orchard(t) + tree(760, 1290, 1.16, t) + tree(150, 1330, .86, t + 1) + header('EAZY88 · BACKPACKER MATHS', false) + block(['PAID PER BUCKET?', "THERE'S A *MINIMUM.*"], 300, { ...O, size: 220 }).svg;
    s += [0, 1, 2].map(i => { const q = (t * 1.3 + i / 3) % 1; return orange(660 + 40 * i, lerp(1010, 1500, q * q), 32); }).join('') + bucket(700, 1640, 1.5) + you(270, 1640, 1.32, { mood: 'flat', look: [.9, -.6], blink: blinkAt(t, 2.1), t }) + limb([[390, 1900], [520, 1800], [560, 1640 + 8 * sin(t * 9)]], C.green, 46, 10) + E(566, 1628 + 8 * sin(t * 9), 34, 32, C.cream, 10);
  } else if (t >= A('p06') - .1) { // write it down, every day
    const q = t - A('p06') + .1, D = [['MON', '8 H'], ['TUE', '7.5 H'], ['WED', '9 H']]; s = R(0, 0, W, H, 0, C.teal) + rays(510, 960, 1800, 16, C.cream, t * .1, .09) + header('EAZY88 · BACKPACKER MATHS', true, 'Example') + block(['EVERY DAY:', '*WRITE YOUR HOURS*'], 300, O).svg;
    s += G(at(510, 940, Math.max(.001, pop(q, 0, .3)), -1.5), R(-360, -270, 720, 560, 30, '#fff', 13) + R(-360, -270, 720, 90, 30, C.primary, 13) + [-250, -125, 0, 125, 250].map(x => R(x - 11, -310, 22, 82, 10, '#CFC4B4', 8)).join('') + D.map(([d, h], i) => { const y = -50 + i * 130, a = .55 + i * .65, w = clamp((q - a) / .4); return L([[-310, y + 34], [310, y + 34]], C.n3, 5) + T(-300, y + 12, d, { size: 88, fill: '#6B6155' }) + `<clipPath id="wd${i}"><rect x="-60" y="${y - 90}" width="${(370 * w).toFixed(0)}" height="120"/></clipPath><g clip-path="url(#wd${i})">` + T(300, y + 12, h, { size: 96, fill: C.ink, anchor: 'end' }) + '</g>' + (w > 0 && w < 1 ? G(at(-40 + 350 * w, y - 20 + 10 * sin(t * 40), 1, 30), R(-15, -150, 30, 150, 6, C.yellow, 9) + P('M-15 0 L15 0 L0 34Z', C.cream, 8)) : ''); }).join(''));
    s += you(540, 1660, 1.3, { mood: 'happy', look: [0, -1], blink: blinkAt(t, 2.1), t });
  } else { // the bar
    const a3 = A('p03') - .1, a4 = A('p04') - .1, a5 = A('p05') - .1, T_B = A('p02') + .3, OB = { ...O, size: 156 }; s = orchard(t) + hd;
    const bk = BK * smooth(prog(t, T_B, 3.1)), up = t < a4 ? 0 : UP * smooth(prog(t, a4 + 1.5, 1.3)), more = t < a5 ? 0 : smooth(prog(t, a5 + .35, .9));
    s += (t < a3 ? block(['8 HOURS OF PICKING', 'YOUR BUCKETS: *$150*'], 300, OB) : t < a4 ? block(['8 H × $32.18', 'MINIMUM: *$257.44*'], 300, OB) : t < a5 ? block(['YOUR BOSS', '*TOPS YOU UP*'], 300, OB) : block(['BUCKETS WORTH MORE?', '*YOU GET MORE*'], 300, OB)).svg;
    s += t < a5 ? bar(t, bk, { line: t < a3 ? 0 : prog(t, a3 + .2, .5), top: up }) : bar(t, lerp(BK, 318, more), { line: 1 });
    const tag = (x, y, l, f, a, c = C.ink) => t < a ? '' : G(at(x, y, pop(t, a, .24)), chip(0, 0, l, { size: 62, f: 'a', fill: f, col: c, sw: 10, padX: 28 }));
    if (t < a5) s += tag(252, Yv(70), 'BUCKETS $150', C.orange, T_B + 2.5) + (t < a3 ? tag(236, Yv(232), '8 HOURS', C.cream, T_B + .5) : '');
    if (t >= a3 && t < a5) s += tag(236, Yv(MIN) - 74, 'MINIMUM', C.yellow, a3 + .6);
    if (t >= a4 && t < a5) s += tag(252, Yv(205) + 22, '+ $107.44', C.greenL, a4 + 2.2);
    if (t >= a5) s += tag(236, Yv(MIN) + 76, 'MINIMUM', C.yellow, a5 - 1) + tag(252, Yv(318) - 4, 'YOUR PAY', C.orange, a5 + 1.0);
    if (between(t, a4 + 1.2, a4 + 3.1)) for (let i = 0; i < 5; i++) { const p = ((t - a4) * 1.9 + i / 5) % 1; s += p < .9 ? coin(lerp(900, 640, p), lerp(960, Yv(BK + up) - 30, p) - 150 * sin(p * PI), 40, p * 300) : ''; }
    const bs = t >= a4 && t < a5; s += bucket(160, 1700, 1.0, 1, 2 * sin(t * 3)) + you(bs ? 400 : 560, 1650, 1.26, { mood: t < T_B + 2.9 ? 'flat' : t < a4 ? (t < a3 + .6 ? 'worry' : 'smug') : 'happy', look: [.3, -1], blink: blinkAt(t, 2.1), t });
    if (bs) s += G(at(lerp(1300, 800, outCubic((t - a4) / .4)), 1650, 1.05), boss(0, 0, 1, { t, talk: t < a4 + 1.6 ? 1 : 0, look: [-.9, -.3], blink: blinkAt(t, 2.4) }));
    const F = 'Adult casual, level 1, Horticulture Award'; s += R(510 - tw(F, 30, 'j', 700, 0) / 2 - 24, 1368, tw(F, 30, 'j', 700, 0) + 48, 50, 25, C.ink) + T(510, 1404, F, { size: 30, f: 'j', wt: 700, anchor: 'middle', ls: 0, chk: false });
  }
  return s + endCard(t, T_CTA, CTA, '', 1000) + caps;
}
