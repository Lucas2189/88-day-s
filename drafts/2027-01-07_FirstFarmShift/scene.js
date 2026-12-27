// 5 things nobody tells you before your first farm shift (7 s, seamless loop; details in the caption)
const DUR = 7, SLOT = 1.4, LEAD = .28;
const w = k => 2 * PI * k / DUR; // periodic angular speed: whole cycles in 7 s
const ITEMS = [
  ['DRINK WATER EVERY 15–20 MIN', t => R(-52, -110, 104, 230, 30, C.tealL, 10) + R(-34, -150, 68, 46, 12, C.ink, 8) + R(-52, -10, 104, 60, 0, C.cream, 8) + P('M0 -2 Q20 28 0 40 Q-20 28 0 -2Z', C.teal, 5)],
  ['GET THE RATE IN WRITING', t => R(-104, -130, 208, 260, 14, '#fff', 10) + T(0, -30, '$ ?', { size: 110, fill: C.primary, anchor: 'middle', chk: false }) + [0, 1].map(i => R(-74, 4 + i * 34, 148, 16, 6, C.n3)).join('') + P('M-70 100 Q-50 70 -36 98 T0 92 T34 98', 'none', 7) + G(at(74, 74, 1, 40), R(-13, -90, 26, 110, 6, C.yellow, 8) + P('M-13 20 L0 48 L13 20Z', C.sun, 7))],
  ['PAY SLIP WITHIN 1 WORKING DAY', t => R(-110, -130, 220, 260, 14, '#fff', 10) + R(-110, -130, 220, 62, 14, C.greenD, 10) + T(0, -84, 'PAY SLIP', { size: 44, anchor: 'middle', chk: false }) + T(0, 0, 'EXAMPLE', { size: 44, fill: C.n3, anchor: 'middle', chk: false }) + [0, 1, 2].map(i => R(-80, 26 + i * 30, 160 - i * 40, 14, 6, C.n3)).join('')],
  ['CHECK NAME, HOURS, PAY', t => R(-100, -120, 200, 240, 14, '#fff', 10) + [0, 1, 2, 3].map(i => R(-72, -84 + i * 46, 144, 18, 6, C.n3)).join('') + G(at(34, 24, 1, 6 * sin(w(5) * t)), E(0, 0, 70, 70, 'rgba(252,217,168,.85)', 15) + L([[-26, 2], [-6, 22], [28, -20]], C.greenD, 15) + limb([[54, 54], [112, 112]], C.primary, 22, 8))],
  ['COUNT EVERY WORK DAY', t => R(-120, -110, 240, 230, 20, '#fff', 10) + R(-120, -110, 240, 60, 20, C.primary, 10) + [0, 1, 2, 3, 4, 5, 6, 7].map(i => { const x = -82 + (i % 4) * 54, y = -14 + Math.floor(i / 4) * 62; return R(x - 21, y - 21, 42, 42, 10, i < 6 ? C.green : C.n2, 6) + (i < 6 ? L([[x - 10, y], [x - 2, y + 9], [x + 11, y - 9]], C.cream, 6) : ''); }).join('')],
];
function field(t) {
  let s = `<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.sunset}"/><stop offset=".6" stop-color="${C.sun}"/></linearGradient></defs>` + R(0, 0, W, 1400, 0, 'url(#sk)');
  s += rays(510, 1130, 1700, 14, C.cream, t / DUR * 2 * PI / 14, .22) + E(510, 1130, 330, 330, C.cream);
  s += P('M0 1190 Q250 1110 520 1170 T1080 1150 L1080 1500 L0 1500Z', '#C96A3B') + R(0, 1250, W, 700, 0, C.greenD);
  for (let i = -7; i <= 7; i++) s += P(`M${540 + i * 34} 1250 L${540 + i * 34 + 15} 1250 L${540 + i * 210 + 90} 1920 L${540 + i * 210 - 20} 1920Z`, C.green);
  return s;
}
function crate(x, y, sq) {
  return G(`translate(${x} ${y}) scale(${(1 + sq * .05).toFixed(3)} ${(1 - sq * .07).toFixed(3)})`, [0, 1, 2].map(i => R(-250, -200 + i * 66, 500, 58, 8, i % 2 ? '#D9985C' : '#C98A52', 10)).join('') + R(-250, -206, 40, 206, 6, '#8A5A3C', 9) + R(210, -206, 40, 206, 6, '#8A5A3C', 9) + G(at(0, -96, 1, -3), R(-150, -44, 300, 88, 10, C.cream, 9) + T(0, 26, 'DAY 1', { size: 74, fill: C.ink, anchor: 'middle', chk: false })));
}
function frame(t) {
  const u = (t + LEAD) % DUR, k = Math.floor(u / SLOT), q = u - k * SLOT, [lab, art] = ITEMS[k];
  let s = field(t) + header('EAZY88 · BACKPACKER TIPS', false);
  const up = outBack(clamp(q / .26), 1.4), down = smooth(prog(q, SLOT - .16, .16)), y = lerp(1180, 850, up) + 330 * down, sc = lerp(.35, 1.06, clamp(q / .2)) * (1 - .6 * down);
  s += G(at(510, y + 7 * sin(q * 9), sc, 5 * sin(q * 7)), rays(0, 0, 215, 10, C.yellow, q, .55) + art(t));
  const sq = Math.exp(-q * 9) * cos(q * 30) + (q > SLOT - .1 ? .6 : 0);
  s += crate(510, 1290, sq);
  s += G(at(262, 760, Math.max(.001, pop(q, .1, .22) * (1 - down))), E(0, 0, 58, 58, C.ink, 0) + T(0, 36, String(k + 1), { size: 92, fill: C.orange, anchor: 'middle' }));
  const lw = fit([lab], 76, 760); s += G(at(510, 1040, Math.max(.001, pop(q, .12, .22) * (1 - down)), -2), R(-tw(lab, lw) / 2 - 34, -58, tw(lab, lw) + 68, 116, 22, C.cream, 10) + T(0, lw * .43, lab, { size: lw, fill: C.ink, anchor: 'middle' }));
  s += block(['5 THINGS NOBODY', 'TELLS YOU BEFORE YOUR', '*FIRST FARM SHIFT*'], 312, { size: 120, fill: C.ink, hi: C.cream, lh: 1.13 }).svg.replace(/<text([^>]*)>(<tspan fill="#FEF4E6">)/, `<text$1 stroke="${C.ink}" stroke-width="22" stroke-linejoin="round" paint-order="stroke">$2`);
  // characters react (all periodic)
  const lx = sin(w(1) * t) * .3;
  s += you(815, 1640, 1.18, { mood: ['happy', 'smug', 'happy', 'flat', 'happy'][k], look: [-.8, -1], blink: blinkAt(t, 3.5) });
  s += kevin(230, 1610, .86, { t: t * w(3) / 2.2, look: [.7 + lx, -.9], blink: blinkAt(t, 3.5, 1.1), wave: 0, pack: false });
  // CTA pill (fades in and out inside the loop)
  const a = smooth(prog(t, 1.4, .3)) * (1 - smooth(prog(t, 6.65, .3)));
  if (a < .5) s += G(at(510, 1356, 1, 0, Math.max(.02, 1 - 2 * a)), R(-330, -44, 660, 88, 44, C.ink) + T(0, 14, 'All 5 explained in the caption', { size: 38, f: 'j', wt: 800, anchor: 'middle', ls: 0 }));
  else s += G(at(510, 1356, 1, 0, 2 * a - 1), R(-430, -48, 860, 96, 48, C.cream, 9) + icon(-412, -34, 68) + magnifier(-306, -6, 15, C.primary, 7) + T(-268, 15, 'Search *EAZY88* · App Store · Free', { size: 38, f: 'j', wt: 800, fill: C.ink, hi: C.primary, ls: 0 }));
  return s;
}
