// What did your Aussie boss just say? (A/B quiz)
const T0 = 1.9, RD = 3.95, REV = 2.45, TQ = T0 + 4 * RD, T_CTA = TQ + 1.6, DUR = Math.round((T_CTA + 4.4) * 30) / 30;
const CTA = ["YOU DON'T NEED TO", 'UNDERSTAND THE BOSS TO', '*TRACK YOUR WORK DAYS.*'];
const angry = t => [0, 1, 2].map(i => { const p = (t * 1.3 + i / 3) % 1; return E(-104 - 46 * p, -60 - 70 * p, 14 + 18 * p, 12 + 16 * p, '#fff', 6) + E(104 + 46 * p, -60 - 70 * p, 14 + 18 * p, 12 + 16 * p, '#fff', 6); }).join('') + G(at(4 * sin(t * 40), 0), E(0, 0, 86, 88, C.primary, 10) + L([[-52, -40], [-14, -20]], C.ink, 11) + L([[52, -40], [14, -20]], C.ink, 11) + E(-28, -4, 9, 11, C.ink) + E(28, -4, 9, 11, C.ink) + R(-34, 30, 68, 32, 12, '#fff', 8) + L([[-10, 32], [-10, 60]], C.ink, 5) + L([[12, 32], [12, 60]], C.ink, 5)) + G(at(0, 132, 1, 14 * sin(t * 6)), E(0, 0, 26, 20, C.tealL, 8) + E(0, 0, 9, 9, C.cream, 6));
const lunch = t => P('M-120 30 L120 30 L96 96 L-96 96Z', C.tealL, 10) + G(at(-30, -34, 1, -24 + 5 * sin(t * 4)), P('M-80 24 L80 24 L70 -8 Q0 -60 -70 -8Z', '#E9B872', 9) + R(-86, 18, 172, 20, 8, C.leaf, 7) + R(-80, 36, 160, 26, 10, '#E9B872', 8)) + G(at(76, -76 + 8 * sin(t * 5), 1, 20), E(0, 0, 32, 32, C.primary, 9) + L([[0, -30], [8, -48]], C.greenD, 9));
const tan = t => rays(0, -10, 170, 12, C.yellow, t * .5, .7) + E(0, 0, 84, 86, '#C98A52', 10) + R(-70, -34, 62, 38, 14, C.ink, 6) + R(8, -34, 62, 38, 14, C.ink, 6) + L([[-10, -22], [10, -22]], C.ink, 9) + P('M-30 34 Q0 62 30 34', 'none', 9);
const swirl = (x, y, t) => { let d = ''; for (let i = 0; i < 40; i++) { const a = i * .42 + t * 5, r = i * .72; d += `${i ? 'L' : 'M'}${(x + r * cos(a)).toFixed(1)} ${(y + r * sin(a)).toFixed(1)}`; } return E(x, y, 34, 34, '#fff', 8) + P(d, 'none', 6); };
const mullet = t => G(at(0, 6 * sin(t * 3), 1, 4 * sin(t * 2)), P('M96 0 L160 -58 L150 0 L160 58Z', C.teal, 10) + P('M-20 -74 Q20 -124 60 -66Z', C.teal, 9) + P('M-140 0 Q-120 -86 0 -84 Q90 -70 108 0 Q90 70 0 84 Q-120 86 -140 0Z', C.tealL, 10) + swirl(-62, -18, t) + E(-122, 32, 15, 19 + 3 * sin(t * 6), C.ink) + P('M10 -30 Q34 0 10 30', 'none', 8) + L([[46, -20], [62, -12]], C.teal, 8) + L([[46, 18], [62, 10]], C.teal, 8)) + [0, 1, 2].map(i => { const a = t * 3 + i * 2.09; return G(at(-50 + 78 * cos(a), -122 + 18 * sin(a)), P('M0 -16 L5 -5 L16 -4 L8 4 L10 16 L0 9 L-10 16 L-8 4 L-16 -4 L-5 -5Z', C.yellow, 5)); }).join('');
const busy = t => [0, 1, 2, 3, 4, 5].map(i => { const a = t * 9 + i * PI / 3, x = 104 * cos(a), y = 74 * sin(a) + 10; return limb([[36 * cos(a), 10 + 30 * sin(a)], [x, y]], C.sun, 20, 7) + G(at(x, y, 1, a * 57), i % 2 ? R(-22, -14, 44, 28, 6, '#8A5A3C', 7) : E(0, 0, 20, 20, C.yellow, 7)); }).join('') + G(at(0, 0, .74), boss0(t));
const boss0 = t => R(-102, -86, 204, 202, 92, C.cream, 12) + E(-36, -6, 11, 13, C.ink) + E(36, -6, 11, 13, C.ink) + P('M0 38 Q-34 26 -66 52 Q-84 66 -92 50 Q-88 92 -44 84 Q-14 80 0 62 Q14 80 44 84 Q88 92 92 50 Q84 66 66 52 Q34 26 0 38Z', C.pdark, 9) + P('M-96 -72 Q-92 -176 -40 -178 Q0 -160 40 -178 Q92 -176 96 -72Z', '#8A5A3C', 11) + P('M-188 -74 Q-120 -100 -96 -76 Q0 -48 96 -76 Q120 -100 188 -74 Q150 -30 0 -30 Q-150 -30 -188 -74Z', '#8A5A3C', 11);
const lazy = t => limb([[-150, -96], [-150, 110]], '#8A5A3C', 20, 8) + limb([[150, -96], [150, 110]], '#8A5A3C', 20, 8) + G(at(0, 0, 1, 3 * sin(t * 2)), P('M-146 -66 Q0 140 146 -66 Q0 70 -146 -66Z', C.green, 10) + G(at(-52, -22, .62, -34), boss0(t)) + limb([[20, 34], [96, -14]], C.sun, 26, 8)) + [0, 1].map(i => { const p = (t * .6 + i / 2) % 1; return T(10 + 70 * p, -60 - 60 * p, 'Z', { size: 44 + 26 * p, fill: C.ink, op: 1 - p, chk: false }); }).join('');
const shed = t => L([[-160, 104], [160, 104]], C.ink, 9) + E(118, 82, 54, 36, C.green, 9) + P('M-120 -30 L0 -100 L120 -30Z', '#9A9184', 10) + R(-104, -30, 208, 134, 4, '#C98A52', 10) + [-60, -16].map(x => L([[x, -24], [x, 100]], '#8A5A3C', 6)).join('') + R(20, 10, 60, 94, 4, C.ink, 7);
const nowhere = t => P('M-168 40 Q-90 14 0 34 T168 30 L168 118 L-168 118Z', '#C96A3B', 9) + E(86, -72, 38, 38, C.yellow, 9) + G(at(-84, 22, .3), P('M-120 -30 L0 -100 L120 -30Z', '#9A9184', 22) + R(-104, -30, 208, 134, 4, '#C98A52', 22)) + G(at(lerp(150, -150, (t * .28) % 1), 84 - 14 * abs(sin(t * 5)), 1, -t * 260), E(0, 0, 20, 20, 'none', 6, C.yellow) + L([[-16, -8], [16, 8]], C.yellow, 5) + L([[-8, 16], [8, -16]], C.yellow, 5)) + G(at(20, 44), R(-13, -46, 26, 50, 5, C.ink) + E(0, -46, 13, 6, '#6B6155'));
const RND = [
  { p: ['“HE SPAT', 'THE DUMMY.”'], o: [['LOST HIS TEMPER', angry], ['LOST HIS LUNCH', lunch]], a: 0, bg: C.teal },
  { p: ['“YOU LOOK LIKE A', 'STUNNED MULLET.”'], o: [['NICE TAN', tan], ['TOTALLY DAZED', mullet]], a: 1, bg: C.primary },
  { p: ["“I'M FLAT OUT LIKE", 'A LIZARD DRINKING.”'], o: [['VERY BUSY', busy], ['VERY LAZY', lazy]], a: 0, bg: C.greenD },
  { p: ["“IT'S BEYOND THE", 'BLACK STUMP.”'], o: [['BEHIND THE SHED', shed], ['MIDDLE OF NOWHERE', nowhere]], a: 1, bg: C.sunset },
];
function card(i, r, q, t) {
  const right = r.a === i, rev = q >= REV, k = Math.max(.001, pop(q, .3 + i * .14, .28)), z = rev ? (right ? 1 + .06 * outBack((q - REV) / .25) : 1 - .1 * smooth(prog(q, REV, .2))) : 1;
  let c = R(-200, -235, 400, 470, 40, rev && right ? C.greenL : C.cream, 12) + G(at(0, -22 + (rev && right ? -8 * abs(sin(q * 9)) : 0), 1.02), r.o[i][1](t));
  c += T(0, 196, r.o[i][0], { size: fit([r.o[i][0]], 74, 350), fill: C.ink, anchor: 'middle' });
  c += E(-158, -192, 48, 48, rev ? (right ? C.greenD : '#8C7F6F') : C.ink, 9) + T(-158, -162, i ? 'B' : 'A', { size: 70, anchor: 'middle', chk: false });
  if (rev && right) c += G(at(158, -196, Math.max(.001, pop(q, REV + .05, .25))), E(0, 0, 52, 52, C.greenD, 9) + L([[-24, 2], [-6, 20], [26, -18]], C.cream, 14));
  return G(at(i ? 727 : 293, 905 + 6 * sin(t * 2.4 + i * 2), k * z, (i ? 1 : -1) * 1.5), c, rev && !right ? .45 : 1);
}
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA);
  let s = '';
  if (t < T0) {
    s += R(0, 0, W, H, 0, C.sunset) + rays(540, 1100, 1700, 14, C.sun, t * .18, .3) + header('EAZY88 · AUSSIE BOSS TEST', false);
    s += block(['WHAT DID YOUR', 'AUSSIE BOSS'], 318, { size: 146, fill: C.ink, lh: 1.12 }).svg + block(['JUST SAY?'], 636, { size: 190, out: C.ink, ow: 24 }).svg;
    s += [0, 1, 2, 3, 4].map(i => G(at(230 + i * 150, 960 + 20 * sin(t * 9 + i * 1.3), 1, 12 * sin(t * 6 + i)), T(0, 0, '#@!?*'[i] === '*' ? '&' : '#@!?*'[i], { size: 120, fill: [C.cream, C.yellow, C.cream, C.greenL, C.cream][i], out: C.ink, ow: 20, anchor: 'middle', chk: false }))).join('');
    return s + boss(540, 1480, 1.5, { t, talk: 1, blink: blinkAt(t, 1.7), look: [0, -.2] });
  }
  if (t < TQ) {
    const k = Math.floor((t - T0) / RD), r = RND[k], q = t - T0 - k * RD, rev = q >= REV;
    s += R(0, 0, W, H, 0, k ? RND[k - 1].bg : C.sunset) + `<circle cx="540" cy="1400" r="${(1900 * outCubic(q / .3)).toFixed(0)}" fill="${r.bg}"/>` + rays(540, 900, 1700, 14, C.cream, t * .12, .07) + header('EAZY88 · AUSSIE BOSS TEST', true, `${k + 1} / 4`);
    s += G(at(0, 20 * (1 - outCubic(q / .25))), block(r.p, 318, { size: 142, out: C.ink, ow: 22, lh: 1.14 }).svg, prog(q, .02, .12));
    s += card(0, r, q, t) + card(1, r, q, t);
    // timer bar
    s += R(80, 1186, 860, 34, 17, C.ink) + R(88, 1194, 844 * (1 - clamp(q / REV)), 18, 9, q > REV - .9 ? C.yellow : C.cream);
    if (rev) s += G(at(510, 1262, pop(q, REV + .05, .25)), chip(0, 0, r.a ? 'It was B!' : 'It was A!', { size: 46, fill: C.cream, col: C.ink, sw: 8 }));
    s += boss(540, 1590, 1.3, { t, talk: between(q, .1, 1.5) ? 1 : 0, blink: blinkAt(t, 2.3), look: rev ? [r.a ? .6 : -.6, -.9] : [0, -.8] });
  } else {
    const q = t - TQ;
    s += R(0, 0, W, H, 0, C.primary) + rays(540, 1100, 1700, 14, C.sun, t * .18, .22) + header('EAZY88 · AUSSIE BOSS TEST');
    s += block(['4 OUT OF 4?'], 318, { size: 190, out: C.ink, ow: 24 }).svg + G(at(0, 0), block(["YOU'RE BASICALLY", 'AUSTRALIAN.'], 540, { size: 140, fill: C.ink, lh: 1.12 }).svg, prog(q, .3, .15));
    s += you(300, 1500, 1.35, { mood: 'happy', cap: false, t, look: [.6, 0], blink: blinkAt(t, 1.9) }) + G(at(300, 1500, 1.35), G(at(0, -26, .8), P('M-96 -72 Q-92 -176 -40 -178 Q0 -160 40 -178 Q92 -176 96 -72Z', '#8A5A3C', 12) + P('M-188 -74 Q-120 -100 -96 -76 Q0 -48 96 -76 Q120 -100 188 -74 Q150 -30 0 -30 Q-150 -30 -188 -74Z', '#8A5A3C', 12))) + boss(760, 1540, 1.3, { t, look: [-.7, 0], blink: blinkAt(t, 1.4) });
  }
  return s + endCard(t, T_CTA, CTA);
}
