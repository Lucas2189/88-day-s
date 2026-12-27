// "How ya going?" is not a question
const T_YOU = 1.45, T_FAR = 3.9, T_SHEEP = 5.4, T_ANS = 7.2, T_CTA = 9.7, DUR = 13.9;
const CTA = ['SAVE THE STORY FOR LATER.', '*TRACK YOUR DAYS NOW.*'], GY = 1330;
const O = { size: 200, out: C.ink, ow: 26, hi: C.yellow, lh: 1.09 };
function paddock(t, pan = 0) {
  let s = `<defs><linearGradient id="pk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.sunset}"/><stop offset="1" stop-color="${C.sun}"/></linearGradient></defs>` + R(0, 0, W, GY, 0, 'url(#pk)') + E(780 - pan * .1, 900, 140, 140, C.cream) + rays(780 - pan * .1, 900, 1500, 14, C.cream, t * .06, .18);
  s += P(`M-20 ${GY - 120} Q260 ${GY - 230} 560 ${GY - 130} T1100 ${GY - 160} L1100 ${GY + 20} L-20 ${GY + 20}Z`, C.leaf, 9) + R(0, GY - 60, W, 720, 0, C.green) + R(0, GY - 64, W, 9, 0, C.ink) + P(`M0 ${GY + 60} L1080 ${GY + 60} L1080 ${GY + 190} L0 ${GY + 190}Z`, '#D98B57', 9);
  for (let i = 0; i < 24; i++) { const X = ((i * 317 - pan) % 1200 + 1200) % 1200 - 60, Y = GY + 250 + (i * 211) % 330; s += P(`M${X - 16} ${Y} L${X - 8} ${Y - 26} L${X} ${Y} L${X + 9} ${Y - 30} L${X + 18} ${Y}`, 'none', 6, C.greenD); }
  return s;
}
const fence = (y, z = 1) => [-20, 34].map(d => R(-20, y - 130 * z + d * 1.6 * z, W + 40, 26 * z, 8, '#C98A52', 9)).join('') + [0, 1, 2, 3, 4].map(i => R(20 + i * 250, y - 190 * z, 40 * z, 220 * z, 8, '#8A5A3C', 10)).join('');
// the workmate: boss bust on walking legs
function mate(x, y, s, t, o = {}) {
  const a = sin(t * 10) * (o.stop ? 0 : 1), up = 10 * abs(cos(t * 10)) * (o.stop ? 0 : 1), leg = (k, c) => limb([[k > 0 ? 30 : -30, -230], [30 * k + 20 * a * k, -120], [60 * a * k, -24]], c, 74, 10) + R(60 * a * k - 40, -44, 108, 46, 18, C.ink, 9);
  return G(at(x, y, s), leg(-1, '#4A443C') + leg(1, '#6B6155') + G(at(0, -640 - up), `<clipPath id="${o.id ?? 'mt'}"><rect x="-300" y="-240" width="600" height="670"/></clipPath><g clip-path="url(#${o.id ?? 'mt'})">` + boss(0, 0, 1, { t, talk: o.talk, look: o.look ?? [.6, 0], blink: blinkAt(t, 2.1) }) + '</g>' + L([[-226, 424], [226, 424]], C.ink, 12) + (o.wave ? limb([[190, 250], [300, 120], [290 + 24 * sin(t * 14), -20]], C.sun, 60, 10) + E(290 + 24 * sin(t * 14), -40, 38, 36, C.cream, 10) : '')));
}
const wool = c => c.map(k => E(k[0], k[1], k[2] + 10, k[2] + 10, C.ink)).join('') + c.map(k => E(k[0], k[1], k[2], k[2], '#fff')).join('');
function sheep(x, y, s, t, o = {}) {
  const c = o.chew ? 5 * sin(t * 9) : 0; let b = [-70, -30, 50, 90].map(k => R(k - 14, 50, 28, 96, 8, C.ink)).join('');
  b += wool([[-120, -10, 62], [-90, -76, 60], [-20, -106, 66], [60, -100, 64], [124, -60, 60], [150, 6, 56], [110, 66, 56], [30, 80, 60], [-60, 72, 60], [0, -10, 110], [70, -10, 90]]) + [[-70, -30], [10, -50], [60, 20], [-30, 34]].map(p => P(`M${p[0] - 24} ${p[1]} q24 -26 48 0`, 'none', 8, C.n3)).join('');
  b += G(at(-150, -66, 1, o.tilt ?? 0), P('M-58 -30 Q-128 -44 -120 4 Q-86 22 -54 2Z M58 -30 Q128 -44 120 4 Q86 22 54 2Z', '#E9DCC6', 10) + P('M-66 -44 Q-70 92 0 110 Q70 92 66 -44 Q0 -84 -66 -44Z', '#E9DCC6', 11) + wool([[-44, -62, 30], [-8, -82, 34], [34, -74, 32], [54, -50, 26], [0, -54, 34]]) + eyes(0, -2, 32, o.big ? 27 : 22, o.look ?? [0, 0], blinkAt(t, 2.4), .62) + P(`M-14 52 L14 52 L0 66Z M0 66 L0 ${78 + c * .4}`, C.ink, 6) + P(`M-22 ${84 + c * .5} Q0 ${96 + c} 22 ${84 + c * .5}`, 'none', 7) + (o.sad ? L([[-56, -44], [-22, -56]], C.ink, 8) + L([[56, -44], [22, -56]], C.ink, 8) : ''));
  return G(at(x, y, s), b);
}
const STORY = ['“Well, I slept badly,', 'my back hurts,', 'and my ex texted…”'];
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA);
  let s;
  if (t < T_FAR) {
    s = paddock(t) + fence(GY - 20);
    const q = t - T_YOU, mx = t < T_YOU ? lerp(270, 430, smooth(t / T_YOU)) : lerp(430, 990, smooth(clamp(q / 2.4))), mz = t < T_YOU ? .84 : lerp(.84, .2, smooth(clamp(q / 2.4))), my = t < T_YOU ? 1700 : lerp(1700, GY + 60, smooth(clamp(q / 2.2)));
    if (t >= T_YOU) s += mate(mx, my, mz, t, { talk: 0, look: [.9, 0] });
    s += youWalk(t < T_YOU ? 850 : lerp(850, 300, smooth(clamp(q / .5))), 1790, 1.22, { t, mood: t < T_YOU ? 'flat' : 'worry', look: [t < T_YOU ? -.9 : .3, -.1], blink: blinkAt(t, 1.9), arm: t < T_YOU ? null : [100, -250 + 16 * sin(t * 9)] }).replace(/^<g transform="translate\((\S+) (\S+)\) rotate\(0.00\) scale\((\S+) (\S+)\)">/, (m, a, b, c, d) => t < T_YOU ? `<g transform="translate(${a} ${b}) scale(-${c} ${d})">` : m);
    if (t < T_YOU) s += mate(mx, my, mz, t, { talk: 1, look: [.9, 0], wave: 1 }) + bubble(430, 1010, ['“How ya going?”'], mx + 20, 1090, { size: 72 });
    else { const n = clamp(Math.floor((q - .25) / .5) + 1, 0, 3); if (n) s += bubble(500, 1080 + (n - 1) * 0, STORY.slice(0, n), 330, 1200, { size: 60 }); }
    s += header('EAZY88 · AUSSIE BOSS GUIDE', false) + block(['“HOW YA GOING?”', 'IS *NOT* A QUESTION.'], 304, { ...O, size: 180 }).svg;
  } else if (t < T_SHEEP) { // he is a dot, you are talking to a fence
    const q = t - T_FAR; s = paddock(t, 0) + mate(850, GY + 20, lerp(.14, .09, q / 1.5), t, { look: [.9, 0] });
    s += G(at(850, GY - 170, pop(q, .25, .25)), chip(0, 0, 'HIM', { size: 56, f: 'a', fill: C.cream, col: C.ink, sw: 9, padX: 26 }) + P('M-16 60 L16 60 L0 84Z', C.ink)) + (q > .5 ? G(at(0, 0), bubble(400, 1130, ['“…so anyway,”'], 290, 1240, { size: 62 })) : '');
    s += fence(1800, 1.25) + youWalk(250, 1880, 1.3, { t, mood: 'flat', look: [.9, 0], blink: blinkAt(t, .9), arm: [100, -250] }) + header('EAZY88 · AUSSIE BOSS GUIDE', false) + block(['HE LEFT AT', '*“WELL.”*'], 304, { ...O, size: 220 }).svg;
  } else if (t < T_ANS) { // the sheep listens
    const q = t - T_SHEEP, z = 1 + .05 * q; s = paddock(t, 0) + G(`translate(540 1300) scale(${z.toFixed(3)}) translate(-540 -1300)`, sheep(760, 1420, 1.75, t, { chew: 1, big: 1, sad: 1, look: [-.7, .1], tilt: -6 + 3 * sin(t * 2) }) + fence(1700, 1.3) + you(230, 1500, 1.25, { mood: 'worry', look: [.9, 0], blink: blinkAt(t, 1.4), t }));
    s += header('EAZY88 · AUSSIE BOSS GUIDE', false) + block(['THE SHEEP IS', '*WORRIED* ABOUT YOU.'], 304, { ...O, size: 190 }).svg;
    if (q > .55) s += G(at(700, 940, pop(q, .55, .22), 4), chip(0, 0, 'Baa?', { size: 72, fill: C.cream, col: C.ink, sw: 9 }));
  } else { // the right answer, without stopping
    const q = t - T_ANS; s = R(0, 0, W, H, 0, C.greenD) + rays(510, 1100, 1800, 16, C.cream, t * .12, .1) + R(0, 1700, W, 240, 0, '#D98B57', 10);
    s += mate(lerp(-160, 1180, q / 2.6), 1760, .82, t, { id: 'm2', talk: q < .8 ? 1 : 0, look: [.9, 0], wave: q < 1 ? 1 : 0 }) + G(`translate(${lerp(1120, -140, q / 2.6).toFixed(1)} 1850) scale(-1.25 1.25)`, youWalk(0, 0, 1, { t, walk: 1, mood: 'happy', look: [.5, 0] }));
    s += header('EAZY88 · AUSSIE BOSS GUIDE') + T(80, 372, 'CORRECT ANSWER:', { size: 88 }) + G(at(0, 14 * (1 - outCubic(q / .25))), block(['“GOOD THANKS,', '*YOU?*”'], 410, { ...O, size: 210 }).svg);
    if (q > 1.05) s += stampMark(t, T_ANS + 1.05, 510, 980, 'KEEP WALKING.', C.primary, { size: 124, rot: -4 });
  }
  return s + endCard(t, T_CTA, CTA);
}
