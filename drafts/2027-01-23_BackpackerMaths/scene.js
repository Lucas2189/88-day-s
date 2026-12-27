// Backpacker maths: saves $13, spends $399
const T0 = 1.35, RD = 1.95, T_SKY = T0 + 3 * RD, T_TIP = T_SKY + 2.7, T_CTA = T_TIP + 2.5, DUR = 16.9;
const CTA = ['COSTS *$0*: EAZY88.', 'TRACK YOUR WORK DAYS.'];
const price = (x, y, p, rot, t) => G(at(x, y, 1, rot + 4 * sin(t * 5)), P('M-130 0 L-78 -72 L130 -72 L130 72 L-78 72Z', C.yellow, 11) + E(-82, 0, 13, 13, C.ink) + T(26, 40, p, { size: 112, fill: C.ink, anchor: 'middle', chk: false }));
const avo = t => G(at(0, 0, 1.25, 6 * sin(t * 4)), P('M0 -170 Q58 -160 84 -50 Q140 40 92 116 Q56 168 0 168 Q-56 168 -92 116 Q-140 40 -84 -50 Q-58 -160 0 -170Z', C.greenD, 11) + P('M0 -138 Q40 -130 62 -40 Q108 40 70 100 Q42 138 0 138 Q-42 138 -70 100 Q-108 40 -62 -40 Q-40 -130 0 -138Z', C.sun) + E(0, 58, 54, 54, '#8A5A3C', 9) + E(-16, 40, 12, 9, '#C98A52') + E(-26, -40, 7, 9, C.ink) + E(26, -40, 7, 9, C.ink) + P('M-14 -16 Q0 -2 14 -16', 'none', 7));
const washer = t => G(at(0, 0, 1.15, 2 * sin(t * 40)), R(-150, -190, 300, 380, 26, C.cream, 12) + R(-150, -190, 300, 84, 26, C.n3, 12) + E(96, -148, 18, 18, C.primary, 7) + R(-120, -166, 120, 36, 8, C.ink) + E(0, 34, 112, 112, C.n3, 11) + E(0, 34, 84, 84, C.teal, 9) + G(at(0, 34, 1, t * 300), P('M-50 -10 Q-20 -60 30 -40 Q60 -10 30 30 Q-10 60 -44 30Z', C.primary, 8) + P('M-10 10 L40 34', 'none', 9, C.cream)));
const sink = t => R(-330, 60, 660, 40, 14, '#CFC4B4', 11) + P('M-250 96 L250 96 L210 250 Q200 272 170 272 L-170 272 Q-200 272 -210 250Z', '#fff', 12) + limb([[170, 64], [170, -120], [40, -120], [40, -66]], '#9A9184', 30, 9) + [0, 1, 2].map(i => { const p = (t * 1.8 + i / 3) % 1; return E(40, lerp(-46, 40, p), 9, 14, C.tealL, 5); }).join('') + [...Array(11)].map((_, i) => E(-200 + i * 40, 58 - 16 * abs(sin(t * 3 + i * 1.7)), 30 + (i % 3) * 7, 30 + (i % 3) * 7, '#fff', 7, C.tealL)).join('') + G(at(-60, -36 + 34 * sin(t * 9), 1, 10 * sin(t * 9)), P('M-34 -96 L26 -96 L26 -6 Q70 10 76 40 Q70 62 30 56 L-24 40 Q-36 34 -34 10Z', C.green, 10) + L([[-34, -70], [26, -70]], C.cream, 11));
function bus(x, y, s, t) { return G(at(x, y + 3 * sin(t * 30), s), R(-330, -270, 660, 230, 34, C.teal, 12) + R(-330, -100, 660, 26, 0, C.cream) + [-270, -130, 10, 150].map(k => R(k, -236, 110, 104, 16, C.bg, 8)).join('') + [-215, -75, 65].map((k, i) => G(at(k, -172, .42), pal(0, 0, 1, { style: ['bob', 'curly', 'beard'][i], hair: ['#5E3A26', C.pdark, C.yellow][i], mood: 'happy' }))).join('') + [-200, 200].map(k => E(k, -36, 50, 50, C.ink) + E(k, -36, 20, 20, C.cream)).join('') + T(-60, -8 - 40, '', { chk: false })); }
const tot = (t, a, l, v, col = C.cream) => G(at(510, 1320, t < a ? 1 : 1 + .1 * Math.exp(-(t - a) * 9)), R(-300, -56, 600, 112, 20, col, 10) + T(-262, 24, l, { size: 60, fill: C.ink }) + T(262, 28, v, { size: 78, fill: col === C.cream ? C.greenD : C.ink, anchor: 'end' }));
const IT = [
  { h: '$4 AVOCADO', q: ['“ROBBERY.”'], bg: C.greenD, sv: '$4', mood: 'scream' },
  { h: '$6 LAUNDRY', q: ["“I'LL WASH IT", 'IN THE SINK.”'], bg: C.teal, sv: '$10', mood: 'smug' },
  { h: '$3 BUS', q: ["“IT'S ONLY A", '2-HOUR WALK.”'], bg: C.sunset, sv: '$13', mood: 'smug' },
];
const quote = (l, q, a, y = 1010) => { const sz = l.length > 1 ? 96 : fit(l, 150, 770), h = l.length * sz * 1.14 + 46, ww = Math.max(...l.map(x => tw(x, sz))) + 80; return q < a ? '' : G(at(510, y, pop(q, a, .22), -2), R(-ww / 2, -h / 2, ww, h, 30, C.cream, 11) + l.map((x, i) => T(0, -h / 2 + 23 + sz * (.95 + i * 1.14), x, { size: sz, fill: C.ink, anchor: 'middle' })).join('')); };
const parach = (t, x, y, s) => G(at(x, y, s, 5 * sin(t * 3)), [-190, -70, 70, 190].map(k => L([[k, 0], [k * .16, 250]], C.ink, 6)).join('') + P('M-240 10 Q-230 -190 0 -196 Q230 -190 240 10 Q200 -30 150 4 Q110 -30 74 4 Q36 -30 0 4 Q-36 -30 -74 4 Q-110 -30 -150 4 Q-200 -30 -240 10Z', C.primary, 12) + P('M-74 4 Q-70 -130 0 -196 Q70 -130 74 4 Q36 -30 0 4 Q-36 -30 -74 4Z', C.yellow, 10));
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA);
  const HD = o => header('EAZY88 · BACKPACKER LIFE', o ?? true, 'Illustration · made-up prices'); let s = '';
  const H1 = { size: 200, out: C.ink, ow: 26, hi: C.yellow, lh: 1.08 };
  if (t < T0) {
    s = R(0, 0, W, H, 0, C.primary) + rays(510, 1100, 1800, 16, C.sun, t * .2, .24) + HD() + block(['BACKPACKER', '*MATHS.*'], 306, { ...H1, size: 236 }).svg;
    const ops = ['+', '−', '×', '÷', '=', '$']; s += ops.map((o, i) => G(at(150 + (i % 3) * 360, 900 + Math.floor(i / 3) * 230 + 26 * sin(t * 6 + i), 1, 16 * sin(t * 5 + i * 1.4)), T(0, 90, o, { size: o === '$' ? 200 : 300, fill: [C.cream, C.yellow, C.greenL][i % 3], out: C.ink, ow: 22, anchor: 'middle', chk: false }))).join('');
    return s + G(at(510, 1500, 1.7), you(0, 0, 1, { mood: 'smug', look: [.6 * sin(t * 6), -.6], blink: blinkAt(t, 1.2), t }));
  }
  if (t < T_SKY) {
    const k = Math.min(2, Math.floor((t - T0) / RD)), I = IT[k], q = t - T0 - k * RD;
    s = R(0, 0, W, H, 0, k ? IT[k - 1].bg : C.primary) + `<circle cx="510" cy="860" r="${(1700 * outCubic(q / .28)).toFixed(0)}" fill="${I.bg}"/>` + rays(510, 860, 1800, 16, C.cream, t * .14, .1);
    if (k === 0) s += G(at(420, 780, Math.max(.001, pop(q, .02, .26)) * .92), avo(t)) + G(at(740, 700, Math.max(.001, pop(q, .14, .22))), price(0, 0, '$4', 8, t));
    if (k === 1) s += q < .78 ? G(at(420, 770, Math.max(.001, pop(q, .02, .26)) * .86), washer(t)) + G(at(760, 700, Math.max(.001, pop(q, .14, .22))), price(0, 0, '$6', 8, t)) : G(at(510, 720, pop(q, .78, .22) * .92), sink(t));
    if (k === 2) { s += E(860, 640, 80, 80, C.yellow, 11) + R(0, 1000, W, 930, 0, '#C96A3B') + R(0, 995, W, 10, 0, C.ink) + R(0, 1030, W, 150, 0, '#4A443C') + [0, 1, 2, 3, 4].map(i => R(((i * 280 - q * 500) % 1400 + 1400) % 1400 - 200, 1096, 130, 14, 5, C.sun)).join('') + bus(lerp(-420, 1650, clamp(q / 1.5)), 1050, 1, t) + G(at(700, 690, Math.max(.001, pop(q, .1, .22))), price(0, 0, '$3', 8, t)); }
    s += quote(I.q, q, k === 1 ? .82 : k === 2 ? .7 : .55, k === 2 ? 1085 : k ? 1095 : 1075);
    if (k === 2) { s += youWalk(480, 1890, .96, { t, walk: 1, mood: q > 1.2 ? 'worry' : 'smug' }) + [0, 1].map(i => { const p = (t * 1.6 + i / 2) % 1; return E(410 - 40 * p - i * 20, 1470 + 60 * p, 9, 13, C.tealL, 6); }).join(''); }
    else s += you(510, 1580, 1.4, { mood: q > (k ? .8 : .5) ? I.mood : 'flat', look: [0, -1], blink: blinkAt(t, 1.9), t });
    s += HD(k !== 2) + block([I.h], 306, H1).svg + tot(q, .45, 'SAVED SO FAR', q > .45 ? I.sv : ['$0', '$4', '$10'][k]);
    return s;
  }
  if (t < T_TIP) {
    const q = t - T_SKY, y = 900 + 14 * sin(t * 5);
    s = `<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.teal}"/><stop offset="1" stop-color="${C.tealL}"/></linearGradient></defs>` + R(0, 0, W, H, 0, 'url(#sk)');
    for (let i = 0; i < 7; i++) { const Y = 2050 - ((t * 900 + i * 337) % 2300), X = (i * 283) % 1080; s += E(X, Y, 90, 34, '#fff') + E(X + 60, Y - 26, 60, 40, '#fff') + E(X - 50, Y - 16, 50, 30, '#fff'); }
    for (let i = 0; i < 9; i++) { const Y = 1950 - ((t * 1700 + i * 263) % 2100), X = 60 + (i * 197) % 1000; s += L([[X, Y], [X, Y + 130]], 'rgba(255,255,255,.5)', 7); }
    s += G(at(510, y - 40, .8 * (.001 + pop(q, 0, .25))), parach(t, 0, -170, 1.15) + G(at(0, 120, 1.05, 6 * sin(t * 7)), limb([[-60, 170], [-190, 60 + 24 * sin(t * 22)]], C.green, 44, 9) + limb([[60, 170], [190, 60 + 24 * cos(t * 22)]], C.green, 44, 9) + E(-196, 48 + 24 * sin(t * 22), 27, 26, C.cream, 8) + E(196, 48 + 24 * cos(t * 22), 27, 26, C.cream, 8) + limb([[-34, 330], [-70, 430]], '#6B6155', 46, 9) + limb([[34, 330], [70, 430]], '#6B6155', 46, 9) + P('M-84 130 Q0 96 84 130 L70 350 Q0 372 -70 350Z', C.green, 10) + head(0, 20, 1, { mood: 'scream', look: [0, .5], t }) + R(-66, -10, 132, 48, 22, 'rgba(251,184,23,.55)', 8)));
    s += HD() + block(['$399 SKYDIVE'], 306, H1).svg + quote(["“I'M ONLY HERE ONCE.”"], q, .5, 1150);
    if (q > 1.35) s += stampMark(q, 1.35, 705, 640, 'APPROVED', C.greenD, { size: 100, rot: 8 });
    return s + (q < 1.55 ? tot(q, 0, 'SAVED SO FAR', '$13') : tot(q, 1.55, 'JUST SPENT', '$399', C.yellow));
  }
  const q = t - T_TIP; s = R(0, 0, W, H, 0, C.tealL) + `<circle cx="510" cy="900" r="${(1700 * outCubic(q / .28)).toFixed(0)}" fill="${C.sun}"/>` + rays(510, 1000, 1800, 16, C.cream, t * .1, .5) + HD(false);
  s += block(['GIVE “ONLY HERE ONCE”', 'ITS OWN *WEEKLY BUDGET.*'], 306, { size: 130, fill: C.ink, hi: C.primary, lh: 1.14 }).svg;
  const jar = (x, lab, col, n, a) => { let j = `<clipPath id="j${n}"><rect x="-150" y="-250" width="300" height="500" rx="50"/></clipPath>` + R(-150, -250, 300, 500, 50, 'rgba(255,255,255,.65)', 12); const lv = 60 + 340 * smooth(prog(q, a, 1.3)); j += `<g clip-path="url(#j${n})">` + R(-150, 250 - lv, 300, lv + 10, 0, col) + [...Array(5)].map((_, i) => E(-110 + i * 55, 250 - lv, 34, 14, C.yellow, 6)).join('') + '</g>' + R(-150, -250, 300, 500, 50, 'none', 12) + R(-166, -274, 332, 44, 18, C.n3, 11); for (let i = 0; i < 4; i++) { const p = prog(q, a + i * .28, .34); if (p > 0 && p < 1) j = G(at(-30 + i * 22, lerp(-440, -230, p * p)), E(0, 0, 36, 36, C.yellow, 8) + T(0, 20, '$', { size: 52, fill: C.ink, anchor: 'middle', chk: false })) + j; } const zz = fit(lab, 58, 220); return G(at(x, 960, Math.max(.001, pop(q, a - .3, .28))), j + R(-118, 8, 236, 30 + lab.length * zz * 1.14, 18, C.cream, 9) + lab.map((l, i) => T(0, 8 + 15 + zz * (.92 + i * 1.12), l, { size: zz, fill: C.ink, anchor: 'middle' })).join('')); };
  s += jar(290, ['FOOD', 'BED', 'FUEL'], C.greenL, 1, .35) + jar(730, ['ONLY', 'HERE', 'ONCE'], C.orange, 2, .6);
  s += you(510, 1590, 1.4, { mood: 'happy', look: [.7 * sin(t * 3), -.9], blink: blinkAt(t, 1.8), t });
  return s + endCard(t, T_CTA, CTA);
}
