// Farm slang test: 5 words before your first shift (A or B)
const T0 = 1.9, RD = 3.05, REV = 1.8, TQ = T0 + 5 * RD, T_CTA = TQ + 1.6, DUR = 22.9;
const CTA = ["5/5? YOU'RE HIRED.", '*TRACK YOUR WORK DAYS.*'];
function cow(x, y, s, t, i) {
  const a = sin(t * 9 + i * 2), leg = (X, k) => R(X + 16 * k * a - 13, -10 - 4 * abs(a), 26, 84, 8, C.cream, 8) + R(X + 16 * k * a - 13, 56 - 4 * abs(a), 26, 20, 5, C.ink);
  let b = leg(-104, 1) + leg(66, -1) + P(`M-150 -70 Q-196 -40 -182 ${20 + 8 * a}`, 'none', 9) + leg(-70, -1) + leg(100, 1) + R(-150, -110, 290, 130, 50, C.cream, 10) + P('M-110 -106 Q-60 -116 -46 -70 Q-70 -28 -116 -50 Q-140 -80 -110 -106Z M20 -106 Q80 -112 92 -72 Q70 -40 30 -52 Q4 -76 20 -106Z M-20 18 Q-10 -24 30 -8 Q46 8 36 18Z', C.ink) + E(-52, 22, 34, 20, C.orange, 8);
  b += G(at(168, -112 + 6 * a, 1, 6 * a), P('M-46 -34 L-86 -52 L-64 -10Z M46 -34 L86 -52 L64 -10Z', C.cream, 8) + L([[-28, -44], [-38, -74]], C.sun, 13) + L([[28, -44], [38, -74]], C.sun, 13) + R(-46, -48, 92, 116, 38, C.cream, 10) + P('M-44 -20 Q-46 -46 -10 -46 Q-4 -14 -30 0Z', C.ink) + E(-20, -8, 8, 10, C.ink, 4, '#fff') + E(20, -8, 8, 10, C.ink) + R(-42, 24, 84, 48, 24, C.orange, 9) + E(-16, 46, 6, 8, C.ink) + E(16, 46, 6, 8, C.ink));
  return G(at(x, y - 8 * abs(a), s), b);
}
const flame = (t, x, y, z = 1) => [[-60, .8, 0], [60, .8, 2], [0, 1.2, 1]].map(([dx, k, p]) => G(at(x + dx * z, y, k * z), P(`M-44 6 Q-56 -50 ${-10 + 8 * sin(t * 12 + p)} ${-100 - 12 * sin(t * 15 + p)} Q0 -54 24 -70 Q54 -30 40 6Z`, C.sunset, 8) + P(`M-22 6 Q-26 -28 ${4 * sin(t * 14 + p)} -56 Q28 -24 20 6Z`, C.yellow))).join('') + G(at(x, y + 8, z), limb([[-104, 12], [104, -4]], '#8A5A3C', 24, 8) + limb([[-104, -4], [104, 12]], '#8A5A3C', 24, 8));
const ART = {
  guy: t => G(at(0, 20, .92), P('M-150 220 Q-150 110 -70 96 L70 96 Q150 110 150 220Z', C.primary, 9) + pal(0, 0, 1, { t, style: 'short', mood: 'happy', blink: blinkAt(t, 1.6) }) + G(at(40, 122, 1, 6), R(-66, -34, 132, 70, 10, C.cream, 7) + T(0, 20, 'BILLY', { size: 50, fill: C.ink, anchor: 'middle', chk: false }))),
  pot: t => limb([[-130, 128], [-20, -150]], '#8A5A3C', 14, 7) + limb([[130, 128], [20, -150]], '#8A5A3C', 14, 7) + flame(t, 0, 122, .8) + G(at(0, -30 + 2 * sin(t * 30)), P('M-64 -48 Q0 -128 64 -48', 'none', 9) + R(-70, -48, 140, 104, 16, '#8C7F6F', 9) + R(-76, -56, 152, 20, 9, '#CFC4B4', 8) + [0, 1, 2].map(i => { const p = (t * 1.1 + i / 3) % 1; return G('', E(-30 + i * 30 + 10 * sin(p * 8), -70 - 80 * p, 12 + 14 * p, 12 + 14 * p, '#fff'), .8 * (1 - p)); }).join('')),
  bread: t => G(at(0, 30, 1, 2 * sin(t * 3)), E(0, 92, 164, 24, '#8A5A3C', 9) + P('M-146 82 Q-158 -62 0 -72 Q158 -62 146 82 Q0 106 -146 82Z', '#C98A52', 11) + P('M-104 30 Q-90 -34 0 -42 Q90 -34 104 30 Q0 50 -104 30Z', '#E0A867') + L([[-52, -40], [46, 44]], '#FCD9A8', 13) + L([[52, -40], [-46, 44]], '#FCD9A8', 13) + [-60, 0, 60].map((k, i) => { const p = (t * .9 + i / 3) % 1; return G('', P(`M${k} ${-92 - 40 * p} q14 -16 0 -32 q-14 -16 0 -32`, 'none', 9, '#fff'), .9 * (1 - p)); }).join('')),
  wet: t => G(at(0, -20, 1, 3 * sin(t * 4)), L([[-190, -112], [190, -112]], C.ink, 7) + P('M-60 -104 L-150 -58 L-118 10 L-82 -8 L-82 116 L82 116 L82 -8 L118 10 L150 -58 L60 -104 Q0 -66 -60 -104Z', C.tealL, 11) + [-90, 74].map(k => R(k, -130, 16, 40, 5, C.yellow, 6)).join('')) + [0, 1, 2, 3].map(i => { const p = (t * 1.3 + i * .27) % 1; return G(at(-70 + i * 46, 104 + 60 * p, 1 - .4 * p), P('M0 -22 Q18 6 0 16 Q-18 6 0 -22Z', C.teal, 5)); }).join(''),
  style: t => G(at(0, 24, .92), P('M-150 220 Q-150 110 -70 96 L70 96 Q150 110 150 220Z', C.ink, 9) + P('M-50 100 Q0 200 50 100', 'none', 16, C.yellow) + E(0, 158, 22, 22, C.yellow, 7) + head(0, 0, 1, { mood: 'smug', t, rot: 4 * sin(t * 3) }) + G(at(0, 0, 1, 4 * sin(t * 3)), R(-66, -24, 58, 40, 12, C.ink) + R(8, -24, 58, 40, 12, C.ink) + L([[-10, -12], [10, -12]], C.ink, 9) + L([[-54, -12], [-40, -12]], '#fff', 5) + L([[20, -12], [34, -12]], '#fff', 5))),
  bed: t => R(-200, -190, 400, 340, 0, C.bg) + [[-130, -130], [-60, -160], [40, -120], [120, -156], [150, -70], [-160, -60], [-10, -90]].map((p, i) => E(p[0], p[1], 5 + 2 * sin(t * 5 + i), 5 + 2 * sin(t * 5 + i), C.cream)).join('') + R(-200, 84, 400, 80, 0, '#C96A3B') + P('M-168 110 L-168 50 Q-160 6 -96 10 L150 34 Q176 40 172 110Z', C.greenD, 10) + P('M-60 14 L150 34 Q176 40 172 110 L-40 110 Q-20 60 -60 14Z', C.leaf, 9) + G(at(-100, 24, .5, -20), head(0, 0, 1, { mood: 'sleep' })) + T(-20, -52 - 10 * sin(t * 2), 'Zzz', { size: 54, chk: false }),
  herd: t => R(-200, 40, 400, 120, 0, C.greenD) + [0, 1, 2].map(i => { const p = (t * 1.4 + i / 3) % 1; return G('', E(-150 + 30 * i - 30 * p, 100 - 30 * p, 14 + 26 * p, 12 + 22 * p, C.sun), 1 - p); }).join('') + cow(-44, 10, .56, t, 0) + cow(84, 78, .66, t, 1),
  sauce: t => G(at(0, 10, 1, 5 * sin(t * 5)), P('M-16 -150 L16 -150 L30 -84 L-30 -84Z', C.pdark, 9) + P('M-62 -40 Q-60 -84 -30 -84 L30 -84 Q60 -84 62 -40 L62 120 Q60 136 44 136 L-44 136 Q-60 136 -62 120Z', C.yellow, 11) + R(-62, -14, 124, 84, 0, C.cream, 8) + T(0, 46, 'MUSTARD', { size: 34, fill: C.ink, anchor: 'middle', chk: false })) + P(`M90 120 q30 -26 60 0 t40 4`, 'none', 16, C.yellow),
  cool: t => G(at(0, 30, .86), P('M-150 220 Q-150 110 -70 96 L70 96 Q150 110 150 220Z', C.teal, 9) + limb([[-120, 170], [-186, 60], [-110, -10]], C.cream, 40, 9) + limb([[120, 170], [186, 60], [110, -10]], C.cream, 40, 9) + pal(0, 0, 1, { t, style: 'curly', mood: 'smug', look: [.6 * sin(t * 3), 0] })) ,
  farmer: t => R(-200, 60, 400, 100, 0, C.yellow) + [-170, -130, 140, 176].map((x, i) => G(at(x, 130, .8, 5 * sin(t * 3 + i)), L([[0, 0], [0, -150]], '#C98A2C', 9) + [0, 1, 2, 3].map(k => E((k % 2 ? 12 : -12), -150 + k * 22, 10, 16, C.yellow, 5)).join(''))).join('') + G(at(0, 6, .62), boss(0, 0, 1, { t, blink: blinkAt(t, 1.8) })),
};
const QS = [
  { w: 'BILLY', a: ['guy', 'THE NEW GUY'], b: ['pot', 'A POT'], ok: 1, r: 'FOR BOILING WATER.', bg: C.teal },
  { w: 'DAMPER', a: ['bread', 'BREAD'], b: ['wet', 'A WET SHIRT'], ok: 0, r: 'CAMPFIRE BREAD.', bg: C.primary },
  { w: 'SWAG', a: ['style', 'YOUR STYLE'], b: ['bed', 'YOUR BED'], ok: 1, r: 'YOUR OUTDOOR BED.', bg: C.greenD },
  { w: 'MUSTER', a: ['herd', 'MOVING COWS'], b: ['sauce', 'MUSTARD'], ok: 0, r: 'ROUNDING UP THE ANIMALS.', bg: C.sunset },
  { w: 'COCKY', a: ['cool', 'AN ATTITUDE'], b: ['farmer', 'A FARMER'], ok: 1, r: 'MAYBE YOUR BOSS.', bg: C.pdark },
];
const O = { size: 200, out: C.ink, ow: 26, hi: C.yellow, lh: 1.09 };
function card(i, k, q, t, z = 1) {
  const r = QS[k], c = i ? r.b : r.a, rev = q >= REV, good = r.ok === i, sz = rev ? (good ? 1 + .06 * outBack((q - REV) / .22) : 1 - .1 * smooth(prog(q, REV, .2))) : 1, id = `c${k}${i}`;
  const s = R(-214, -218, 428, 488, 40, rev && good ? C.greenL : C.cream, 12) + `<clipPath id="${id}"><rect x="-196" y="-200" width="392" height="340" rx="26"/></clipPath><g clip-path="url(#${id})">` + R(-196, -200, 392, 340, 26, i ? C.sun : '#CDE9E2') + G(at(0, -24), ART[c[0]](t)) + '</g>' + R(-196, -200, 392, 340, 26, 'none', 9) + T(0, 232, c[1], { size: fit([c[1]], 78, 380), fill: C.ink, anchor: 'middle' }) + G(at(-176, -186, 1, 4 * sin(t * 5 + i)), E(0, 0, 58, 58, C.ink) + T(0, 33, i ? 'B' : 'A', { size: 92, fill: C.yellow, anchor: 'middle' })) + (rev && good ? G(at(174, -186, Math.max(.001, pop(q, REV + .06, .22))), E(0, 0, 56, 56, C.greenD, 9) + L([[-26, 2], [-7, 21], [28, -19]], C.cream, 15)) : '');
  return G(at(i ? 740 : 280, 850 + 6 * sin(t * 2.6 + i * 2), Math.max(.001, pop(q, .08 + i * .12, .26)) * sz * z, (i ? 1 : -1) * 1.5), s, rev && !good ? .42 : 1);
}
const pair = (t, bm, ym, talk, look) => G(at(265, 1640, 1.12), boss(0, 0, 1, { t, talk, look: look ?? [.2, -.9], blink: blinkAt(t, 2.4) })) + you(775, 1660, 1.24, { t, mood: ym, look: [-.1, -1], blink: blinkAt(t, 1.9) });
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA);
  let s;
  if (t < T0) {
    s = R(0, 0, W, H, 0, C.greenD) + rays(510, 1050, 1800, 16, C.cream, t * .2, .12) + header('EAZY88 · FARM SLANG TEST') + block(['FARM *SLANG* TEST'], 304, { ...O, size: 220 }).svg + T(80, 594, '5 WORDS BEFORE YOUR FIRST SHIFT', { size: fit(['5 WORDS BEFORE YOUR FIRST SHIFT'], 90, 856) });
    s += [['BILLY', 260, 730, -7, C.yellow], ['SWAG', 700, 720, 5, C.orange], ['MUSTER', 520, 870, -2, C.cream], ['COCKY', 250, 1010, 5, C.greenL], ['DAMPER', 742, 1016, -5, C.sun]].map(([w, x, y, r, f], i) => G(at(x, y + 9 * sin(t * 5 + i * 1.3), 1 + .03 * sin(t * 9 + i), r), chip(0, 0, w, { size: 92, f: 'a', fill: f, col: C.ink, sw: 11, padX: 34 }))).join('');
    s += bubble(440, 1310, ['“Is that… English?”'], 720, 1440, { size: 62 });
    return s + pair(t, 'flat', 'worry', 1, [.7, 0]);
  }
  if (t < TQ) {
    const k = Math.min(4, Math.floor((t - T0) / RD)), r = QS[k], q = t - T0 - k * RD, rev = q >= REV;
    s = R(0, 0, W, H, 0, k ? QS[k - 1].bg : C.greenD) + `<circle cx="510" cy="900" r="${(1900 * outCubic(q / .3)).toFixed(0)}" fill="${r.bg}"/>` + rays(510, 850, 1800, 16, C.cream, t * .12, .09) + header('EAZY88 · FARM SLANG TEST', true, `${k + 1} / 5`);
    s += G(at(0, 24 * (1 - outCubic(q / .2))), T(80, 540, `“${r.w}”`, { size: fit([`“${r.w}”`], 270, 850), out: C.ink, ow: 30, fill: rev ? C.greenL : C.cream }), prog(q, 0, .1));
    s += card(r.ok ? 0 : 1, k, q, t) + card(r.ok, k, q, t);
    if (!rev) s += R(80, 1206, 860, 40, 20, C.ink) + R(89, 1215, 842 * (1 - clamp(q / REV)), 22, 11, q > REV - .6 ? C.yellow : C.cream);
    else s += G(at(510, 1236, pop(q, REV + .12, .22), -1), chip(0, 0, r.r, { size: 84, f: 'a', fill: C.cream, col: C.ink, sw: 11, padX: 40 }));
    return s + pair(t, 'flat', rev ? 'happy' : 'worry', rev && q < REV + .6 ? 1 : 0, k === 4 && rev ? [.6, -.2] : undefined);
  }
  const q = t - TQ; s = R(0, 0, W, H, 0, C.primary) + rays(510, 1000, 1800, 16, C.sun, t * .2, .22) + header('EAZY88 · FARM SLANG TEST') + block(["WHAT'S YOUR", '*SCORE?*'], 304, { ...O, size: 230 }).svg;
  s += [0, 1, 2, 3, 4, 5].map(i => G(at(150 + i * 144, 960 - 26 * abs(sin(t * 7 - i * .5)), pop(q, .1 + i * .07, .2), -5 + i * 2), R(-60, -84, 120, 168, 22, i === 5 ? C.yellow : C.cream, 11) + T(0, 46, String(i), { size: 130, fill: C.ink, anchor: 'middle', chk: false }))).join('');
  return s + pair(t, 'flat', 'happy', 0) + endCard(t, T_CTA, CTA);
}
