// No bigger betrayal than the hostel dryer that ate $4 and did nothing.
const T_OPEN = .35, T_SOCK = 3.0, T_FIX = 5.2, T_CTA = 7.8, DUR = 12.0;
const TILE = '#CFE9DF';
function room() {
  let s = R(0, 0, W, 1560, 0, C.tealL); for (let y = 0; y < 1560; y += 130) for (let x = (y / 130) % 2 ? -90 : 0; x < W; x += 180) s += R(x + 5, y + 5, 170, 120, 8, (x + y) % 7 ? '#5FBFA6' : '#68C6AD');
  return s + R(0, 1540, W, 400, 0, C.n3) + R(0, 1540, W, 12, 0, C.ink) + [0, 1, 2, 3, 4, 5, 6].map(i => L([[540 + (i - 3) * 150, 1556], [540 + (i - 3) * 300, 1920]], '#C9BFAE', 6)).join('') + L([[0, 1690], [1080, 1690]], '#C9BFAE', 6);
}
function drip(x, y0, y1, p, s = 1) { const y = lerp(y0, y1, p * p); return G(at(x, y, s), P('M0 -22 Q18 6 0 16 Q-18 6 0 -22Z', '#fff', 7)); }
function shirt(x, y, s, col, r = 0, wet = 1) { return G(at(x, y, s, r), P('M-60 -80 Q0 -50 60 -80 L150 -30 L116 40 L84 20 L92 150 Q40 170 0 150 Q-40 172 -92 150 L-84 20 L-116 40 L-150 -30Z', col, 9) + (wet ? P('M-84 96 Q-40 70 0 100 T88 92 L92 150 Q40 170 0 150 Q-40 172 -92 150Z', mix(col, C.ink, .28)) + P('M-60 -80 Q0 -50 60 -80', 'none', 8) : '')); }
function sock(x, y, s, col, r = 0) { return G(at(x, y, s, r), P('M-34 -110 L34 -110 L38 20 Q104 40 108 76 Q104 104 60 104 L-10 100 Q-44 92 -40 40Z', col, 9) + R(-40, -122, 80, 34, 12, C.cream, 8) + P('M70 44 Q96 66 78 102', 'none', 8)); }
// the dryer: dials = eyes, coin slot = mouth, door = belly
function dryer(t, o = {}) {
  const { open = 0, look = [0, 0], smug = 0, burp = 0, tumble = 1 } = o; let s = E(0, 640, 380, 30, 'rgba(51,45,38,.28)');
  s += R(-350, -330, 700, 960, 46, C.cream, 12) + R(-350, -330, 700, 240, 46, C.n3, 12) + R(-344, -120, 688, 36, 0, C.cream) + L([[-346, -94], [346, -94]], C.ink, 10);
  const lid = smug ? .52 : 1;
  for (const d of [-1, 1]) s += E(d * 90, -218, 58, 58, '#fff', 10) + E(d * 90 + look[0] * 24, -218 + look[1] * 20, 26, 26, C.ink) + E(d * 90 + look[0] * 24 - 8, -226 + look[1] * 20, 8, 8, '#fff') + (smug ? P(`M${d * 90 - 60} ${-222} A60 60 0 0 1 ${d * 90 + 60} ${-222}Z`, C.n3, 9) : '');
  s += R(-316, -290, 128, 62, 12, C.ink) + T(-252, -244, o.disp ?? '$4', { size: 44, fill: C.greenL, anchor: 'middle', chk: false }) + R(208, -286, 84, 14, 7, C.ink) + R(208, -256, 84, 14, 7, C.ink);
  s += burp ? E(0, -138, 30, 24, C.ink) : P('M-40 -146 Q10 -118 52 -156', 'none', 11);
  // drum
  s += E(0, 250, 262, 262, '#9A9184', 12) + E(0, 250, 212, 212, C.ink, 8) + `<clipPath id="dr"><circle cx="0" cy="250" r="206"/></clipPath><g clip-path="url(#dr)">` + (o.inside ?? '') + '</g>';
  // door (scales as it swings open to the left)
  const k = lerp(1, -.62, open), dx = -262;
  s += `<g transform="translate(${dx} 250) scale(${Math.abs(k) < .04 ? .04 : k.toFixed(3)} 1)">` + `<circle cx="262" cy="0" r="238" fill="${open > .5 ? C.n3 : 'none'}" stroke="${C.ink}" stroke-width="62"/><circle cx="262" cy="0" r="238" fill="none" stroke="${C.n1}" stroke-width="42"/>` + (open < .5 ? P('M150 -120 Q200 -170 262 -170', 'none', 14, 'rgba(255,255,255,.75)') : E(262, 0, 206, 206, '#B9DCD2', 9)) + '</g>';
  return s;
}
function puddle(t, w) { return w <= 0 ? '' : E(520, 1700, 330 * w, 52 * w, C.teal, 9) + E(470, 1690, 120 * w, 14 * w, '#5FBFA6'); }
function frame(t) {
  const cta = ['DRYERS EAT SOCKS.', 'KEEP YOUR PAYSLIPS', '*IN ONE PLACE.*'];
  if (t >= T_CTA + .45) return endCard(t, T_CTA, cta);
  let s = room() + header('EAZY88 · BACKPACKER LIFE', false);
  const cy = 1100, op = smooth(prog(t, T_OPEN, .28)), shake = t < T_OPEN ? 7 * sin(t * 90) : 0;
  const D = { fill: C.ink, hi: C.pdark };
  if (t < T_FIX) {
    const spin = t < T_OPEN ? t * 500 : 0, late = t >= T_SOCK;
    let inside = G(at(0, 250, 1, spin), shirt(-60, 60, .95, C.primary, -30) + shirt(80, 80, .85, C.green, 24) + (late ? '' : sock(20, -20, .8, C.yellow, 40)));
    inside += E(0, 440, 200, 40, C.teal);
    const b = between(t, T_SOCK + .75, T_SOCK + 1.5);
    s += puddle(t, .25 + .75 * smooth(prog(t, .5, 1.6))) + G(at(540 + shake + (b ? 6 * sin(t * 60) : 0), cy, 1.0), dryer(t, { open: op, look: late ? [-.9 * (t < T_SOCK + .7 ? 1 : 0), .2] : [.2, .7], smug: 1, burp: b, disp: t < T_OPEN ? '0:01' : 'DONE', inside }));
    if (t > T_OPEN + .1) { // wet pile hanging out of the drum
      const q = t - T_OPEN - .1, sl = outBack(clamp(q / .3));
      s += G(at(560, 1420 + 40 * (1 - sl), 1), shirt(110, 60, 1.12, C.green, 14) + shirt(-100, 40, 1.15, C.primary, -12) + (late ? '' : sock(20, 60, 1.0, C.yellow, 8)));
      for (let i = 0; i < 7; i++) { const p = ((t * 1.15 + i * .37) % 1); s += drip([380, 470, 560, 640, 720, 430, 680][i], 1590, 1700, p, .9); s += G('', E([380, 470, 560, 640, 720, 430, 680][i], 1702, 60 * p, 12 * p, 'none', 6, C.cream), 1 - p); }
    }
    if (!late) {
      s += block(['NO BIGGER *BETRAYAL*', 'THAN THE HOSTEL DRYER', 'THAT ATE *$4*', 'AND DID *NOTHING.*'], 312, { ...D, size: 106, lh: 1.13 }).svg;
      const pl = (a, x, y, r) => between(t, a, a + .6) ? G(at(x, y, pop(t, a, .15), r), shout(0, 0, 'PLOP.', { size: 96 })) : '';
      s += pl(.7, 225, 1385, -9) + pl(1.45, 815, 1300, 8) + pl(2.2, 235, 1390, 6);
    } else {
      const q = t - T_SOCK;
      s += block(['ALSO:', 'ONE SOCK IS *GONE.*'], 325, { ...D, size: 140 }).svg;
      s += G(at(250, 1640 - 90 * (outBack(clamp(q / .3))), 1), limb([[-60, 420], [0, 120]], C.green, 74, 10) + E(0, 84, 48, 46, C.cream, 9) + sock(0, 20, 1.15, C.yellow, 6 * sin(t * 8)) + E(-6, -70, 44, 34, C.cream, 9));
      if (q > .35) s += G(at(430, 1500, pop(q, .35, .2)), T(0, 0, '?', { size: 190, out: C.ink, ow: 24, fill: C.cream, anchor: 'middle' }));
      if (b) s += G(at(760, 830, pop(t, T_SOCK + .78, .2), 9), shout(0, 0, 'BURP.', { size: 130, fill: C.sun }));
      if (q > .78) s += G(at(540, 990, 1, 0), P(`M-24 -34 L24 -34 L30 ${60 + 10 * sin(t * 9)} Q0 ${84 + 10 * sin(t * 9)} -30 ${60 + 10 * sin(t * 9)}Z`, C.yellow, 9));
    }
  } else {
    const q = t - T_FIX, ro = q * 900;
    s += block(['NEXT TIME:', '*HIGH SPIN* FIRST,', 'DRYER SECOND.'], 318, { ...D, size: 126, lh: 1.12 }).svg;
    // washing machine, spinning hard
    const jx = 5 * sin(t * 70); let ins = G(at(0, 250, 1, ro), E(0, 0, 206, 206, '#5FBFA6') + P('M0 0 Q80 -160 190 -60 Q90 -40 0 0 M0 0 Q100 130 -20 200 Q-10 90 0 0 M0 0 Q-180 30 -170 -90 Q-80 -50 0 0', C.primary, 8) + P('M0 0 Q-60 -150 60 -190 Q20 -90 0 0', C.yellow, 8));
    s += G(at(540 + jx, cy + 78, .98), dryer(t, { open: 0, look: [.3 * sin(t * 40), .3 * cos(t * 40)], smug: 0, disp: 'SPIN', inside: ins }));
    for (let i = 0; i < 10; i++) { const p = (q * 1.8 + i / 10) % 1, a = -PI * (i / 9); s += G('', drip(540 + (330 + 260 * p) * cos(a), 1350 + (240 + 200 * p) * sin(a) + 260 * p * p, 1350 + (240 + 200 * p) * sin(a) + 260 * p * p, 0, 1.1), 1 - p); }
    s += G(at(770, 1300, pop(q, .3, .25) * (1 + .04 * sin(t * 20)), 8), shout(0, 0, 'WHIRRR!', { size: 104, fill: C.sun }));
    s += G('', chip(510, 776, 'Less water in = less time in the dryer', { size: 36 }), prog(q, .7, .25));
  }
  return s + endCard(t, T_CTA, cta);
}
