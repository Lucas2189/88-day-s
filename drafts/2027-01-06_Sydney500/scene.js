// You land in Sydney with $500. (simulation, example prices)
const A = k => VO[k][0], B = k => VO[k][1];
const T_CTA = A('a09') - .12, DUR = Math.round((VO_END + 1.5) * 30) / 30, GY = 1236;
const STOPS = [[0, 0], [A('a02') + .75, 0], [A('a03') - .1, 1250], [A('a04') - .6, 1250], [A('a04') + .1, 2350], [A('a05') - .45, 2350], [A('a05') + .4, 3350], [A('a06') - .35, 3350], [A('a06') + .55, 4450], [A('a08') - .35, 4450], [A('a08') + .5, 5400], [99, 5400]];
function cam(t) { for (let i = 1; i < STOPS.length; i++) if (t < STOPS[i][0]) return lerp(STOPS[i - 1][1], STOPS[i][1], smooth(prog(t, STOPS[i - 1][0], STOPS[i][0] - STOPS[i - 1][0]))); return 5400; }
const PAY = [[A('a02') + 1.45, 21.64, 760, 770], [A('a03') + 1.35, 141, 770, 1096], [A('a04') + .7, 40, 760, 1100]];
function money(t) { let v = 500; for (const [a, c] of PAY) v -= c * smooth(prog(t, a + .15, .45)); return v; }
function backdrop(t, x) {
  let s = `<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.sunset}"/><stop offset=".62" stop-color="${C.sun}"/></linearGradient></defbreak>`.replace('</defbreak>', '</defs>') + R(0, 0, W, 1300, 0, 'url(#sk)');
  s += E(820, 860, 120, 120, C.cream, 0) + rays(820, 860, 1400, 14, C.cream, t * .05, .13);
  // generic harbour bridge + skyline, slow parallax
  const bx = 640 - x * .10; s += G(`translate(${bx.toFixed(1)} 0)`, P('M-420 1110 Q0 720 420 1110', 'none', 22, '#D98B57') + P('M-420 1110 Q0 800 420 1110', 'none', 12, '#D98B57') + [-320, -240, -160, -80, 0, 80, 160, 240, 320].map(k => { const y = 1110 - 390 * .5 * (1 - (k / 420) ** 2) ; return L([[k, y], [k, 1110]], '#D98B57', 7); }).join('') + R(-560, 1100, 1120, 22, 0, '#D98B57') + R(-452, 960, 46, 190, 4, '#D98B57') + R(406, 960, 46, 190, 4, '#D98B57'));
  const r = rnd(12); for (let i = 0; i < 26; i++) { const w = 90 + 90 * r(), h = 90 + 250 * r(), X = i * 170 - x * .22 - 200 + 40 * r(); const wn = r(); if (X > -220 && X < 1100) s += R(X, 1180 - h, w, h + 60, 6, '#E7A46C') + (wn > .4 ? [0, 1, 2].map(j => R(X + 18, 1200 - h + j * 44, w - 36, 14, 4, '#F3C08C')).join('') : ''); }
  s += R(0, GY, W, 180, 0, C.n3) + R(0, GY, W, 12, 0, C.ink); for (let i = -1; i < 9; i++) s += L([[i * 180 - (x % 180), GY + 14], [i * 180 - (x % 180) - 60, GY + 176]], '#C4B9A6', 6);
  s += R(0, GY + 176, W, 600, 0, C.teal) + R(0, GY + 170, W, 14, 0, C.ink);
  for (let i = 0; i < 16; i++) { const y = GY + 226 + (i % 8) * 58, X = ((i * 263 - x * (.9 + .05 * (i % 3)) + 30 * sin(t * 1.3 + i)) % 1400 + 1400) % 1400 - 160; s += L([[X, y], [X + 70 + 20 * (i % 3), y]], C.tealL, 9); }
  // a little ferry
  const fx = 1250 - ((t * 60 + x * .35) % 1700); s += G(at(fx, GY + 420 + 6 * sin(t * 2)), P('M-170 0 L170 0 L130 74 L-140 74Z', C.greenD, 9) + R(-120, -66, 230, 66, 10, C.cream, 9) + [-84, -30, 24, 74].map(k => R(k - 16, -46, 32, 28, 6, C.ink)).join('') + R(-30, -116, 60, 50, 8, C.yellow, 9));
  return s;
}
const board = (x, y, w, s, o = {}) => R(x - w / 2, y - 50, w, 100, 14, o.bg ?? C.ink, 9) + T(x, y + 26, s, { size: o.size ?? 70, fill: o.col ?? C.cream, hi: C.orange, anchor: 'middle', chk: false });
function stations(t, x) {
  const at0 = (wx, s) => { const X = wx - x; return X > -900 && X < 1900 ? G(`translate(${X.toFixed(1)} 0)`, s) : ''; };
  let s = '';
  // 0 arrivals
  s += at0(760, R(-250, 850, 620, 390, 12, C.cream, 10) + R(-250, 850, 620, 60, 12, C.tealL, 10) + [0, 1, 2].map(i => R(-215 + i * 190, 960, 160, 276, 6, '#BFE3D9', 9)).join('') + board(60, 838, 380, 'ARRIVALS'));
  // 1 hostel
  s += at0(1250 + 690, R(-230, 770, 520, 470, 8, C.primary, 10) + P('M-256 780 L30 690 L316 780Z', C.pdark, 10) + [0, 1].map(i => R(-190 + i * 250, 890, 190, 130, 8, C.sun, 9) + L([[-180 + i * 250, 960], [-10 + i * 250, 960]], C.ink, 8) + R(-176 + i * 250, 932, 80, 24, 10, C.green, 6) + R(-176 + i * 250, 988, 80, 24, 10, C.orange, 6)).join('') + R(-60, 1060, 130, 180, 8, C.ink, 9) + E(46, 1156, 7, 7, C.yellow) + board(30, 832, 330, 'HOSTEL', { size: 74 }));
  // 2 groceries
  s += at0(2350 + 690, R(-250, 850, 560, 390, 8, C.cream, 10) + R(-220, 960, 300, 230, 6, '#BFE3D9', 9) + [0, 1, 2, 3].map(i => R(-196 + i * 66, 1090 - 24 * (i % 2), 50, 100 + 24 * (i % 2), 6, [C.orange, C.green, C.yellow, C.primary][i], 7)).join('') + R(120, 990, 140, 250, 6, C.ink, 9)
    + (() => { let a = ''; for (let i = 0; i < 7; i++) a += P(`M${-260 + i * 83} 900 h83 v40 a41 34 0 0 1 -83 0Z`, i % 2 ? C.cream : C.green, 8); return a; })() + board(30, 846, 460, 'GROCERIES', { size: 74 }));
  // 3 bench
  s += at0(3350 + 560, R(-190, 1120, 420, 34, 8, '#C98A52', 9) + R(-190, 1040, 420, 34, 8, '#C98A52', 9) + limb([[-150, 1150], [-150, 1236]], C.ink, 10, 2) + limb([[190, 1150], [190, 1236]], C.ink, 10, 2) + limb([[330, 800], [330, 1236]], '#6B6155', 18, 7) + E(330, 800, 92, 92, C.cream, 11) + (() => { const a = t * 1.2; return L([[330, 800], [330 + 34 * cos(-PI / 2 + PI / 2), 800 + 34 * sin(0)]], C.ink, 13) + L([[330, 800], [330 + 58 * sin(a), 800 - 58 * cos(a)]], C.pdark, 9) + E(330, 800, 10, 10, C.ink); })());
  // 4 tax file number form
  const q = t - A('a06');
  s += at0(4450 + 640, G(at(0, 1000, 1, 2), R(-230, -250, 460, 480, 18, '#fff', 11) + R(-230, -250, 460, 88, 18, C.greenD, 11) + T(0, -186, 'TAX FILE NUMBER', { size: 54, anchor: 'middle', chk: false }) + T(-196, -106, 'APPLICATION · EXAMPLE', { size: 27, f: 'j', wt: 800, fill: '#6B6155', ls: 0, chk: false }) + [0, 1, 2].map(i => R(-196, -80 + i * 46, 392 * (i === 2 ? .6 : 1), 24, 8, C.n2)).join('') + T(-196, 128, 'FEE:', { size: 62, fill: C.ink, chk: false })) + stampMark(t, A('a06') + 2.35, 70, 1106, '$0', C.greenD, { size: 150, rot: -10 }));
  // 5 first shift sign
  s += at0(5400 + 765, limb([[0, 900], [0, 1238]], '#8A5A3C', 26, 8) + G(at(20, 880, .86, -3), P('M-250 -86 L200 -86 L290 0 L200 86 L-250 86Z', C.green, 11) + T(-14, 34, 'YOUR FIRST SHIFT', { size: 74, anchor: 'middle', chk: false })) + [0, 1, 2].map(i => E(-170 + i * 170, 1220, 76, 56, C.greenD, 9)).join(''));
  return s;
}
function train(x, y, ride, t) { // generic carriage, brand colours
  let w = ''; for (let i = 0; i < 4; i++) w += R(-430 + i * 220, -290, 170, 130, 16, '#BFE3D9', 9);
  return G(at(x, y), R(-490, -360, 980, 320, 46, C.yellow, 11) + R(-484, -130, 968, 46, 0, C.greenD) + `<clipPath id="tw"><rect x="-206" y="-286" width="162" height="122" rx="12"/></clipPath>` + w + (ride ? `<g clip-path="url(#tw)">${head(-125, -196, .78, { mood: 'happy', look: [.6, 0], blink: blinkAt(t, 1.6) })}</g>` + R(-210, -290, 170, 130, 16, 'none', 9) : '') + [-340, -200, 200, 340].map(k => E(k, -26, 36, 36, C.ink) + E(k, -26, 14, 14, C.n3)).join('') + T(330, -72 - 20, 'CITY', { size: 40, anchor: 'middle', chk: false }));
}
function plane(x, y) { return G(at(x, y, .78, 7), P('M-190 -30 Q-210 -110 -240 -120 L-190 -122 L-120 -34Z', C.primary, 9) + P('M-230 0 Q-190 -46 120 -46 Q220 -40 236 6 Q200 44 60 44 L-150 30 Q-210 22 -230 0Z', '#fff', 10) + [-90, -40, 10, 60, 110].map(k => E(k, -10, 11, 11, C.ink)).join('') + P('M-30 10 L-110 104 L-60 104 L70 16Z', C.orange, 9) + P('M176 -26 Q206 -18 214 0 L170 -2Z', C.ink)); }
function frame(t) {
  const cta = ['BEFORE YOUR FIRST SHIFT:', 'START *COUNTING.*'], caps = captions(t, Object.values(VO).map((c, i, a) => [i ? c[0] - .05 : 0, i + 1 < a.length ? Math.min(a[i + 1][0] - .05, c[1] + .5) : DUR, c[2]]), 1306);
  if (t >= T_CTA + .45) return endCard(t, T_CTA, cta, '', 1000) + caps;
  const x = cam(t), v = abs(cam(t + .03) - cam(t - .03)) / .06;
  let s = backdrop(t, x) + stations(t, x);
  if (t < 3) s += plane(820 - 520 * t, 722 + 40 * t);
  // train
  const tb = A('a02') - .1, board0 = A('a02') + .6, off = A('a03') - .1; let ride = false;
  if (t > tb && t < off + 1.1) { const tx = t < board0 ? lerp(-700, 520, outCubic((t - tb) / .62)) : t < off ? 520 : 520 + 2200 * Math.pow(t - off, 2) + 200 * (t - off); ride = t > board0 && t < off; s += train(tx, GY + 18 + (v > 60 && ride ? 3 * sin(t * 40) : 0), ride, t); }
  // you + Kevin on the backpack
  if (!ride) {
    const kv = G(at(-92, -380, .3, -6), kevin(0, 0, 1, { t, pack: false, look: [.4, 0], blink: blinkAt(t, 1.9), wave: between(t, .4, 2) ? 1 : 0 }));
    const bench = between(t, A('a05') + .35, A('a06') - .3), sad = t > A('a05') && t < A('a06'), happy = t < A('a02') || t > A('a06') + 1.2;
    const wx = t < A('a02') ? 330 + 0 * t : 330;
    s += youWalk(wx, GY + 26, 1.08, { t, walk: (v > 60 && !(t < off + .02 && t > board0)) ? 1 : 0, mood: happy ? 'happy' : sad ? 'worry' : 'flat', look: t < 2 ? [.5, -1] : [.7, -.2], blink: blinkAt(t, 2.2), rider: kv, arm: t < 2 ? [100, -330 + 12 * sin(t * 12)] : sad ? [84, -196] : undefined });
    if (bench) { // empty wallet, moth flies out
      const q = t - A('a05') - .5; s += G(at(436, GY - 176, pop(q, 0, .25), 6), P('M-60 -44 L60 -44 L60 40 L-60 40Z', '#8A5A3C', 9) + P('M-60 -44 L0 -84 L60 -44', '#B98256', 9)); if (q > .4) { const p = q - .4, mx = 440 + 120 * p, my = GY - 240 - 90 * p + 26 * sin(p * 9), f = abs(sin(t * 24)); s += G(at(mx, my), E(-20 * f, -8, 22 * f + 3, 16, C.n3, 6) + E(20 * f, -8, 22 * f + 3, 16, C.n3, 6) + E(0, 0, 6, 14, C.ink)); }
    }
  }
  // text: item line + counter
  s += header('EAZY88 · BACKPACKER MATHS', false, 'Simulation · example prices');
  let l1 = 'YOU LAND IN SYDNEY WITH', col = C.ink;
  if (t >= A('a02')) l1 = 'AIRPORT TRAIN TO THE CITY'; if (t >= A('a03')) l1 = '3 NIGHTS IN A DORM'; if (t >= A('a04')) l1 = 'GROCERIES'; if (t >= A('a05')) l1 = '3 HOURS IN. *$200 GONE.*'; if (t >= A('a06')) l1 = 'TAX FILE NUMBER: *FREE*'; if (t >= A('a07')) l1 = 'APPLY EARLY: *UP TO 28 DAYS*'; if (t >= A('a08')) l1 = 'NEXT STOP: *WORK*';
  s += T(80, 390, l1, { size: fit([l1], 104, 850), fill: C.ink, hi: C.pdark });
  const m = money(t), hit = PAY.reduce((a, [p]) => a + (between(t, p + .1, p + .6) ? sin((t - p - .1) * 50) * 8 * (1 - (t - p - .1) / .5) : 0), 0), pulse = t < 2.4 ? 1 + .03 * sin(t * 6) : 1;
  const ms = abs(m - 500) < .005 ? '$500' : '$' + m.toFixed(2);
  s += G(at(80 + hit, 640, pulse), T(0, 0, ms, { size: 252, fill: t >= A('a05') && t < A('a06') ? C.orange : C.cream, out: C.ink, ow: 30 }));
  for (const [p, c, tx, ty] of PAY) if (t > p && t < p + 1.35) { const q = t - p; s += G(at(tx, ty + 40 - 40 * smooth(prog(q, .05, .4)), pop(q, 0, .22), 5), R(-170, -62, 340, 124, 20, C.cream, 10) + T(0, 40, '−$' + (c % 1 ? c.toFixed(2) : c), { size: 108, fill: C.primary, anchor: 'middle' }), 1 - prog(q, 1.15, .2)); }
  if (between(t, A('a03') + .1, A('a04') - .6)) [0, 1, 2].forEach(i => { const p = A('a03') + .25 + i * .28; s += G(at(624 + i * 96, 748, pop(t, p, .22)), E(0, 0, 40, 40, C.ink) + P('M12 -24 A26 26 0 1 0 12 24 A20 20 0 1 1 12 -24Z', C.yellow)); });
  if (between(t, A('a07') + .1, A('a08') - .3)) s += G(at(880, 870, pop(t, A('a07') + .1, .25), 7), R(-86, -80, 172, 170, 18, C.cream, 10) + R(-86, -80, 172, 46, 18, C.primary, 10) + T(0, 58, String(Math.round(lerp(1, 28, smooth(prog(t, A('a07') + .3, 1.3))))), { size: 98, fill: C.ink, anchor: 'middle', chk: false }));
  return s + endCard(t, T_CTA, cta, '', 1000) + caps;
}
