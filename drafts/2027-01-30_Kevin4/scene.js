// Kevin, episode 4: hostel rules
const TR = [1.6, 3.4, 5.2, 7.0], T_EYE = 9.0, T_CTA = 10.6, DUR = 14.8;
const CTA = ['KEVIN HAS NO PHONE.', '*YOU DO. TRACK YOUR DAYS.*'];
const O = { size: 200, out: C.ink, ow: 26, hi: C.yellow, lh: 1.09 };
const badge = (x, y, s, t) => G(at(x, y, s, 5 * sin(t * 4)), R(-88, -40, 176, 92, 14, C.cream, 9) + R(-88, -40, 176, 34, 14, C.primary, 0) + R(-88, -40, 176, 92, 14, 'none', 9) + T(0, 38, 'BOSS', { size: 44, fill: C.ink, anchor: 'middle', chk: false }));
const kev = (x, y, s, t, o = {}) => G(at(x, y, s), kevin(0, 0, 1, { t, pack: false, blink: blinkAt(t, 1.7), ...o }) + badge(0, 118, .72, t));
// headphones on Kevin's head
const cans = P('M-104 -10 Q-112 -128 0 -132 Q112 -128 104 -10', 'none', 34) + P('M-104 -10 Q-112 -128 0 -132 Q112 -128 104 -10', 'none', 16, C.primary) + R(-132, -50, 52, 92, 24, C.primary, 10) + R(80, -50, 52, 92, 24, C.primary, 10);
const box = (x, y, w, lab, col, open) => G(at(x, y), R(-w / 2, -112, w, 112, 18, col, 10) + (open ? '' : R(-w / 2 - 12, -140, w + 24, 40, 14, C.cream, 10)) + R(-w / 2 + 20, -84, w - 40, 62, 8, '#fff', 6) + T(0, -34, lab, { size: fit([lab], 52, w - 62), fill: C.ink, anchor: 'middle', chk: false }));
const tphone = (x, y, s, lab, t, i) => G(at(x + 5 * sin(t * 60 + i), y, s, 9 * sin(t * 46 + i * 2)), R(-66, -104, 132, 208, 26, C.ink) + R(-54, -86, 108, 166, 14, i % 2 ? C.yellow : C.sunset) + T(0, 6, lab, { size: 52, fill: C.ink, anchor: 'middle', chk: false }) + P('M-24 40 Q-22 18 0 18 Q22 18 24 40 L30 52 L-30 52Z', C.ink)) + [-1, 1].map(k => P(`M${x + k * 84 * s} ${y - 60 * s} q${k * 20} 30 0 60`, 'none', 7, C.cream)).join('');
const quav = (x, y, s, r, col) => G(at(x, y, s, r), L([[18, 30], [18, -56], [66, -70], [66, 14]], C.ink, 22) + L([[18, 30], [18, -56], [66, -70], [66, 14]], col, 9) + E(0, 34, 24, 18, col, 7) + E(48, 18, 24, 18, col, 7));
function rule(n, q, l) { // number + title
  return G(at(0, 30 * (1 - outCubic(q / .22))), G(at(150, 384, .7 + .3 * pop(q, 0, .25), -6), E(0, 0, 82, 82, C.yellow, 13) + T(0, 52, String(n), { size: 144, fill: C.ink, anchor: 'middle', chk: false })) + block(l, 300, { ...O, x: 262, maxW: 674, size: 172 }).svg, prog(q, 0, .1));
}
const LV = [
  { bg: C.teal, l: ['LABEL', 'YOUR FOOD.'], art(t, q) { // the fridge
    let s = R(130, 720, 780, 1240, 40, '#EDE6DA', 14) + R(176, 766, 688, 1200, 24, '#CDE9E2', 10) + [1050, 1330].map(y => R(176, y, 688, 22, 0, '#fff', 8)).join('');
    s += box(330, 1050, 250, "TOM'S", C.greenL) + box(680, 1050, 300, "ALSO TOM'S", C.orange) + G(at(750, 1330), P('M-40 0 L-52 -130 L52 -130 L40 0Z', C.primary, 10) + R(-60, -152, 120, 30, 8, C.cream, 9)) + box(400, 1330, 400, "TOM'S. SERIOUSLY.", C.sunset, 1);
    const sl = (q * 2.2) % 1; for (const k of [-34, 0, 34]) for (const [c, w] of [[C.ink, 20], [C.sun, 9]]) s += L([[560 + k * .5, 1222], [628 + k * .6 + 12 * sin(t * 9 + k), 1300], [600 + k * .5, 1420], [520 + k * .4, 1690 - 20 * sl]], c, w);
    return s + kev(520, 1620 + 5 * sin(t * 18), 1.4, t, { look: [.4, -.8], mood: 'happy' }) + E(520, 1688, 44 + 5 * sin(t * 18), 30 + 9 * sin(t * 18), C.pdark, 9) + [0, 1, 2].map(i => L([[498 + i * 22, 1682], [500 + i * 26, 1726 + 6 * sin(t * 14 + i)]], C.ink, 17) + L([[498 + i * 22, 1682], [500 + i * 26, 1726 + 6 * sin(t * 14 + i)]], C.sun, 8)).join('');
  } },
  { bg: C.primary, l: ['ONE ALARM.', '*NOT NINE.*'], art(t, q) {
    let s = ''; for (let i = 0; i < 9; i++) if (q > .08 + i * .09) s += tphone(230 + (i % 3) * 280, 850 + Math.floor(i / 3) * 214, .92 * pop(q, .08 + i * .09, .16), `5:0${i}`, t, i);
    return s + kev(510, 1630, 1.35, t, { mood: 'scream', look: [sin(t * 16), -.9] });
  } },
  { bg: C.greenD, l: ['HEADPHONES.', '*ALWAYS.*'], art(t, q) {
    const b = abs(sin(t * 9.4)); let s = P('M150 1130 Q150 900 250 880 L410 880 Q510 900 510 1130Z', C.yellow, 11) + pal(330, 800, .95, { t, style: 'curly', mood: 'happy', rot: 9 * sin(t * 9.4), blink: 0.1 }) + G(at(270, 1160, 1 + .04 * b), R(-150, -230, 300, 460, 34, C.ink, 12) + E(0, -120, 74, 74, '#6B6155', 10) + E(0, -120, 28 + 10 * b, 28 + 10 * b, C.cream, 8) + E(0, 84, 112, 112, '#6B6155', 10) + E(0, 84, 46 + 16 * b, 46 + 16 * b, C.cream, 9));
    for (let i = 0; i < 5; i++) { const p = (t * .8 + i / 5) % 1; s += G('', quav(430 + 480 * p, 1080 - 240 * sin(p * 2.4 + i * .5) + i * 24, .9 + .5 * p, 20 * sin(t * 6 + i), i % 2 ? C.yellow : C.cream), sin(p * PI)); }
    return s + G(at(640, 1590 + 8 * sin(t * 4.7), 1.45), kevin(0, 0, 1, { t, pack: false, mood: 'sleep' }) + badge(0, 118, .72, t) + cans);
  } },
  { bg: C.sunset, l: ['LOG YOUR DAYS', '*THE SAME DAY.*'], art(t, q) {
    const n = q < .5 ? 0 : 1; let s = G(at(510, 990, 1, -2), R(-330 + 14, -240 + 16, 660, 560, 34, 'rgba(20,17,13,.3)') + R(-330, -240, 660, 560, 34, C.cream, 13) + R(-330, -240, 660, 140, 34, C.pdark, 13) + [-190, 190].map(k => R(k - 14, -290, 28, 100, 14, '#CFC4B4', 9)).join('') + T(0, -136, 'TODAY', { size: 110, anchor: 'middle', chk: false }) + T(-20, 78, 'WORKED?', { size: 128, fill: C.ink, anchor: 'middle', chk: false }) + R(-70, 126, 140, 140, 22, '#fff', 12) + (n ? L([[-44, 196], [-8, 236], [lerp(-8, 84, prog(q, .62, .12)), lerp(236, 106, prog(q, .62, .12))]], C.greenD, 30) : ''));
    return s + kev(510, 1610, 1.45, t, { mood: 'happy', look: [0, -1], wave: n }) ;
  } },
];
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA, peek(t));
  let s;
  if (t < TR[0]) { // reception desk
    s = R(0, 0, W, H, 0, C.primary) + rays(510, 1100, 1800, 16, C.sun, t * .15, .22) + G(at(510, 1200 + 8 * sin(t * 6), 2.05), kevin(0, 0, 1, { t, pack: false, blink: blinkAt(t, 1.7), wave: 1, look: [.5 * sin(t * 3), -.2], mood: 'happy' }) + badge(0, 103, .6, t));
    s += R(-20, 1520, W + 40, 420, 0, '#8A5A3C', 13) + R(-20, 1500, W + 40, 60, 0, '#C98A52', 13) + G(at(250, 1480), P('M-70 0 A70 62 0 0 1 70 0Z', C.yellow, 11) + E(0, -68, 13, 11, C.ink) + R(-86, -4, 172, 22, 8, C.ink)) + G(at(720, 1690, 1, -2), R(-230, -84, 460, 168, 20, C.cream, 11) + T(0, 40, 'RECEPTION', { size: 108, fill: C.ink, anchor: 'middle', chk: false }));
    return s + header('KEVIN · EPISODE 4') + block(["KEVIN'S", '*HOSTEL* RULES'], 304, { ...O, size: 220 }).svg;
  }
  if (t < T_EYE) {
    const k = TR.filter(x => t >= x).length - 1, r = LV[k], q = t - TR[k];
    s = R(0, 0, W, H, 0, k ? LV[k - 1].bg : C.primary) + `<circle cx="510" cy="1100" r="${(1900 * outCubic(q / .3)).toFixed(0)}" fill="${r.bg}"/>` + rays(510, 1100, 1800, 16, C.cream, t * .1, .1) + G(at(0, 60 * (1 - outCubic(q / .25))), r.art(t, q));
    return s + header('KEVIN · EPISODE 4') + rule(k + 1, q, r.l);
  }
  const q = t - T_EYE, fl = .5 + .12 * sin(t * 13) + .08 * sin(t * 23); // campfire confession
  s = R(0, 0, W, H, 0, C.bg) + `<circle cx="510" cy="1560" r="900" fill="${C.pdark}" opacity="${fl.toFixed(2)}"/><circle cx="510" cy="1600" r="560" fill="${C.primary}" opacity="${(fl * .8).toFixed(2)}"/>`;
  s += G(at(510, 1210, lerp(1.9, 2.25, clamp(q / 1.6))), kevin(0, 0, 1, { t: t * .4, pack: false, look: [.75, -.5], mood: 'flat' })) + G(at(510, 1840, 1.5), [[-70, 1, 0], [70, 1, 2], [0, 1.6, 1]].map(([x, z, p]) => G(at(x, 0, z), P(`M-54 10 Q-70 -60 ${-14 + 10 * sin(t * 12 + p)} ${-130 - 14 * sin(t * 15 + p)} Q0 -70 30 -90 Q66 -40 50 10Z`, C.sunset, 9) + P(`M-28 10 Q-34 -36 ${4 * sin(t * 14 + p)} -72 Q34 -30 26 10Z`, C.yellow))).join('') + limb([[-120, 24], [120, 6]], '#8A5A3C', 34, 9));
  return s + header('KEVIN · EPISODE 4') + block(["“YOU'LL FORGET.", ...(q > .6 ? ["*I'VE SEEN IT.”*"] : [])], 304, { ...O, size: 190, maxW: 850 }).svg + endCard(t, T_CTA, CTA, peek(t));
}
function peek(t) { const q = t - T_CTA; return kevin(540, 340 - 8 * sin(q * 3) + 220 * (1 - outBack(clamp((q - .5) / .4))), .92, { t, mood: 'happy', wave: q > 1.4 ? 1 : 0, look: [0, .3] }); }
