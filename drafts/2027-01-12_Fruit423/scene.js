// This bag of fruit could cost you $423. (South Australia, fruit fly)
const T_WHY = 2.5, T_FINE = 4.2, T_OPT = 5.9, T_EAT = 8.0, T_ZERO = 9.9, T_CTA = 11.1, DUR = 15.5;
const CTA = ['CHANGING STATES FOR WORK?', 'YOUR WORK DAYS', '*COME WITH YOU.*'], GY = 1262;
const T_STOP = 6.3, V = 620, OB = 138;
const dist = t => t < T_STOP - 1 ? V * t : V * (T_STOP - 1) + V * (1 - Math.pow(1 - clamp(t - T_STOP + 1), 2)) / 2;
const orange = (x, y, r = 34) => E(x, y, r, r, C.sunset, 8) + E(x - r * .3, y - r * .35, r * .2, r * .15, '#FFD9B0') + P(`M${x} ${y - r} q14 -20 28 -12 q-6 16 -28 12Z`, C.green, 6);
const mango = (x, y) => P(`M${x - 40} ${y + 10} q-6 -50 40 -52 q52 4 44 50 q-20 36 -52 28 q-26 -4 -32 -26Z`, C.yellow, 8);
const apple = (x, y) => P(`M${x} ${y - 24} q-44 -18 -40 24 q8 42 40 34 q32 8 40 -34 q4 -42 -40 -24Z`, C.primary, 8) + L([[x, y - 24], [x + 8, y - 46]], '#5E3A26', 8);
const banana = (x, y, r = 0) => G(at(x, y, 1, r), P('M-50 -26 Q-30 40 46 26 Q56 18 48 6 Q-6 14 -30 -36 Q-44 -44 -50 -26Z', C.yellow, 8));
function bag(t, full, hot) { // full 1 -> 0
  const n = Math.round(full * 6), top = -230 + 130 * (1 - full), F = [() => orange(-44, -40), () => apple(44, -40), () => mango(0, -92), () => orange(-60, -118, 32), () => banana(58, -128, -16), () => apple(-6, -168)];
  let s = hot ? rays(0, -110, 300, 12, C.primary, t * 1.6, .30 + .22 * sin(t * 12)) : '';
  s += P(`M-104 0 Q-124 -90 -92 ${top + 60} Q0 ${top + 20} 92 ${top + 60} Q124 -90 104 0 Q0 26 -104 0Z`, 'rgba(254,244,230,.55)', 0) + F.slice(0, n).map(f => f()).join('');
  s += P(`M-104 0 Q-124 -90 -92 ${top + 60} Q0 ${top + 96} 92 ${top + 60} Q124 -90 104 0 Q0 26 -104 0Z`, 'none', 10) + P(`M-60 ${top + 72} Q-66 ${top - 26} 0 ${top - 26} Q66 ${top - 26} 60 ${top + 72}`, 'none', 13);
  s += L([[-96, -46], [-60, 6]], 'rgba(51,45,38,.35)', 5) + L([[-40, 14], [104, -80]], 'rgba(51,45,38,.35)', 5) + L([[40, 14], [-104, -96]], 'rgba(51,45,38,.35)', 5);
  return s;
}
const fly = (x, y, t, s = 1) => G(at(x, y, s, 16 * sin(t * 5)), E(-14, -16, 18 * abs(sin(t * 44)) + 4, 11, '#fff', 5) + E(14, -16, 18 * abs(sin(t * 44 + 1)) + 4, 11, '#fff', 5) + P('M-6 -10 Q30 -12 38 4 Q28 18 -6 14Z', '#B4622D', 6) + E(2, -4, 6, 4, C.yellow) + E(-14, 1, 14, 13, '#B4622D', 6) + E(-19, -3, 8, 9, '#D8322A', 4));
function sign(t, x) { const X = 1500 - x + V * 1.55; return X < -500 || X > 1600 ? '' : G(at(X, 0), limb([[-170, 700], [-170, GY]], '#9A9184', 20, 8) + limb([[170, 700], [170, GY]], '#9A9184', 20, 8) + R(-300, 600, 600, 236, 24, C.greenD, 12) + R(-284, 616, 568, 204, 16, 'none', 6, C.cream) + T(0, 684, 'WELCOME TO', { size: 54, anchor: 'middle', chk: false }) + T(0, 782, 'SOUTH AUSTRALIA', { size: 80, anchor: 'middle', chk: false })); }
const bin = (x, y, s) => G(at(x, y, s), R(-140, -300, 280, 300, 22, C.yellow, 12) + R(-160, -342, 320, 62, 20, C.sunset, 12) + R(-80, -262, 160, 44, 10, C.ink) + T(0, -140, 'FRUIT', { size: 78, fill: C.ink, anchor: 'middle', chk: false }) + T(0, -56, '+ VEG BIN', { size: 62, fill: C.ink, anchor: 'middle', chk: false }));
function muncher(kind, t, on, ph) { // window faces; chewing
  const c = on ? abs(sin(t * 15 + ph)) : 0, y = 14 + (on ? 5 * sin(t * 30 + ph) : 2 * sin(t * 9 + ph)), jaw = E(0, 44, 24, 6 + 20 * c, C.ink) + E(0, 50, 13, 4 + 9 * c, C.primary);
  const o = { t, mood: on ? 'none' : 'happy', look: on ? [0, .6] : [.5, 0], blink: 1 }; const face = kind === 'you' ? head(0, 0, 1, { ...o, face: 1 }) : pal(0, 0, 1, { ...o, style: 'bun', hair: '#5E3A26' });
  return G(at(0, y, .62), face + (on ? jaw + E(-62, 30, 18 * c + 8, 15, C.orange) + E(62, 30, 18 * c + 8, 15, C.orange) : ''));
}
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA);
  const x = dist(t), eat = between(t, T_EAT, T_ZERO), moving = t < T_STOP, sh = eat ? 7 * sin(t * 47) : 0, bump = moving ? 5 * abs(sin(t * 13)) : 0, full = t < T_EAT ? 1 : 1 - prog(t, T_EAT + .1, 1.6);
  let s = outback(t, x, GY, { sx: 880, sy: 700 }) + sign(t, x);
  const kv = G(at(0, 22, .36), kevin(0, 0, 1, { t, pack: false, look: [.4, eat ? .6 : 0], wave: 0, mood: 'happy', blink: blinkAt(t, 2) })) + (eat ? banana(0, 44, -10 + 18 * sin(t * 22)) : '');
  const roof = G(at(-70, -386 - bump * .8, .92, moving ? 2.5 * sin(t * 13) : 0), bag(t, full, t < T_WHY || between(t, T_FINE, T_OPT)));
  s += E(540, GY + 128, 470, 26, 'rgba(20,17,13,.35)') + van(540 + sh, GY + 122 - bump, 1.12, { dist: x, win: [kv, muncher('pal', t, eat, 1.2), muncher('you', t, eat, 0)], roof });
  if (moving) for (let i = 0; i < 4; i++) { const p = (t * 2.2 + i / 4) % 1; s += E(60 - 150 * p, GY + 112 - 30 * p, 16 + 34 * p, 14 + 26 * p, C.sun, 0) .replace('/>', ` opacity="${(.7 * (1 - p)).toFixed(2)}"/>`); }
  // text
  s += header('EAZY88 · BACKPACKER LIFE', false);
  const D = { fill: C.ink, hi: C.cream, size: 130, lh: 1.14 }, HL = (svg) => svg.replace(/<text([^>]*)>((?:<tspan fill="#332D26">[^<]*<\/tspan>)?<tspan fill="#FEF4E6">)/g, '<text$1>$2');
  const two = (a, b, sz = 150) => block([a], 318, { fill: C.ink, size: 118 }).svg + block([b], 442, { size: sz, out: C.ink, ow: 24, hi: C.yellow }).svg;
  if (t < T_WHY) s += two('THIS BAG OF FRUIT', 'COULD COST YOU *$423.*', 170);
  else if (t < T_FINE) s += two('SOUTH AUSTRALIA', 'FIGHTS FRUIT FLY.', 170) + [0, 1, 2, 3, 4].map(i => { const a = t * (2.6 + .4 * i) + i * 1.3; return fly(470 + (120 + 14 * i) * cos(a), 850 + (50 + 12 * i) * sin(a * 1.3), t + i, 1.1); }).join('');
  else if (t < T_OPT) s += two('RESTRICTED FRUIT + VEG:', 'FINE UP TO *$423*', 190) + G(at(0, 0), G(at(790, 740, pop(t, T_FINE + .25, .3), 7 + 3 * sin(t * 8)), R(-150, -64, 300, 128, 20, C.cream, 10) + E(-118, 0, 13, 13, C.sun, 7) + T(16, 42, '$423', { size: 112, fill: C.primary, anchor: 'middle' })));
  else if (t < T_EAT) s += block(['TWO OPTIONS:'], 318, { fill: C.ink, size: 118 }).svg + block(['EAT IT'], 442, { size: OB, out: C.ink, ow: 24 }).svg + G('', T(80 + tw('EAT IT ', OB), 442 + .865 * OB, 'OR BIN IT.', { size: OB, out: C.ink, ow: 24, fill: C.yellow }), prog(t, T_OPT + .6, .12));
  else if (t < T_ZERO) s += block(['NOT WASTING IT.'], 318, { fill: C.ink, size: 140 }).svg;
  else s += block(['BAG: *EMPTY.*'], 318, { fill: C.ink, hi: C.pdark, size: 140 }).svg;
  if (t > T_OPT + .5) s += bin(860, lerp(2300, 1800, outBack(clamp((t - T_OPT - .5) / .35), 1.2)), 1.12);
  if (eat) { const r = rnd(7); for (let i = 0; i < 14; i++) { const t0 = T_EAT + .1 + i * .12, q = t - t0; const sx = [250, 560, 850][i % 3], vx = (r() - .5) * 620, vy = -620 - 260 * r(); if (q > 0 && q < 1.2) s += G(at(sx + vx * q, 1110 + vy * q + 1100 * q * q, 1.35, q * 500 * (i % 2 ? 1 : -1)), i % 3 ? P('M-30 -10 A30 30 0 0 0 30 -10Z', [C.sunset, C.yellow, C.leaf][i % 3], 6) : P('M-8 -30 L8 -30 L12 0 Q34 4 38 26 Q16 24 4 12 L0 34 L-6 12 Q-18 24 -38 26 Q-34 4 -12 0Z', C.yellow, 6)); }
    [[300, 640, -8, C.cream], [700, 740, 7, C.yellow], [330, 850, -4, C.greenL]].forEach(([a, b, c, f], i) => { s += t > T_EAT + .15 + i * .42 ? G(at(a, b, pop(t, T_EAT + .15 + i * .42, .18) * (1 + .03 * sin(t * 30)), c), shout(0, 0, 'CRUNCH!', { size: 128, fill: f })) : ''; }); }
  if (t > T_ZERO) s += stampMark(t, T_ZERO + .15, 500, 680, 'FINE: $0', C.greenD, { size: 170, rot: -6 });
  return s + endCard(t, T_CTA, CTA);
}
