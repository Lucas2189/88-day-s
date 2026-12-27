// Kevin, episode 2: behind your sun visor (POV from the driver's seat of the orange van)
const T_FLIP = 1.75, T_DONT = 3.7, T_DO = 5.3, T_CAN = 7.4, T_CTA = 9.0, DUR = 13.4;
const CTA = ['KEVIN CAME FOR THE RIDE.', 'YOU CAME FOR THE WORK.', '*TRACK YOUR DAYS.*'];
const HZ = 1040; // horizon
const spd = t => t < 6 ? 1 : 1 - smooth(prog(t, 6, 1.1));
let _d = null; function dist(t) { if (!_d) { _d = [0]; for (let i = 1; i < 600; i++) _d[i] = _d[i - 1] + spd(i / 30) / 30; } const f = t * 30, i = Math.floor(f); return lerp(_d[i], _d[i + 1], f - i); }
function road(t) {
  const x = dist(t) * 1.9, pull = smooth(prog(t, 5.9, 1.0)), sw = between(t, T_FLIP, T_FLIP + 1.2) ? 34 * sin((t - T_FLIP) * 11) * (1 - prog(t, T_FLIP, 1.2)) : 0;
  let s = `<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.sunset}"/><stop offset="1" stop-color="${C.sun}"/></linearGradient></defs>` + R(0, 560, W, HZ - 540, 0, 'url(#sk)');
  const glare = t < T_FLIP ? 1 : .45; s += rays(560, 930, 1500, 16, '#FFF6D8', t * .12, .55 * glare) + E(560, 930, 130, 130, '#FFF6D8') + E(560, 930, 200 + 14 * sin(t * 5), 200 + 14 * sin(t * 5), 'rgba(255,246,216,.35)');
  s += P(`M-20 ${HZ} Q200 ${HZ - 70} 420 ${HZ - 16} T900 ${HZ - 30} T1100 ${HZ - 20} L1100 ${HZ + 20} L-20 ${HZ + 20}Z`, '#B9582C', 0) + R(0, HZ, W, 520, 0, '#C96A3B') + R(0, HZ - 3, W, 8, 0, C.ink);
  const vx = 560 + sw, off = -330 * pull + sw * 2.5; // road shifts right as the van pulls over to the left shoulder
  const bx = (k) => 540 + k - off; s += P(`M${vx - 18} ${HZ} L${vx + 18} ${HZ} L${bx(820)} 1560 L${bx(-520)} 1560Z`, '#4A443C', 0);
  for (const k of [-1, 1]) s += P(`M${vx + k * 18} ${HZ} L${vx + k * 18 + k * 1.5} ${HZ} L${bx(k < 0 ? -500 : 800)} 1560 L${bx(k < 0 ? -520 : 820)} 1560Z`, C.cream);
  for (let i = 0; i < 7; i++) { const z = ((i - (x * 1.6) % 1) + 7) % 7, p0 = 1 / (1 + z * 1.4), p1 = 1 / (1 + (z + .45) * 1.4), Y = p => HZ + 520 * p, X = p => lerp(vx, bx(150), p); s += P(`M${X(p1) - 10 * p1} ${Y(p1)} L${X(p1) + 10 * p1} ${Y(p1)} L${X(p0) + 15 * p0} ${Y(p0)} L${X(p0) - 15 * p0} ${Y(p0)}Z`, C.sun); }
  for (let i = 0; i < 8; i++) { const z = ((i - x % 1) + 8) % 8, p = 1 / (.55 + z * .9), sd = i % 2 ? 1 : -1, X = vx + sd * (150 + 1050 * p) * (p + .12) - off * p, Y = HZ + 470 * p; if (Y < 1560) s += G(at(X, Y, .25 + 1.3 * p), E(-34, -20, 40, 30, C.greenD, 8) + E(24, -26, 46, 38, C.green, 8)); }
  return s;
}
const hand = (x, y, r, s = 1, sl = 420) => G(at(x, y, s, r), R(-44, 40, 88, sl, 30, C.green, 10) + R(-50, 30, 100, 44, 18, C.greenD, 9) + E(0, 0, 58, 56, C.cream, 10) + [-30, -6, 18].map(k => L([[k, -40], [k, -14]], C.ink, 7)).join('') + E(50, 10, 18, 28, C.cream, 9));
function cabin(t, steer) {
  // windscreen frame, dashboard, wheel
  let s = P(`M0 0 H${W} V${H} H0Z M66 640 Q70 590 130 590 L950 590 Q1010 590 1014 640 L1046 1400 Q1046 1452 990 1452 L90 1452 Q34 1452 34 1400Z`, C.sun).replace('/>', ' fill-rule="evenodd"/>') + P('M66 640 Q70 590 130 590 L950 590 Q1010 590 1014 640 L1046 1400 Q1046 1452 990 1452 L90 1452 Q34 1452 34 1400Z', 'none', 14);
  s += P(`M0 1452 Q540 1400 1080 1452 L1080 1920 L0 1920Z`, C.orange, 12) + P('M0 1512 Q540 1460 1080 1512', 'none', 10, C.pdark) + R(70, 1560, 240, 150, 26, C.primary, 10) + [0, 1, 2].map(i => L([[106, 1600 + i * 34], [274, 1600 + i * 34]], C.ink, 9)).join('');
  // right-hand drive: Australia
  s += G(at(330, 1498, .8, -8), R(-90, -64, 180, 128, 12, C.cream, 9) + P('M-70 30 Q-30 -40 10 6 T74 -34', 'none', 8, C.primary) + E(74, -34, 11, 11, C.greenD, 6));
  const blink = between(t, T_DO + .1, T_CAN) && Math.floor((t - T_DO) * 5.2) % 2 === 0;
  s += G(at(690, 1500), R(-210, -46, 420, 120, 50, C.ink) + P('M-150 14 L-110 -20 L-110 0 L-76 0 L-76 28 L-110 28 L-110 48Z', blink ? C.greenL : '#5b5248') + P('M150 14 L110 -20 L110 0 L76 0 L76 28 L110 28 L110 48Z', '#5b5248') + G(at(0, 40), P('M-46 0 A46 46 0 0 1 46 0', 'none', 8, C.cream) + L([[0, 0], [40 * cos(PI + PI * .72 * spd(t)), 40 * sin(PI + PI * .72 * spd(t))]], C.primary, 8)));
  s += G(at(690, 1800, 1, steer), E(0, 0, 300, 290, 'none', 62) + E(0, 0, 300, 290, 'none', 42, '#6B6155') + limb([[-280, 20], [-70, 20]], '#6B6155', 36, 9) + limb([[280, 20], [70, 20]], '#6B6155', 36, 9) + E(0, 20, 86, 76, C.primary, 10) + T(0, 46, 'V', { size: 70, anchor: 'middle', chk: false }));
  return s;
}
function visor(t) { // hinge line y=624 ; closed = folded up over the title band edge, open = hangs down
  const q = clamp((t - T_FLIP) / .22), open = t < T_FLIP ? 0 : outBack(q, 2.4), y = 612, h = lerp(120, 330, open);
  return R(250, y, 620, h, 34, lerp(0, 1, open) > .5 ? '#EBC48F' : '#D9A870', 12) + (open > .5 ? R(300, y + 40, 520, h - 80, 20, 'none', 7, '#C98A52') : L([[420, y + 84], [700, y + 84]], '#A9713F', 10)) + limb([[300, y], [820, y]], '#9A9184', 14, 8);
}
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA, peek(t));
  const q = t - T_FLIP, wob = between(t, T_FLIP, T_FLIP + 1.2) ? 16 * sin(q * 11) * (1 - prog(t, T_FLIP, 1.2)) : t > 5.9 && t < 7 ? -16 * sin(prog(t, 5.9, 1.1) * PI) : 1.5 * sin(t * 2.2);
  let s = road(t) + cabin(t, wob) + visor(t);
  // Kevin on the opened visor
  if (t >= T_FLIP) {
    const calm = t > T_DONT, k = Math.max(.001, pop(t, T_FLIP + .04, .28)), nod = t > T_CAN ? 10 * abs(sin((t - T_CAN) * 6)) : 0;
    s += kevin(560, 850 + 5 * sin(t * 2.5) + nod, .92 * k, { t, mood: 'cool', wave: between(t, T_FLIP + .3, T_DONT - .2) ? 1 : 0, look: [0, 0], pack: true });
    if (between(t, T_FLIP + .35, T_DONT)) s += G(at(270, 1130, pop(t, T_FLIP + .35, .22), -4), P('M70 -60 L170 -170 L140 -50Z', C.cream, 10) + R(-190, -76, 380, 152, 40, C.cream, 10) + P('M78 -58 L158 -146 L132 -54Z', C.cream) + T(0, 32, "G'day.", { size: 92, f: 'j', wt: 800, fill: C.ink, anchor: 'middle', ls: 0 }));
    if (between(t, T_FLIP + .75, T_DONT)) s += G(at(740, 1235, pop(t, T_FLIP + .75, .2), 6), shout(0, 0, 'AAAH!', { size: 150, fill: C.cream }));
  }
  // hands: left stays on the wheel, right reaches for the visor then returns
  const up = t < T_FLIP + .15 ? smooth(prog(t, .15, 1.2)) : 1 - smooth(prog(t, T_FLIP + .25, .35));
  s += hand(410, 1740, -18) + hand(lerp(966, 760, up), lerp(1740, 800, up), lerp(18, -9, up), 1, lerp(420, 1300, up));
  // text
  s = s + header('EAZY88 · BACKPACKER LIFE', false);
  const O = { size: 140, fill: C.ink, hi: C.pdark, lh: 1.12 };
  if (t < T_FLIP) s += block(['*KEVIN* LIVES BEHIND', 'YOUR SUN VISOR.'], 304, { ...O, hi: C.primary }).svg;
  else if (t < T_DONT) s += block(['THIS IS *KEVIN.*'], 304, { ...O, hi: C.primary, size: 170 }).svg + T(80, 556, 'He was here before you. Again.', { size: 46, f: 'j', wt: 800, fill: C.ink, ls: 0 });
  else if (t < T_DO) s += block(["DON'T *SWERVE.*"], 304, O).svg + (t > T_DONT + .7 ? G(at(80, 578, pop(t, T_DONT + .7, .2)), T(0, 0, "DON'T *SLAP.*", { ...O, size: 128 })) : '');
  else if (t < T_CAN) { const i = Math.min(2, Math.floor((t - T_DO) / .7)); s += G(at(80, 500, pop(t, T_DO + i * .7, .2)), T(0, 0, ['INDICATE.', 'PULL OVER.', 'STOP.'][i], { ...O, size: 210 })) + [0, 1, 2].map(j => E(102 + j * 58, 552, 17, 17, j <= i ? C.greenD : 'none', 8)).join('') + (Math.floor((t - T_DO) * 5.2) % 2 === 0 ? P('M300 552 L346 512 L346 535 L400 535 L400 569 L346 569 L346 592Z', C.greenL, 9) : ''); }
  else s += block(['KEVIN CAN WAIT.', "THE ROAD *CAN'T.*"], 304, O).svg;
  return s + endCard(t, T_CTA, CTA, peek(t));
}
function peek(t) { const q = t - T_CTA; return kevin(540, 340 - 8 * sin(q * 3) + 220 * (1 - outBack(clamp((q - .5) / .4))), .92, { t, mood: 'cool', wave: q > .9 ? 1 : 0 }); }
