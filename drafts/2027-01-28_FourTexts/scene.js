// Send your farm boss these 4 texts before day 1 (7 s, seamless loop; the full texts are in the caption)
const DUR = 7, w = k => 2 * PI * k / DUR;
const MSG = [[-.35, 'HOURLY OR PIECE RATE?'], [1.15, 'BUSINESS NAME + ABN?'], [2.3, 'HOURS PER WEEK?'], [3.45, 'TIME, PLACE, GEAR?']];
const T_DOTS = 4.35, T_OK = 5.05, T_UP = 6.15, OUT = .42;
const X0 = 286, X1 = 946, Y0 = 640, BH = 116; // phone screen
const bub = (y, lines, n, k) => { const wd = tw(lines, 55) + 60, x = X1 - 34 - wd; return G(at(X1 - 40, y + BH, Math.max(.001, k)), G(at(-(X1 - 40), -(y + BH)), P(`M${X1 - 74} ${y + BH - 16} L${X1 - 18} ${y + BH + 6} L${X1 - 44} ${y + BH - 60}Z`, C.leaf, 8) + R(x, y, wd, BH - 14, 34, C.leaf, 8) + R(X1 - 88, y + BH - 60, 40, 34, 0, C.leaf) + T(x + 34, y + 73, lines, { size: 55, fill: C.ink }) + G(at(x - 6, y + 8), E(0, 0, 32, 32, C.ink) + T(0, 17, String(n), { size: 46, anchor: 'middle', chk: false })))); };
function phone(t) {
  let s = R(X0 - 34 + 14, Y0 - 128 + 16, X1 - X0 + 68, 830, 78, 'rgba(20,17,13,.3)') + R(X0 - 34, Y0 - 128, X1 - X0 + 68, 830, 78, C.ink) + R(X0, Y0 - 96, X1 - X0, 766, 50, C.n1);
  s += `<clipPath id="ph"><rect x="${X0}" y="${Y0 - 96}" width="${X1 - X0}" height="766" rx="50"/></clipPath><g clip-path="url(#ph)">`;
  s += [1, 2, 3].map(i => R(X0 + 150, Y0 + 48 + i * 120, X1 - X0 - 184, 100, 34, C.n2) + T(X0 + 200, Y0 + 48 + i * 120 + 70, String(i + 1) + '.', { size: 58, fill: C.muted, chk: false })).join(''); // empty slots: four texts are coming
  const up = t > T_UP ? -900 * Math.pow(clamp((t - T_UP) / OUT), 2) : 0;
  s += G(at(0, up), MSG.map(([a, l], i) => { const on = i ? t >= a : t < T_UP + OUT; return on ? bub(Y0 + 48 + i * 120, l, i + 1, i ? pop(t, a, .24) : 1) : ''; }).join(''));
  if (t > DUR + MSG[0][0]) s += bub(Y0 + 48, MSG[0][1], 1, pop(t, DUR + MSG[0][0], .24));
  if (t >= T_DOTS && t < T_UP + OUT) { const k = pop(t, t < T_OK ? T_DOTS : T_OK, .22), y = Y0 + 530 + up; s += G(at(X0 + 40, y + 96, Math.max(.001, k)), G(at(-(X0 + 40), -(y + 96)), P(`M${X0 + 76} ${y + 76} L${X0 + 18} ${y + 106} L${X0 + 44} ${y + 46}Z`, '#fff', 8) + R(X0 + 34, y, t < T_OK ? 200 : tw('NO WORRIES, MATE.', 58) + 74, 96, 34, '#fff', 8) + R(X0 + 48, y + 44, 40, 34, 0, '#fff') + (t < T_OK ? [0, 1, 2].map(i => E(X0 + 86 + i * 48, y + 50 - 12 * Math.max(0, sin(t * 11 - i * .9)), 14, 14, C.muted)).join('') : T(X0 + 68, y + 72, 'NO WORRIES, MATE.', { size: 58, fill: C.ink })))); }
  s += R(X0, Y0 - 96, X1 - X0, 118, 0, C.greenD) + G(at(X0 + 74, Y0 - 38, .34), E(0, 0, 130, 130, C.sun, 14) + `<clipPath id="av"><circle r="124"/></clipPath><g clip-path="url(#av)">` + boss(0, 30, .8, { t: 0 }) + '</g>') + T(X0 + 138, Y0 - 16, 'FARM BOSS', { size: 58, chk: false }) + '</g>';
  return s + R(X0, Y0 - 96, X1 - X0, 766, 50, 'none', 9);
}
function frame(t) {
  let s = R(0, 0, W, H, 0, C.primary) + rays(510, 1000, 1900, 16, C.sun, t / DUR * 2 * PI / 16, .2);
  s += phone(t);
  // you type, Kevin supervises
  const typing = MSG.some(([a], i) => between(t, (i ? a : DUR + a) - .45, i ? a : DUR + a)), hap = between(t, T_OK, T_UP + .5), jig = typing ? 5 * sin(w(42) * t) : 0;
  s += you(200, 1590, 1.25, { mood: hap ? 'happy' : between(t, T_DOTS, T_OK) ? 'worry' : 'flat', look: [.8, -.6], blink: blinkAt(t, 3.5), t });
  s += limb([[310, 1850], [400, 1700 + jig], [430, 1580 + jig]], C.green, 44, 10) + E(432, 1570 + jig, 34, 32, C.cream, 10);
  s += kevin(770, 1650 + 6 * sin(w(3) * t), .98, { t: t * w(3) / 2.2, look: [-.3, -1], mood: hap ? 'cool' : 'happy', blink: blinkAt(t, 3.5, 1.2) });
  s += header('EAZY88 · FARM WORK') + block(['SEND YOUR FARM BOSS', '*THESE 4 TEXTS*'], 296, { size: 126, out: C.ink, ow: 24, hi: C.yellow, lh: 1.1 }).svg;
  s += G(at(168, 700, 1, -4), R(-112, -112, 224, 214, 30, C.cream, 11) + T(0, -28, 'BEFORE', { size: 60, fill: C.ink, anchor: 'middle' }) + T(0, 72, 'DAY 1', { size: 84, fill: C.primary, anchor: 'middle' }));
  const a = smooth(prog(t, 2.0, .3)) * (1 - smooth(prog(t, 6.65, .3))), y = 1322;
  if (a < .5) s += G(at(510, y, 1, 0, Math.max(.02, 1 - 2 * a)), R(-368, -50, 718, 100, 50, C.ink) + T(-36, 17, 'Copy them from the caption', { size: 44, f: 'j', wt: 800, anchor: 'middle', ls: 0 }) + G(at(300, 6 * sin(w(7) * t)), P('M0 -24 L0 18 M-18 2 L0 22 L18 2', 'none', 9, C.yellow)));
  else s += G(at(510, y, 1, 0, 2 * a - 1), R(-430, -54, 860, 108, 54, C.cream, 10) + icon(-408, -38, 76) + T(-312, 16, 'Then search *EAZY88* on the App Store', { size: 38, f: 'j', wt: 800, fill: C.ink, hi: C.primary, ls: 0 }));
  return s;
}
