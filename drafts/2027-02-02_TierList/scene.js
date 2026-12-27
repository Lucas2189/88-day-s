// 5 ways backpackers count their work days, ranked (tier board)
const T0 = 1.5, SD = 1.85, HOLD = 1.15, T_CTA = 11.7, DUR = 15.9;
const CTA = ['WORK DAYS + PAYSLIPS.', '*ONE FREE APP.*'];
const O = { size: 130, out: C.ink, ow: 24, hi: C.yellow, lh: 1.1 };
const ROWS = [['S', C.greenL], ['A', C.leaf], ['B', C.yellow], ['C', C.orange], ['D', C.sunset], ['F', C.primary]], Y0 = 606, RH = 122;
const tally = z => G(at(0, 0, z), [0, 1].map(g => [0, 1, 2, 3].map(k => L([[-88 + g * 104 + k * 20, -40], [-90 + g * 104 + k * 20, 42]], C.pdark, 10)).join('') + L([[-104 + g * 104, 30], [-14 + g * 104, -26]], C.pdark, 10)).join(''));
const ITEMS = [
  { l: ['“THE BOSS', 'WILL REMEMBER.”'], s: '“BOSS WILL REMEMBER”', row: 5, x: 212, w: 402, art: t => G(at(0, 24, .74), boss(0, 0, 1, { t, look: [.8 * sin(t * 4), -.6], blink: blinkAt(t, 1.5) })) },
  { l: ['“I THINK IT\'S', 'AROUND 60?”'], s: '“AROUND 60?”', row: 5, x: 628, w: 272, art: t => G(at(0, 40, 1.05), head(0, 0, 1, { mood: 'worry', look: [sin(t * 5), -.8], t })) + [-1, 1].map(k => T(k * 130, -30 + 10 * sin(t * 6 + k), '?', { size: 110, fill: C.primary, anchor: 'middle', chk: false })).join('') },
  { l: ['MARKS ON THE', 'DORM WALL'], s: 'DORM WALL MARKS', row: 4, x: 212, w: 400, art: () => R(-150, -100, 300, 200, 18, C.sun, 9) + tally(1.25) },
  { l: ['A NOTE, UPDATED', '“SOMETIMES”'], s: 'NOTE, “SOMETIMES”', row: 3, x: 212, w: 430, art: t => G(at(0, 0, 1, 4 * sin(t * 4)), R(-76, -124, 152, 248, 28, C.ink) + R(-62, -104, 124, 208, 14, C.cream) + [0, 1, 2, 3].map(i => i === 2 ? T(-46, 28, '???', { size: 44, fill: C.primary, chk: false }) : R(-46, -78 + i * 46, 92 - (i % 2) * 30, 16, 6, C.n3)).join('')) },
  { l: ['EAZY88'], s: 'EAZY88', row: 0, x: 212, w: 318, art: t => G(at(0, 0, 1 + .03 * sin(t * 8)), icon(-120, -120, 240)) },
];
const rowY = i => Y0 + i * RH + RH / 2;
function board(t, n, hit) {
  let s = R(66, Y0 - 16, 888, 6 * RH + 28, 30, C.ink); ROWS.forEach(([l, c], i) => { const on = hit && hit.row === i ? Math.exp(-hit.q * 5) : 0; s += R(80, Y0 + i * RH, 860, RH - 10, 16, mix('#3A332B', c, .34 + on * .5)) + R(80, Y0 + i * RH, 116, RH - 10, 16, c) + T(138, Y0 + i * RH + 84, l, { size: 92, fill: C.ink, anchor: 'middle', chk: false }); });
  for (let k = 0; k < n; k++) s += small(ITEMS[k], k === 4, hit && hit.k === k ? 1 + .25 * Math.exp(-hit.q * 9) * cos(hit.q * 26) : 1);
  return s;
}
function small(it, app, z) { const y = rowY(it.row) - 5; return G(at(it.x + it.w / 2, y, z), R(-it.w / 2, -47, it.w, 94, 18, C.cream, 8) + (app ? icon(-it.w / 2 + 14, -33, 66) + T(-it.w / 2 + 94, 24, it.s, { size: 66, fill: C.ink }) : T(0, 20, it.s, { size: fit([it.s], 60, it.w - 28), fill: C.ink, anchor: 'middle' }))); }
function big(it, t, q, app) { // large card, then slam into the row
  const f = clamp((q - HOLD) / .2), e = f * f, k = Math.max(.001, pop(q, 0, .24)), tx = it.x + it.w / 2, ty = rowY(it.row) - 5; if (f >= 1) return '';
  const x = lerp(510, tx, e), y = lerp(966, ty, e) - 60 * sin(e * PI), z = lerp(1, it.w / 760, e) * k;
  return G(at(x, y, z, lerp(-3, 0, e) + 1.5 * sin(t * 5)), R(-380 + 14, -300 + 18, 760, 600, 44, 'rgba(20,17,13,.4)') + R(-380, -300, 760, 600, 44, C.cream, 14) + `<clipPath id="bg"><rect x="-356" y="-276" width="712" height="${app ? 330 : 296}" rx="30"/></clipPath><g clip-path="url(#bg)">` + R(-356, -276, 712, app ? 330 : 296, 30, app ? C.greenL : C.orange) + rays(0, -110, 700, 14, C.cream, t * .3, .3) + G(at(0, app ? -112 : -128), it.art(t)) + '</g>' + it.l.map((l, i) => T(0, app ? 212 : 142 + i * 122, l, { size: fit([l], app ? 180 : 116, 690), fill: C.ink, anchor: 'middle' })).join(''));
}
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA);
  const k = t < T0 ? -1 : Math.min(4, Math.floor((t - T0) / SD)), q = k < 0 ? 0 : t - T0 - k * SD, landed = q >= HOLD + .2, n = k < 0 ? 0 : k + (landed ? 1 : 0), hq = q - HOLD - .2, win = k === 4 && landed;
  let s = R(0, 0, W, H, 0, win ? C.greenD : C.teal) + rays(510, 1000, 1800, 16, win ? C.yellow : C.cream, t * .12, win ? .2 : .09) + header('EAZY88 · BACKPACKER LIFE');
  const shake = landed && hq < .25 ? 9 * sin(hq * 80) * (1 - hq / .25) : 0;
  if (win) { const r = rnd(11); for (let i = 0; i < 40; i++) { const x = r() * W, v = 500 + 500 * r(), y = -80 + v * hq - 60 * r(); s += G(at(x + 40 * sin(t * 3 + i), y % 1900, 1.4, t * 200 + i * 40), R(-13, -9, 26, 18, 4, [C.yellow, C.greenL, C.orange, C.cream][i % 4], 5)); } }
  s += block(['5 WAYS BACKPACKERS', 'COUNT WORK DAYS, *RANKED*'], 300, O).svg + G(`translate(0 ${shake.toFixed(1)})`, board(t, n, landed ? { row: ITEMS[k].row, q: hq, k } : null));
  // jury
  const cry = k === 2 && landed || k === 3 && q < .8, m = win ? 'happy' : k < 0 ? 'happy' : k < 2 ? (landed ? 'scream' : 'flat') : k === 2 ? 'worry' : 'flat';
  s += you(265, 1665, 1.22, { t, mood: m, look: [.4, -.9], blink: blinkAt(t, 2.1) }) + kevin(745, 1665 + (win ? -20 * abs(sin(t * 9)) : 5 * sin(t * 2.3)), 1.0, { t, look: [-.2, -.9], mood: cry ? 'sad' : win ? 'cool' : landed && k < 2 ? 'scream' : 'happy', blink: blinkAt(t, 1.8), wave: win ? 1 : 0 });
  if (cry) s += [[-36, 1], [36, 1], [-70, .6], [70, .6]].map(([x, z], i) => { const p = (t * 1.5 + i * .3) % 1; return G(at(745 + x, 1690 + 150 * p * p, z * (1 - .3 * p)), P('M0 -40 Q30 4 0 26 Q-30 4 0 -40Z', '#fff', 7) + E(-6, 4, 5, 8, C.tealL)); }).join('') + G(at(745, 1880, 1), '');
  if (k < 0) s += G(at(510, 1010, 1 + .03 * sin(t * 7), -3), R(-300, -120, 600, 240, 40, C.cream, 13) + T(0, 52, 'BE HONEST.', { size: 136, fill: C.ink, anchor: 'middle' }));
  else s += big(ITEMS[k], t, q, k === 4);
  if (win) s += G(at(737, rowY(0) - 5, pop(hq, .45, .22)), ['Yes, we made it.', "We're still right."].map((l, i) => T(0, -5 + i * 44, l, { size: 38, f: 'j', wt: 800, anchor: 'middle', ls: 0 })).join(''));
  return s + endCard(t, T_CTA, CTA);
}
