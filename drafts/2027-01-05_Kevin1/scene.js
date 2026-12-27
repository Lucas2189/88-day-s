// Kevin, episode 1: "This is Kevin. He was here before you."
const DUR = 11.2, T_FACTS = 2.0, T_RUN = 3.8, T_BED = 5.5, T_CTA = 7.0;
const WALL = '#FCD9A8';
function room() {
  let s = R(0, 0, W, 1560, 0, WALL);
  for (let i = 0; i < 9; i++) s += R(i * 130 - 20, 0, 10, 1560, 0, '#F7CD93');
  s += R(0, 1545, W, 400, 0, C.pdark) + R(0, 1545, W, 14, 0, C.ink);
  for (let i = 0; i < 4; i++) s += R(0, 1640 + i * 90, W, 6, 0, '#7E3414');
  return s;
}
function win(t) { // sunny window
  return G(at(925, 960), R(-120, -150, 240, 300, 18, C.sunset, 10) + `<clipPath id="wn"><rect x="-112" y="-142" width="224" height="284" rx="12"/></clipPath><g clip-path="url(#wn)">` + E(20, 40, 66, 66, C.cream) + P('M-130 90 Q-40 30 40 80 T140 70 L140 160 L-130 160Z', C.green) + '</g>' + L([[0, -145], [0, 145]], C.ink, 10) + L([[-115, 0], [115, 0]], C.ink, 10));
}
function bunk(t, top, bottom) { // metal bunk bed; top/bottom = content drawn on each mattress
  const m = '#6B6155'; let s = '';
  for (const x of [90, 990]) s += limb([[x, 1120], [x, 1800]], m, 26, 8);
  s += bottom + R(90, 1660, 900, 34, 10, m, 8);
  s += top + R(90, 1330, 900, 34, 10, m, 8);
  for (let i = 0; i < 3; i++) s += limb([[780, 1430 + i * 100], [900, 1430 + i * 100]], m, 16, 7);
  s += limb([[780, 1290], [780, 1800]], m, 18, 7) + limb([[900, 1290], [900, 1800]], m, 18, 7);
  return s;
}
const mattress = (y, col = C.cream) => R(112, y, 856, 78, 26, col, 9);
const pillow = (x, y) => R(x, y, 210, 84, 38, '#fff', 9);
function blanket(y, h, col, stripe, x0 = 300, x1 = 960) { return P(`M${x0} ${y + h} L${x0} ${y + 40} Q${x0 + 10} ${y} ${x0 + 90} ${y + 6} Q${(x0 + x1) / 2} ${y - 26} ${x1 - 60} ${y + 10} Q${x1} ${y + 14} ${x1} ${y + 60} L${x1} ${y + h}Z`, col, 9) + P(`M${x0 + 4} ${y + h - 34} L${x1 - 4} ${y + h - 34}`, 'none', 14, stripe); }
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, ['KEVIN DOES *NO WORK.*', 'YOU DO. *TRACK*', '*YOUR WORK DAYS.*'], peek(t));
  const inBed = t >= T_BED;
  let s = room() + win(t), kv = '', top, bot = mattress(1590) + pillow(130, 1520) + head(240, 1530, .8, { mood: 'sleep', cap: false, rot: -12 }) + G(at(240, 1530, .8, -12), P('M-84 0 Q-96 -92 0 -96 Q96 -92 84 0 Q60 -46 20 -40 Q-30 -30 -84 0Z', '#5E3A26', 9)) + blanket(1500, 120, C.tealL, C.teal);
  const scare = between(t, T_RUN, T_BED);
  if (inBed) { // Kevin took your bed; you sleep on the floor
    const q = t - T_BED;
    top = mattress(1258) + pillow(130, 1186) + kevin(330, 1190 + 4 * sin(q * 3), .8, { t, mood: 'sleep', pack: false, rot: -8 }) + blanket(1210, 90, C.green, C.greenL, 250);
    s += G('translate(0 60)', bunk(t, top, bot));
    s += [0, 1, 2].map(i => { const p = (q * .8 + i / 3) % 1; return T(560 + 90 * p + i * 18, 1180 - 170 * p, 'Z', { size: 60 + 50 * p, fill: C.ink, op: 1 - p, chk: false }); }).join('');
    // you, on the floor with a tiny towel
    s += G(at(560, 1860), P('M-250 40 Q-240 -60 -90 -56 L210 -40 Q290 -30 300 40Z', C.green, 9) + R(-60, -50, 250, 92, 16, C.orange, 8) + R(-60, -10, 250, 14, 0, C.primary)) + head(300, 1842, .95, { mood: 'flat', look: [.6, -1], blink: blinkAt(t, 1.4), rot: -14, cap: true });
  } else {
    const jump = scare ? 26 * abs(sin((t - T_RUN) * 26)) * (1 - prog(t, T_RUN, 1.2)) : 0;
    const you = head(250, 1206 - jump - (scare ? 40 * pop(t, T_RUN, .2) : 0), 1.08, { mood: scare ? 'scream' : (t > .9 ? 'worry' : 'flat'), look: scare ? [.6, -.9] : [.5, t > .5 ? -1.4 : 0], blink: t < .5 ? 1 : 1 });
    top = mattress(1258) + pillow(130, 1186) + you + blanket(1210, 90, C.green, C.greenL, 190);
    s += G('translate(0 60)', bunk(t, top, bot));
    // Kevin on the wall
    let x = 540, y = 985, run = 0, rot = 0, mood = 'happy', wave = smooth(prog(t, .25, .2)) * (t < 1.9 ? 1 : 0), look = [sin(t * 1.5) * .4, .5], sc = 1.02;
    if (t < .3) y += 0;
    if (between(t, T_FACTS, T_RUN)) sc = 1.02 + .12 * pop(t, T_FACTS, .3) - .12 * smooth(prog(t, 2.75, .1));
    if (between(t, 2.9, 3.75)) { const p = (t - 2.9) / .85, a = -PI / 2 + p * 4 * PI; x = 540 + 210 * sin(p * 4 * PI); y = 985 - 90 * (1 - cos(p * 4 * PI)) / 2 + 40 * sin(p * 8 * PI); run = 1; rot = 14 * cos(p * 4 * PI); }
    if (scare) { const q = t - T_RUN; mood = 'scream'; look = [-.5, .9]; if (q < .55) { y -= 40 * abs(sin(q * 26)) * (1 - q); x += 6 * sin(q * 90); } else { run = 1; x += 1250 * Math.pow((q - .55) / .8, 1.6); rot = 10; } }
    if (run && !scare) for (let i = 1; i < 4; i++) { const p = clamp((t - .035 * i - 2.9) / .85); s += G('', kevin(540 + 210 * sin(p * 4 * PI), 985 - 90 * (1 - cos(p * 4 * PI)) / 2 + 40 * sin(p * 8 * PI), sc, { t: t - .035 * i, run: 1 }), .16 / i); }
    if (scare && t > T_RUN + .55) for (let i = 0; i < 5; i++) s += L([[x - 330 - 60 * (i % 2), y - 120 + i * 60], [x - 480 - 90 * (i % 2), y - 120 + i * 60]], C.pdark, 10);
    s += kevin(x, y, sc, { t, run, wave, look, mood, rot, blink: blinkAt(t, 1.6, .5) });
  }
  // text
  s += header('EAZY88 · BACKPACKER LIFE', false);
  const D = { fill: C.ink, hi: C.primary, size: 138 };
  if (t < T_FACTS) s += block(['THIS IS *KEVIN.*', 'HE WAS HERE', 'BEFORE YOU.'], 318, { ...D, size: 124, lh: 1.12 }).svg;
  else if (t < T_RUN) s += [['BIG.', 2.0], ['HAIRY.', 2.4], ['*VERY FAST.*', 2.85]].map(([w, a], i) => t < a ? '' : G(at(80, 425 + i * 132, pop(t, a, .22)), T(0, 0, w, { ...D, size: 128 }))).join('');
  else if (t < T_BED) s += block(["BUT HE'D RATHER", '*RUN THAN BITE.*'], 318, D).svg + (t > T_RUN + .06 && t < T_RUN + 1.0 ? G(at(270, 1085, pop(t, T_RUN + .06, .2), -7), shout(0, 0, 'AAAH!', { size: 120, fill: C.cream })) + G(at(770, 790, pop(t, T_RUN + .16, .2), 8), shout(0, 0, 'AAAH!', { size: 104, fill: C.orange })) : '');
  else s += block(['KEVIN PAYS', '*NO RENT.*'], 318, D).svg + G(at(360, 800, pop(t, T_BED + .55, .3), -5), R(-190, -70, 380, 140, 20, C.cream, 9) + E(-150, 0, 13, 13, WALL, 7) + T(24, 34, 'RENT: *$0*', { size: 82, fill: C.ink, hi: C.green, anchor: 'middle' }));
  return s + endCard(t, T_CTA, ['KEVIN DOES *NO WORK.*', 'YOU DO. *TRACK*', '*YOUR WORK DAYS.*'], peek(t));
}
function peek(t) { const q = t - T_CTA; return kevin(540, 340 - 8 * sin(q * 3) + 220 * (1 - outBack(clamp((q - .5) / .4))), .92, { t, wave: q > .9 ? 1 : 0, look: [0, .8], blink: blinkAt(t, 1.8) }); }
