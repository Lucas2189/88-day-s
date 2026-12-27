// This $2 check can save your $5,000 van (AI voice; PPSR search, ppsr.gov.au)
const A = k => VO[k][0], T_CTA = A('v06') - .12, DUR = Math.round((VO_END + 1.5) * 30) / 30;
const CTA = ['VAN SORTED.', '*TRACK YOUR WORK DAYS.*'];
const T_WEB = A('v02') - .1, T_OWE = A('v03') - .12, T_IF = A('v04') - .12, T_TOW = A('v04') + 1.0, T_PAID = A('v4b') - .1, T_TWICE = A('v05') - .15;
const O = { size: 200, out: C.ink, ow: 26, hi: C.yellow, lh: 1.09 };
const coin = (x, y, r, lab, rot = 0) => G(at(x, y, 1, rot), E(5, 8, r, r, 'rgba(20,17,13,.3)') + E(0, 0, r, r, C.yellow, 11) + E(0, 0, r * .8, r * .8, 'none', 6, C.sunset) + T(0, r * .3, lab, { size: r * .86, fill: C.ink, anchor: 'middle', chk: false }));
const note = (x, y, rot, s = 1) => G(at(x, y, s, rot), R(-92, -44, 184, 88, 10, C.greenL, 8) + E(0, 0, 28, 28, C.leaf, 5) + T(0, 17, '$', { size: 44, fill: C.greenD, anchor: 'middle', chk: false }));
const tag = (x, y, s, rot) => G(at(x, y, s, rot), L([[-150, 0], [-196, -60]], C.ink, 8) + P('M-170 0 L-118 -62 L206 -62 L206 62 L-118 62Z', C.yellow, 11) + E(-118, 0, 13, 13, C.ink) + T(50, 39, '$5,000', { size: 104, fill: C.ink, anchor: 'middle', chk: false }));
function lot(t, gy) { // used-car yard at sunset
  let s = `<defs><linearGradient id="lt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.sunset}"/><stop offset="1" stop-color="${C.sun}"/></linearGradient></defs>` + R(0, 0, W, gy + 10, 0, 'url(#lt)') + E(820, gy - 300, 140, 140, C.cream) + rays(820, gy - 300, 1500, 14, C.cream, t * .06, .18);
  s += P('M-20 700 Q270 800 540 706 T1100 700', 'none', 7); for (let i = 0; i < 13; i++) { const x = -10 + i * 92, y = 716 + 42 * sin((i % 6) / 6 * PI) + 5 * sin(t * 4 + i); s += P(`M${x - 28} ${y} L${x + 28} ${y} L${x} ${y + 58}Z`, [C.green, C.cream, C.primary, C.yellow][i % 4], 7); }
  return s + R(0, gy, W, 1920 - gy, 0, '#6B6155') + R(0, gy, W, 11, 0, C.ink) + [0, 1, 2, 3, 4].map(i => P(`M${-60 + i * 280} 1920 L${60 + i * 240} ${gy + 14}`, 'none', 10, '#8C7F6F')).join('');
}
const seller = (x, y, s, t, o = {}) => G(at(x, y, s), P('M-150 420 Q-156 150 -76 112 L76 112 Q156 150 150 420Z', C.pdark, 10) + P('M-52 112 L0 220 L52 112', C.cream, 8) + P('M-44 116 Q0 210 44 116', 'none', 12, C.yellow) + pal(0, 0, 1, { style: 'short', hair: C.ink, mood: 'smug', t, ...o }) + R(-62, -26, 54, 36, 12, C.ink) + R(8, -26, 54, 36, 12, C.ink) + L([[-10, -14], [10, -14]], C.ink, 9) + L([[-52, -16], [-38, -16]], '#fff', 5) + L([[18, -16], [32, -16]], '#fff', 5));
// tow truck facing right, hook at the back
function truck(x, y, s, d) {
  const wh = cx => G(at(cx, -62, 1, d / 62 * 180 / PI), E(0, 0, 62, 62, C.ink) + E(0, 0, 25, 25, C.cream) + R(-5, -56, 10, 16, 4, '#8C7F6F') + R(-5, 40, 10, 16, 4, '#8C7F6F'));
  return G(at(x, y, s), limb([[-60, -150], [-250, -330]], C.yellow, 30, 10) + L([[-250, -330], [-250, -190]], C.ink, 9) + P('M-262 -190 h24 v22 q0 26 -28 24', 'none', 11) + R(-250, -160, 330, 70, 14, C.teal, 11) + P('M70 -90 L70 -290 Q70 -312 92 -312 L190 -312 Q214 -312 224 -290 L262 -196 L300 -186 Q318 -182 318 -160 L318 -90Z', C.teal, 11) + P('M110 -278 L188 -278 L220 -200 L110 -200Z', C.sun, 9) + E(306, -140, 12, 16, C.yellow, 7) + R(120, -340, 60, 30, 12, sin(d / 26) > 0 ? C.yellow : C.primary, 8) + T(-86, -108, 'BYE BYE', { size: 50, anchor: 'middle', chk: false }) + wh(-150) + wh(200));
}
const meter = (y, lab, val, col, k, hi) => G(at(510, y, Math.max(.001, k)), R(-430, -66, 860, 132, 30, hi ? C.yellow : C.cream, 12) + T(-392, 30, lab, { size: 74, fill: C.ink }) + T(394, 42, val, { size: 112, fill: col, anchor: 'end' }));
function frame(t) {
  const caps = captions(t, Object.values(VO).map((c, i, a) => [i ? c[0] - .05 : 0, i + 1 < a.length ? Math.min(a[i + 1][0] - .05, c[1] + .5) : DUR, c[2]]), 1306);
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA, '', 1000) + caps;
  let s; const seat = (m, l) => G(at(0, 34, .6), head(0, 0, 1, { mood: m, look: l, blink: blinkAt(t, 2.2), t }));
  if (t < T_WEB) {
    s = lot(t, 1130) + E(540, 1240, 460, 26, 'rgba(20,17,13,.35)') + van(520, 1236, 1.0, {}) + tag(560, 850 + 6 * sin(t * 3), 1.0, 4 * sin(t * 3.4));
    for (let i = 0; i < 4; i++) { const p = (t * .9 + i / 4) % 1; s += G(at([150, 360, 700, 900][i], 960 + 30 * sin(i * 2), .5 + .5 * sin(p * PI), p * 90), P('M0 -44 L10 -10 L44 0 L10 10 L0 44 L-10 10 L-44 0 L-10 -10Z', '#fff', 6), sin(p * PI)); }
    s += seller(790, 1610, 1.24, t, { look: [-.5, 0] }) + you(290, 1620, 1.24, { mood: t > 1.5 ? 'happy' : 'smug', look: [.4, -.9], blink: blinkAt(t, 2), t }) + note(470, 1690 + 6 * sin(t * 6), -12, 1.1) + note(480, 1660 + 6 * sin(t * 6), 6, 1.1);
    s += header('EAZY88 · VAN LIFE', false) + block(['THIS *$2* CHECK CAN', 'SAVE YOUR *$5,000* VAN.'], 304, { ...O, size: 180 }).svg;
  } else if (t < T_OWE) {
    const q = t - T_WEB; s = R(0, 0, W, H, 0, C.teal) + rays(510, 900, 1800, 16, C.cream, t * .1, .09) + header('EAZY88 · VAN LIFE') + block(['BEFORE YOU PAY:'], 304, { ...O, size: 200 }).svg;
    const k = pop(t, A('v02') + .15, .28); // paper checklist, not a website screen
    s += G(at(510, 830, Math.max(.001, k), -1.5), R(-420, -270, 840, 560, 34, C.cream, 12) + R(-420, -270, 840, 128, 34, C.greenD, 12) + T(0, -172, 'PPSR SEARCH: *$2*', { size: 104, anchor: 'middle', hi: C.yellow }) + T(0, -62, 'OFFICIAL WEBSITE', { size: 56, fill: '#6B6155', anchor: 'middle' }) + T(0, 62, 'PPSR.GOV.AU', { size: 122, fill: C.primary, anchor: 'middle' }) + (t > A('v02') + 1.9 ? L([[-268, 88], [lerp(-268, 268, smooth(prog(t, A('v02') + 1.9, .4))), 88]], C.yellow, 13) : '')
      + G(at(-206, 200, pop(t, A('v02') + 2.35, .22)), chip(0, 0, 'VIN', { size: 72, f: 'a', fill: C.greenL, col: C.ink, sw: 9, padX: 96 }) + L([[66, 2], [84, 22], [116, -20]], C.greenD, 14)) + G(at(184, 200, pop(t, A('v02') + 2.7, .22)), chip(0, 0, 'NUMBER PLATE', { size: 58, f: 'a', fill: C.n3, col: '#6B6155', sw: 9, padX: 34, h: 137 }) + L([[-190, 0], [190, 0]], C.primary, 12)));
    s += G(at(0, 0), you(700, 1640, 1.3, { mood: 'happy', look: [-.2, -1], blink: blinkAt(t, 2), t })) + G(at(250, 1640 + 10 * sin(t * 3), 1), coin(0, 0, 150, '$2', 8 * sin(t * 2.5)));
  } else if (t < T_IF) {
    const q = t - T_OWE; s = R(0, 0, W, H, 0, C.primary) + rays(510, 980, 1800, 16, C.sun, t * .12, .18) + header('EAZY88 · VAN LIFE') + block(['MONEY STILL', '*OWING* ON IT?'], 304, O).svg;
    s += van(520, 1210, .98, { id: 'v2' }); const pull = 6 * sin(t * 5), n = Math.floor(clamp(q / .5) * 12);
    for (let i = 0; i < n; i++) { const e = i / 11, x = lerp(96, 944, e), y = 1010 + 60 * sin(e * PI) + pull * sin(e * PI); s += G(at(x, y, 1, i % 2 ? 82 : 6), R(-46, -20, 92, 40, 20, 'none', 24) + R(-46, -20, 92, 40, 20, 'none', 11, '#CFC4B4')); }
    s += q > .5 ? G(at(520, 1050 + pull, pop(q, .5, .25)), P('M-54 -40 V-84 Q-54 -140 0 -140 Q54 -140 54 -84 V-40', 'none', 34) + P('M-54 -40 V-84 Q-54 -140 0 -140 Q54 -140 54 -84 V-40', 'none', 16, '#CFC4B4') + R(-92, -52, 184, 150, 24, C.yellow, 12) + T(0, 58, 'LOAN', { size: 84, fill: C.ink, anchor: 'middle', chk: false })) : '';
    s += seller(790, 1640, 1.2, t, { mood: 'worry', look: [.9 * sin(t * 6), .2] }) + G(at(790, 1640, 1.2), [0, 1].map(i => { const p = (t * 1.5 + i / 2) % 1; return E(-96 + i * 192, -50 + 80 * p, 9, 14, C.tealL, 6); }).join('')) + you(290, 1640, 1.2, { mood: 'flat', look: [.9, 0], blink: blinkAt(t, 2), t });
  } else if (t < T_TWICE) {
    const q = t - T_TOW, d = q < 0 ? 0 : 340 * q * (1 + q * .35), go = q > 0; s = lot(t, 1130) + header('EAZY88 · VAN LIFE', false);
    const vx = 280 + d, bob = go ? 6 * sin(t * 20) : 0;
    s += E(vx, 1240, 320, 20, 'rgba(20,17,13,.35)') + van(vx, 1226 + bob, .68, { dist: d, rot: go ? -5 * smooth(prog(q, 0, .4)) : 0, id: 'v3', lights: 0 }) + truck(vx + 545, 1240 + bob * .5, .92, d + 1);
    if (go) for (let i = 0; i < 4; i++) { const p = (t * 1.8 + i / 4) % 1; s += G('', E(vx - 300 - 120 * p, 1210 - 40 * p, 20 + 40 * p, 18 + 30 * p, '#fff', 6, C.n3), 1 - p); }
    const paid = t >= T_PAID; s += you(260, 1640, 1.25, { mood: 'scream', look: [.8, -.4], t }) + (paid ? G(at(690, 1590), meter0(t)) : '');
    s += paid ? block(['EVEN THOUGH', '*YOU PAID.*'], 304, O).svg : go ? block(['THE LENDER COULD', '*TAKE IT BACK.*'], 304, O).svg : block(['IF IT IS…'], 304, { ...O, size: 220 }).svg;
  } else {
    s = R(0, 0, W, H, 0, C.greenD) + rays(510, 960, 1800, 16, C.cream, t * .1, .1) + header('EAZY88 · VAN LIFE') + block(['SEARCH IT', '*TWICE.*'], 304, { ...O, size: 210 }).svg;
    const row = (y, a, n, l1, l2) => t < a ? '' : G(at(510, y, pop(t, a, .26)), R(-430, -102, 860, 204, 34, C.cream, 12) + G(at(-320, 0), E(0, 0, 70, 70, C.primary, 10) + T(0, 42, n, { size: 116, anchor: 'middle', chk: false })) + T(-214, -10, l1, { size: 78, fill: C.ink }) + T(-214, 76, l2, { size: 78, fill: C.primary }) + (t > a + .5 ? G(at(376, -90, pop(t, a + .5, .22)), E(0, 0, 50, 50, C.greenD, 9) + L([[-23, 2], [-6, 19], [25, -17]], C.cream, 14)) : ''));
    s += row(866, A('v05') + .3, '1', 'WHEN YOU', 'FIND THE VAN') + row(1096, A('v05') + 1.35, '2', 'AGAIN ON THE', 'DAY YOU PAY');
    s += you(300, 1690, 1.2, { mood: 'happy', look: [.2, -1], blink: blinkAt(t, 2), t }) + G(at(760, 1740), van(0, 0, .46, { id: 'v4', win: ['', '', seat('happy', [0, 0])] }));
  }
  if (t >= T_OWE - .02) { const F = 'Source: ppsr.gov.au. Still get the van inspected. General info only.'; let z = 26; while (tw(F, z, 'j', 700, 0) > 800) z -= .5; s += R(80, 1376, 860, 42, 21, C.ink) + T(510, 1397 + z * .36, F, { size: z, f: 'j', wt: 700, anchor: 'middle', ls: 0 }); }
  return s + endCard(t, T_CTA, CTA, '', 1000) + caps;
}
// two counters side by side: skipped the $2, lost the $5,000
function meter0(t) { const k = pop(t, T_PAID + .1, .25), k2 = pop(t, T_PAID + .55, .25); return G(at(0, -50, Math.max(.001, k), -3), R(-230, -72, 460, 134, 30, C.cream, 11) + T(-196, 26, 'SAVED', { size: 64, fill: '#6B6155', chk: false }) + T(200, 34, '$2', { size: 100, fill: C.greenD, anchor: 'end', chk: false })) + G(at(0, 108, Math.max(.001, k2), 2), R(-250, -72, 500, 134, 30, C.yellow, 11) + T(-216, 26, 'LOST', { size: 64, fill: C.ink, chk: false }) + T(220, 34, '$5,000', { size: 100, fill: C.pdark, anchor: 'end', chk: false })); }
