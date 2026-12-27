// Where would you swim? A, B or C (beach seen from a drone; rip advice from Surf Life Saving)
const T_CD = 2.6, T_B = 5.6, T_RIP = 6.9, T_C = 9.1, T_TIP = 11.4, T_CTA = 14.6, DUR = 18.8;
const CTA = ['BEACH DAYS: SWIM.', '*WORK DAYS: TRACK.*'];
const SX = [306, 610], SY = 1220; // rip channel, shoreline
const shore = (x, t) => SY + 26 * sin(x / 120 + .6) + 16 * sin(t * 1.6 + x / 240) + (x > SX[0] - 30 && x < SX[1] + 30 ? -34 : 0);
function sea(t, dim) {
  let s = R(0, 0, W, 1300, 0, '#2E9C86') + `<defs><linearGradient id="dp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.teal}"/><stop offset="1" stop-color="#2E9C86" stop-opacity="0"/></linearGradient></defs>` + R(0, 0, W, 900, 0, 'url(#dp)');
  s += P(`M${SX[0] - 90} 0 Q${SX[0] + 60} 700 ${SX[0] - 10} 1260 L${SX[1] + 10} 1260 Q${SX[1] - 60} 700 ${SX[1] + 120} 0Z`, '#0A5F55');
  for (let r = 0; r < 7; r++) { // breaking waves left and right only
    const p = (r / 7 + t * .075) % 1, y = lerp(560, 1200, p), h = 20 + 26 * p, op = clamp(p * 5) * clamp((1 - p) * 6);
    for (const [a, b] of [[-20, SX[0] - 34], [SX[1] + 34, W + 20]]) { let d = `M${a} ${y}`; const n = Math.round((b - a) / 52); for (let i = 1; i <= n; i++) { const x0 = lerp(a, b, (i - 1) / n), x1 = lerp(a, b, i / n); d += ` Q${((x0 + x1) / 2).toFixed(0)} ${(y - h - 6 * sin(i * 2 + r)).toFixed(0)} ${x1.toFixed(0)} ${(y + 5 * sin(i + r)).toFixed(0)}`; } s += G('', P(d + ` L${b} ${y + h * .8} Q${(a + b) / 2} ${y + h * 1.5} ${a} ${y + h * .8}Z`, '#fff'), op); }
  }
  for (let i = 0; i < 5; i++) s += P(`M${SX[0] + 50 + (i * 67) % 190} ${640 + i * 118 + 6 * sin(t * 2 + i)} q22 -10 44 0 t44 0`, 'none', 7, '#17786B');
  if (dim === 'B') s += R(-10, 0, SX[0] - 30, 1320, 0, 'rgba(20,17,13,.5)') + R(SX[1] + 40, 0, W, 1320, 0, 'rgba(20,17,13,.5)'); if (dim === 'C') s += R(-10, 0, SX[1] + 50, 1320, 0, 'rgba(20,17,13,.55)');
  let d = ''; for (let x = -20; x <= W + 20; x += 40) d += `${d ? 'L' : 'M'}${x} ${shore(x, t).toFixed(1)} `;
  return s + P(d + `L${W + 20} 1960 L-20 1960Z`, C.sun) + P(d, 'none', 24, '#fff');
}
const flag = (x, y, t, s = 1) => G(at(x, y, s), limb([[0, 0], [0, -230]], C.cream, 14, 7) + P(`M8 -226 Q60 ${-240 + 12 * sin(t * 6)} 128 ${-226 + 10 * sin(t * 6 + 1)} L128 ${-166 + 10 * sin(t * 6 + 1)} Q60 ${-180 + 12 * sin(t * 6)} 8 -166Z`, '#D8322A', 8) + P(`M8 -166 Q60 ${-180 + 12 * sin(t * 6)} 128 ${-166 + 10 * sin(t * 6 + 1)} L128 ${-106 + 10 * sin(t * 6 + 1)} Q60 ${-120 + 12 * sin(t * 6)} 8 -106Z`, C.yellow, 8));
const swimmer = (x, y, s, t, o = {}) => G(at(x, y, s), E(0, 34, 96, 26, 'rgba(255,255,255,.55)') + (o.arm ? limb([[62, 24], [96, -60], [84 + 12 * sin(t * 9), -168]], C.cream, 30, 9) + E(84 + 12 * sin(t * 9), -178, 24, 24, C.cream, 9) : '') + (o.pal ? pal(0, 0, .72, { t, ...o }) : head(0, 0, .72, { t, ...o })) + P('M-110 44 Q-70 18 -36 44 T38 44 T112 44 L112 76 Q0 96 -110 76Z', '#2E9C86') + P('M-110 44 Q-70 18 -36 44 T38 44 T112 44', 'none', 9, '#fff'));
const LET = [[180, 'A', 'WHITE WAVES'], [458, 'B', 'CALM GAP'], [790, 'C', 'BETWEEN THE FLAGS']];
function letter(t, i, y, o = {}) { const [x, l] = LET[i], z = 1 + .05 * sin(t * 6 + i * 2); return G(at(x, y, z * (o.z ?? 1), 5 * sin(t * 4 + i)), E(0, 0, 100, 100, o.fill ?? C.cream, 13) + T(0, 58, l, { size: 158, fill: o.col ?? C.ink, anchor: 'middle' }), o.op ?? 1); }
const flamingo = (x, y, s, t) => G(at(x, y, s, 6 * sin(t * 5)), E(0, 30, 120, 60, C.orange, 11) + E(0, 18, 54, 24, '#0A5F55', 8) + limb([[92, 20], [124, -60], [92, -120], [130, -150]], C.orange, 34, 10) + P('M146 -168 L190 -146 L146 -132Z', C.ink) + E(126, -154, 6, 7, C.ink));
const O = { size: 200, out: C.ink, ow: 26, hi: C.yellow, lh: 1.09 };
function tip(t) { // caught in one?
  const q = t - T_TIP; let s = R(0, 0, W, H, 0, C.sunset) + rays(510, 1200, 1800, 16, C.cream, t * .08, .14);
  s += E(820, 1330, 150, 150, C.cream) + R(0, 1420 + 10 * sin(t * 2.6), W, 600, 0, '#2E9C86') + R(0, 1414 + 10 * sin(t * 2.6), W, 11, 0, C.ink);
  for (let r = 0; r < 5; r++) for (let i = 0; i < 6; i++) s += P(`M${(i * 210 + r * 97 + 30 * sin(t * 1.4 + r)) % 1180 - 60} ${1500 + r * 88} q24 -24 48 0 t48 0`, 'none', 9, r % 2 ? '#fff' : '#0A5F55');
  s += G(at(510, 1400 + 14 * sin(t * 2.6), 1), swimmer(0, 0, 2.3, t, { mood: q > 1.6 ? 'happy' : 'worry', arm: q > 1.75, look: [.2, -.8], blink: blinkAt(t, 1.4) }));
  s += header('EAZY88 · BEACH SAFETY') + block(['CAUGHT IN ONE?'], 304, { ...O, size: 210 }).svg;
  ['STAY CALM.', 'FLOAT.', 'RAISE YOUR ARM.'].forEach((l, i) => { const a = T_TIP + .3 + i * .62; if (t > a) s += G(at(80, 566 + i * 154, 1), G(at(0, 0, pop(t, a, .22)), R(0, -62, tw(l, 92) + 176, 128, 64, i === 2 ? C.yellow : C.cream, 11) + E(66, 2, 44, 44, C.ink) + T(66, 26, String(i + 1), { size: 66, anchor: 'middle', chk: false }) + T(132, 35, l, { size: 92, fill: C.ink }))); });
  return s;
}
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA);
  if (t >= T_TIP) return tip(t) + endCard(t, T_CTA, CTA);
  const inB = between(t, T_B, T_C), inC = t >= T_C, rip = t >= T_RIP && t < T_C; let s = sea(t, inB ? 'B' : inC ? 'C' : '');
  // zone C: two flags, two swimmers
  s += swimmer(740, 1070 + 8 * sin(t * 2), .78, t, { pal: 1, style: 'bun', mood: 'happy', look: [0, .2] }) + swimmer(910, 1130 + 8 * sin(t * 2 + 2), .72, t, { pal: 1, style: 'short', hair: C.ink, mood: 'happy', look: [-.4, .2] });
  s += flag(646, 1440, t, 1.1) + flag(916, 1440, t + .4, 1.1);
  if (inC) s += G(at(560, 1330, pop(t, T_C + .3, .25)), E(0, 0, 62, 62, C.greenD, 11) + L([[-28, 2], [-7, 24], [31, -21]], C.cream, 16));
  // the flamingo leaves with the rip
  const fy = t < T_RIP ? 1120 + 8 * sin(t * 2) : lerp(1120, 850, smooth(prog(t, T_RIP, 1.9)));
  if (!inC) s += flamingo(450, fy, (t < T_RIP ? 1 : lerp(1, .42, smooth(prog(t, T_RIP, 1.9)))), t);
  if (rip) for (let i = 0; i < 6; i++) { const p = (t * .85 + i / 6) % 1, x = 458 + (i % 2 ? 1 : -1) * 104; s += G(at(x, lerp(1190, 830, p), 1.15), P('M0 -52 L44 4 L17 4 L17 52 L-17 52 L-17 4 L-44 4Z', C.yellow, 9), sin(p * PI)); }
  // letters
  const ly = 800; if (!inB && !inC) for (let i = 0; i < 3; i++) { s += letter(t, i, ly); if (t > .5 + i * .45) s += G(at([212, 446, 732][i], ly + 128, pop(t, .5 + i * .45, .2)), chip(0, 0, LET[i][2], { size: 44, f: 'a', fill: C.ink, padX: 20 })); }
  if (inB && !rip) s += letter(t, 1, 900, { z: 1.2 }); if (inC) s += letter(t, 2, 925, { z: 1.1, fill: C.greenL });
  // people on the sand
  const m = inC ? 'happy' : rip ? 'scream' : inB ? 'smug' : 'flat';
  s += you(250, 1690, 1.12, { mood: m, look: inC ? [.9, -.6] : [.5, -.9], blink: blinkAt(t, 2.2), t }) + G(at(610, 1720 + 5 * sin(t * 2.2)), kevin(0, 0, .78, { t, pack: false, look: inC ? [.6, -.8] : [0, -1], mood: rip ? 'scream' : 'happy', blink: blinkAt(t, 1.7) }));
  s += header('EAZY88 · BEACH SAFETY');
  if (t < T_B) s += block(['WHERE WOULD', 'YOU SWIM?'], 304, O).svg;
  else if (!rip && inB) s += block(['B LOOKS', '*PERFECT.*'], 304, O).svg;
  else if (rip) s += block(['B CAN BE', 'A *RIP.*'], 304, { ...O, size: 230 }).svg;
  else s += block(['ANSWER: *C.*'], 304, { ...O, size: 210, hi: C.greenL }).svg + block(['ALWAYS BETWEEN THE', 'RED + YELLOW FLAGS.'], 530, { ...O, size: 120, ow: 22, hi: C.yellow }).svg;
  if (between(t, T_CD, T_B)) { const k = 3 - Math.floor(t - T_CD), q = (t - T_CD) % 1; s += G(at(458, 1330, 1 + .5 * Math.exp(-q * 12)), E(0, 0, 118, 118, C.yellow, 13) + P(`M0 0 L0 -103 A103 103 0 ${q > .5 ? 0 : 1} 1 ${(103 * sin(q * 2 * PI)).toFixed(1)} ${(-103 * cos(q * 2 * PI)).toFixed(1)}Z`, 'rgba(219,101,48,.35)') + T(0, 66, String(Math.max(1, k)), { size: 184, fill: C.ink, anchor: 'middle' })); }
  return s + endCard(t, T_CTA, CTA);
}
