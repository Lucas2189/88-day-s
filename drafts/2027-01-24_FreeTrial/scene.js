// "Come in for a free trial shift." Is that legal? (AI voice, Fair Work Ombudsman guidance)
const A = k => VO[k][0], T_L = A('t01') + 1.62, T_CTA = A('t09') - .12, DUR = Math.round((VO_END + 1.5) * 30) / 30;
const CTA = ['GOT THE JOB?', '*TRACK IT FROM DAY ONE.*'];
// bust with an apron; h = head svg
const bust = (x, y, s, col, ap, h) => G(at(x, y, s), P('M-150 420 Q-156 150 -76 112 L76 112 Q156 150 150 420Z', col, 10) + R(-28, 70, 56, 60, 18, C.cream, 8) + (ap ? L([[-62, 122], [-56, 210]], ap, 16) + L([[62, 122], [56, 210]], ap, 16) + P('M-78 206 L78 206 L92 420 L-92 420Z', ap, 9) : '') + h);
const mgr = (x, y, s, t, o = {}) => bust(x, y, s, C.sun, C.pdark, pal(0, 0, 1, { style: 'short', hair: '#5E3A26', blink: blinkAt(t, 2.4), t, ...o }) + G(at(0, 26, .5, o.rot ?? 0), P('M0 -12 Q-34 -34 -66 -8 Q-84 6 -92 -10 Q-88 32 -44 24 Q-14 20 0 2 Q14 20 44 24 Q88 32 92 -10 Q84 6 66 -8 Q34 -34 0 -12Z', '#5E3A26', 14)));
const me = (x, y, s, t, o = {}) => bust(x, y, s, C.green, o.apron ? C.teal : null, head(0, 0, 1, { blink: blinkAt(t, 2.0), t, ...o }));
function cafe(t, bg) { // wall, shelf, pendant lamps, counter
  let s = R(0, 0, W, H, 0, bg) + rays(510, 760, 1800, 16, C.cream, t * .06, .09);
  return s;
}
const counter = (t, y, look = [0, -1]) => R(-20, y, W + 40, 60, 10, '#C98A52', 12) + R(-20, y + 60, W + 40, 760, 0, '#8A5A3C', 12) + [...Array(7)].map((_, i) => L([[90 + i * 150, y + 74], [90 + i * 150, 1950]], '#6F4630', 9)).join('') + kevin(510, 1680, .95, { t, look, blink: blinkAt(t, 1.9), wave: 1 });
const cup = (x, y, s, t) => G(at(x, y, s), P('M44 -20 Q92 -20 84 22 Q78 52 40 44', 'none', 15) + P('M-56 -46 L56 -46 L44 56 Q0 72 -44 56Z', '#fff', 10) + E(0, -46, 56, 15, '#8A5A3C', 8) + P('M0 -40 Q-16 -54 -4 -56 Q0 -56 0 -51 Q0 -56 6 -56 Q16 -54 0 -40Z', C.cream) + [-20, 14].map((k, i) => P(`M${k} -78 q${12 * sin(t * 4 + i)} -22 0 -44`, 'none', 7, C.n3)).join('') + E(0, 66, 78, 14, '#fff', 8));
function light(x, y, s, on, t) { return G(at(x, y, s), R(-16, 220, 32, 420, 0, C.ink) + R(-104, -250, 208, 480, 60, C.ink) + [C.primary, C.yellow, C.leaf].map((c, i) => (i === on ? E(0, -160 + i * 150, 82 + 6 * sin(t * 8), 82 + 6 * sin(t * 8), 'rgba(251,184,23,.35)') : '') + E(0, -160 + i * 150, 62, 62, i === on ? c : '#4A443C', 8, '#6B6155')).join('')); }
function rowBox(y, a, t, n, l1, l2) { const k = pop(t, a, .24); if (!k) return ''; return G(at(510, y, k), R(-430, -76, 860, 152, 30, C.cream, 11) + E(-352, 0, 46, 46, C.greenD, 8) + L([[-374, 2], [-358, 18], [-328, -16]], C.cream, 13) + (l2 ? T(-284, -2, l1, { size: fit([l1], 68, 690), fill: C.ink }) + T(-284, 48, l2, { size: 38, f: 'j', wt: 800, fill: C.pdark, ls: 0 }) : T(-284, 27, l1, { size: fit([l1], 76, 690), fill: C.ink }))); }
function frame(t) {
  const caps = captions(t, Object.values(VO).map((c, i, a) => [i ? c[0] - .05 : 0, i + 1 < a.length ? Math.min(a[i + 1][0] - .05, c[1] + .5) : DUR, c[2]]), 1306);
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA, '', 1000) + caps;
  const O = { size: 190, out: C.ink, ow: 26, hi: C.yellow, lh: 1.09 }; let s, foot = t >= A('t02') - .05;
  if (t < A('t02') - .08) {
    const lg = t >= T_L; s = cafe(t, C.teal) + mgr(290, 950, 1.16, t, { mood: 'happy', look: [.8, 0], rot: lg ? 0 : 4 * sin(t * 9) }) + me(750, 960, 1.16, t, { mood: lg ? 'worry' : 'flat', look: lg ? [-.2, -.8] : [-.9, 0] }) + counter(t, 1210) + cup(520, 1140, 1, t) + header('EAZY88 · BACKPACKER TIPS');
    s += P('M230 628 L270 800 L340 628Z', C.cream, 13) + R(76, 296, 868, 346, 40, C.cream, 13) + R(238, 622, 94, 22, 0, C.cream) + block(['“COME IN FOR A', '*FREE* TRIAL SHIFT.”'], 340, { size: 190, x: 118, maxW: 790, fill: C.ink, hi: C.primary, lh: 1.16 }).svg;
    if (lg) s += stampMark(t, T_L, 510, 760, 'IS THAT LEGAL?', C.primary, { size: 130, rot: -4 });
  } else if (t < A('t03') - .1) {
    s = R(0, 0, W, H, 0, C.pdark) + rays(510, 900, 1800, 16, C.cream, t * .1, .1) + header('EAZY88 · BACKPACKER TIPS') + G(at(510, 460, 1 + .08 * Math.exp(-(t - A('t02')) * 8)), T(0, 60, 'SOMETIMES.', { size: 188, anchor: 'middle', out: C.ink, ow: 26 })) + light(510, 880, 1, 1, t);
    s += mgr(180, 1650, 1.1, t, { mood: 'flat', look: [.8, -.6] }) + me(850, 1650, 1.1, t, { mood: 'worry', look: [-.8, -.6] });
  } else if (t < A('t06') - .15) {
    const w = t >= A('t04'), c = t >= A('t05'); s = cafe(t, C.greenD) + header('EAZY88 · BACKPACKER TIPS') + block(['OKAY *ONLY* IF…'], 300, { ...O, size: 168 }).svg;
    s += rowBox(570, A('t03') + .1, t, 1, 'IT ONLY TESTS YOUR SKILLS') + rowBox(738, A('t04'), t, 2, "SOMEONE'S SUPERVISING YOU") + rowBox(906, A('t05'), t, 3, "IT'S NO LONGER THAN NEEDED", 'An hour, up to one shift');
    s += mgr(w ? 300 : 120, 1118, .74, t, { mood: w ? 'smug' : 'flat', look: [.9, .4] }) + me(680, 1118, .74, t, { mood: 'worry', look: [-.2, .9], apron: 1 }) + counter(t, 1246);
    s += cup(500, 1196, .74, t) + (c ? G(at(900, 1120, pop(t, A('t05'), .24)), E(0, 0, 72, 72, '#fff', 10) + L([[0, 0], [0, -44]], C.ink, 9) + L([[0, 0], [34 * cos((t - A('t05')) * 3 - 1.57), 34 * sin((t - A('t05')) * 3 - 1.57)]], C.primary, 9)) : '');
  } else if (t < A('t07') - .15) {
    const q = t - A('t06'), p = smooth(prog(q, .1, 1.5)); s = R(0, 0, W, H, 0, C.primary) + rays(510, 900, 1800, 16, C.cream, t * .1, .12) + header('EAZY88 · BACKPACKER TIPS') + block(['ANY LONGER?', "THAT'S *PAID.*"], 304, { ...O, size: 214 }).svg;
    const X = lerp(120, 900, p); s += R(80, 960, 860, 150, 40, C.cream, 12) + `<clipPath id="pb"><rect x="88" y="968" width="${(X - 88).toFixed(0)}" height="134" rx="32"/></clipPath><g clip-path="url(#pb)">` + R(88, 968, 262, 134, 0, C.greenL) + R(350, 968, 600, 134, 0, C.yellow) + '</g>' + L([[350, 966], [350, 1104]], C.ink, 11);
    s += T(219, 1062, 'TRIAL', { size: 76, fill: C.ink, anchor: 'middle' }) + (X > 760 ? G(at(640, 1036, pop(q, 1.05, .22)), T(0, 28, 'PAID WORK $', { size: 84, fill: C.ink, anchor: 'middle' })) : '');
    s += G(at(X, 860, .9), E(0, 0, 76, 76, '#fff', 11) + L([[0, 0], [0, -48]], C.ink, 10) + L([[0, 0], [40 * cos(p * 12 - 1.57), 40 * sin(p * 12 - 1.57)]], C.primary, 10) + P('M-16 80 L0 104 L16 80Z', C.ink));
    s += me(510, 1660, 1.3, t, { mood: 'happy', look: [lerp(-.8, .8, p), -.9], apron: 1 });
  } else {
    const b = t >= A('t08') - .08; s = cafe(t, C.tealL) + header('EAZY88 · BACKPACKER TIPS', false) + block(['ASK THIS *FIRST:*'], 300, { size: 168, fill: C.ink, hi: C.pdark }).svg;
    s += me(270, 1010, 1.06, t, { mood: 'smug', look: [.9, 0] }) + mgr(770, 1010, 1.06, t, { mood: b && t > A('t08') + 1.6 ? 'worry' : 'flat', look: [-.8, b ? -.4 : 0] }) + counter(t, 1210) + cup(520, 1140, 1, t);
    const k = pop(t, A('t07') + 1.35, .26); if (k) s += G(at(270, 860, k), G('translate(-270 -860)', bubble(510, 790, ['How long is the trial,', "and what's paid", 'after that?'], 290, 866, { size: 70 })));
  }
  if (foot) { const F = 'General info from the Fair Work Ombudsman. Not legal advice.'; let z = 26; while (tw(F, z, 'j', 700, 0) > 800) z -= .5; s += R(80, 1376, 860, 42, 21, C.ink) + T(510, 1397 + z * .36, F, { size: z, f: 'j', wt: 700, anchor: 'middle', ls: 0 }); }
  return s + endCard(t, T_CTA, CTA, '', 1000) + caps;
}
