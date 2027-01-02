// POV: you move to a town of 312 people (humour, no facts; the town is invented)
const T_SHOP = 2.3, T_HOW = 4.0, T_PUB = 5.5, T_SIGN = 8.3, T_313 = 9.35, T_CTA = 11.2, DUR = 14;
const CTA = ["SEND IT TO A MATE WHO'S", '*IN THE MIDDLE OF NOWHERE.*'], O = { size: 200, out: C.ink, ow: 26, hi: C.yellow, lh: 1.09 }, H0 = 'EAZY88 · SMALL TOWN LIFE';
const WOOD = '#8A5A3C';
function sign(x, y, s, n, t, o = {}) {
  const { sw = 0, wet = 0 } = o; return G(at(x, y, s), [-260, 260].map(k => R(k - 20, 40, 40, 560, 8, WOOD, 11)).join('') + G(at(0, 0, 1, sw), R(-410, -270, 820, 470, 34, C.greenD, 15) + R(-384, -244, 768, 418, 22, 'none', 8, C.cream) + T(0, -146, 'WELCOME TO THE', { size: 66, anchor: 'middle', fill: C.sun }) + T(0, -38, 'MIDDLE OF NOWHERE', { size: fit(['MIDDLE OF NOWHERE'], 104, 720), anchor: 'middle' }) + T(-150, 124, 'POP.', { size: 120, anchor: 'middle', fill: C.cream }) + R(10, 12, 300, 134, 16, C.cream, 9) + n + (wet ? P('M60 146 L60 178 M170 146 L170 190 M240 146 L240 170', 'none', 11, C.primary) : '')));
}
const num = (s, col = C.ink, x = 160) => T(x, 126, s, { size: 132, anchor: 'middle', fill: col });
// shopkeeper / publican: the same older local, drawn with the dorm-mate kit
const local = (x, y, s, t, o = {}) => G(at(x, y, s), P('M-150 420 Q-156 150 -76 112 L76 112 Q156 150 150 420Z', o.top ?? C.tealL, 10) + R(-28, 70, 56, 60, 18, C.cream, 8) + P('M-78 150 L78 150 L92 420 L-92 420Z', C.cream, 9) + pal(0, 0, 1, { t, style: o.style ?? 'bun', hair: o.hair ?? '#CFC4B4', mood: o.talk ? 'happy' : 'smug', look: o.look ?? [-.8, 0], blink: blinkAt(t, 2.2) }) + (o.style === 'beard' ? '' : E(-30, 0, 25, 25, 'none', 7) + E(30, 0, 25, 25, 'none', 7) + L([[-6, 0], [6, 0]], C.ink, 7)));
const milk = (x, y, s, r = 0) => G(at(x, y, s, r), P('M-54 -70 L-34 -116 L34 -116 L54 -70 L54 90 L-54 90Z', '#fff', 11) + R(-54, -30, 108, 66, 0, C.tealL, 9) + T(0, 22, 'MILK', { size: 48, fill: C.ink, anchor: 'middle', chk: false }) + L([[-54, -70], [54, -70]], C.ink, 9) + R(-24, -138, 48, 26, 8, C.primary, 8));
function shop(t) { // general store shelves
  let s = R(0, 0, W, H, 0, C.sunset) + rays(510, 900, 1800, 16, C.sun, t * .08, .2); const r = rnd(12);
  for (const y of [960, 1180]) { for (let i = 0; i < 9; i++) { const X = 40 + i * 122, h = 80 + 50 * r(), c = [C.primary, C.leaf, C.yellow, C.tealL, C.cream][Math.floor(r() * 5)]; s += i % 3 === 1 ? E(X + 40, y - 44, 38, 44, c, 9) : R(X, y - h, 76, h, 10, c, 9); } s += R(-20, y, W + 40, 26, 6, WOOD, 10); }
  return s;
}
function pub(t) {
  let s = R(0, 0, W, H, 0, C.pdark) + rays(510, 800, 1800, 16, C.orange, t * .08, .14);
  for (const [x, c] of [[200, C.yellow], [510, C.sun], [820, C.yellow]]) s += L([[x, 470], [x, 590]], C.ink, 9) + G(at(x, 620, 1, 4 * sin(t * 2 + x)), P('M-66 36 Q-60 -36 0 -36 Q60 -36 66 36Z', C.greenD, 10) + E(0, 44, 26, 22, c, 8)) + E(x, 700, 150, 110, 'rgba(252,217,168,.12)');
  return s;
}
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA);
  let s;
  if (t < T_SHOP) { // you arrive in the van
    const x = lerp(-60, 300, outCubic(t / 1.5)), go = t < 1.5; s = outback(t, t * 220, 1420, { sx: 820, sy: 760 });
    s += sign(600, 940, .84, num('312'), t, { sw: .8 * sin(t * 3) }) + van(x + 90, 1620 + (go ? 4 * sin(t * 30) : 0), .94, { dist: x * 1.2, id: 'vt', win: ['', G(at(0, 40, .58), kevin(0, 0, 1, { t, look: [.6, 0], pack: false })), G(at(0, 26, .62), head(0, 0, 1, { mood: 'happy', look: [.9, -.3], blink: blinkAt(t, 1.9) }))] });
    return s + header(H0, false) + block(['POV: YOU MOVE TO A', 'TOWN OF *312 PEOPLE*'], 300, { ...O, size: 190 }).svg;
  }
  if (t < T_PUB) { // general store, 10 minutes later
    const q = t - T_SHOP, how = t >= T_HOW; s = shop(t) + header(H0, false) + block(['10 MINUTES LATER'], 300, { ...O, size: 170 }).svg;
    s += local(770, 1440, 1.25, t, { talk: !how }) + R(-20, 1700, W + 40, 50, 14, '#C98A52', 12) + R(0, 1750, W, 200, 0, WOOD, 12) + milk(560, 1610, .9) + you(270, 1480, 1.3, { mood: how ? 'scream' : 'happy', look: [.9, 0], blink: blinkAt(t, 1.8), t });
    s = s.replace(/$/, '') + R(-20, 1700, W + 40, 50, 14, '#C98A52', 12) + R(0, 1750, W, 200, 0, WOOD, 12) + milk(560, 1610, .9);
    return s + (q > .25 ? bubble(540, 860, ["“Oh! You're the one", 'with the *orange van!*”'], 760, 1240, { size: 74 }) : '') + (how ? G(at(0, 0), bubble(290, 1150, ['“…how?”'], 280, 1300, { size: 72, fill: C.greenL })) : '');
  }
  if (t < T_SIGN) { // the pub already knows
    const q = t - T_PUB; s = pub(t) + header(H0) + block(['1 HOUR LATER, *AT THE PUB*'], 300, { ...O, size: 180 }).svg;
    s += local(790, 1500, 1.22, t, { style: 'beard', hair: WOOD, top: C.primary, talk: between(q, .2, 1.3) }) + local(520, 1430, .92, t + 1, { style: 'curly', hair: '#CFC4B4', top: C.leaf, look: [-.7, .1], talk: q > 1.45 }) + you(230, 1520, 1.26, { mood: q > 1.5 ? 'scream' : 'worry', look: [.9, -.1], blink: blinkAt(t, 1.8), t });
    s += R(-20, 1740, W + 40, 48, 14, '#C98A52', 12) + R(0, 1788, W, 160, 0, WOOD, 12) + [430, 660].map((x, i) => G(at(x, 1690, .62), P('M-58 -70 L50 -70 L42 86 L-50 86Z', C.yellow, 13) + [[-46, -76, 24], [-8, -88, 30], [34, -76, 24]].map(c => E(c[0], c[1], c[2], c[2] * .8, '#fff', 9)).join('') + R(-52, -66, 98, 22, 0, '#fff'))).join('');
    return s + (q > .2 ? bubble(520, 940, ['“Heard you bought milk.”'], 800, 1290, { size: 64 }) : '') + (q > 1.45 ? G(at(0, 0), bubble(430, 1130, ['“*Full cream.* Nice.”'], 520, 1270, { size: 64, fill: C.greenL })) : '');
  }
  // the next morning: population 313
  const q = t - T_SIGN, done = t >= T_313, pr = prog(t, T_SIGN + .35, .65); s = outback(t, 0, 1420, { sx: 200, sy: 700, id: 'o2' });
  const nn = `<clipPath id="nw"><rect x="18" y="18" width="${(286 * pr).toFixed(0)}" height="124"/></clipPath>` + (pr < 1 ? num('312', '#A79C8F') : '') + `<g clip-path="url(#nw)">` + R(18, 18, 286, 124, 10, C.cream) + num('313', C.primary) + '</g>';
  s += sign(510, 900, 1.02, nn, t, { wet: pr > .9 ? 1 : 0 });
  s += local(800, 1560, 1.16, t, { look: [-.5, -.9], talk: done }) + (q < 1.15 ? limb([[700, 1740], [690 + 60 * pr, 1400], [560 + 300 * pr, 1120 + 14 * sin(t * 30)]], C.tealL, 42, 10) + G(at(560 + 300 * pr, 1080 + 14 * sin(t * 30), 1, -20), R(-14, 0, 28, 96, 8, WOOD, 8) + R(-34, -46, 68, 54, 8, '#CFC4B4', 8) + R(-34, -74, 68, 34, 10, C.primary, 8)) : '');
  s += you(270, 1590, 1.3, { mood: done ? 'happy' : 'flat', look: [.3, -1], blink: blinkAt(t, 1.8), t }) + (done ? kevin(540, 1740, .5, { t, look: [0, -1], mood: 'happy', wave: 1 }) : '');
  s += header(H0, false) + block(done ? ["YOU'RE A LOCAL NOW"] : ['THE NEXT MORNING'], 300, { ...O, size: 170 }).svg;
  return s + endCard(t, T_CTA, CTA);
}
