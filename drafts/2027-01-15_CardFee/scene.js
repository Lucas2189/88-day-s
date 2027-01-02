// Still paying a card fee? Since 1 October 2026: no more card surcharge on eftpos, Visa, Mastercard (RBA)
const T_BAN = 2.5, T_OK = 5.9, T_ASK = 8.7, T_CTA = 11.5, DUR = 15.4;
const CTA = ['SEND IT TO A MATE', '*WHO PAYS BY CARD.*'], O = { size: 200, out: C.ink, ow: 26, hi: C.yellow, lh: 1.09 };
// roadhouse: wall, shelf, counter
function shop(t) {
  let s = R(0, 0, W, H, 0, C.teal) + rays(510, 820, 1800, 16, C.cream, t * .08, .08) + R(0, 1430, W, 500, 0, '#8A5A3C', 12) + R(-20, 1400, W + 40, 64, 18, '#C98A52', 12);
  for (let i = 0; i < 6; i++) s += R(20 + i * 180, 1500, 150, 420, 14, '#A56B42', 9);
  return s;
}
const cup = (x, y, s, t) => G(at(x, y, s), [-34, 0, 34].map((k, i) => { const p = (t * .8 + i / 3) % 1; return G('', P(`M${k} ${-96 - 60 * p} q16 -18 0 -36 q-16 -18 0 -36`, 'none', 10, '#fff'), .9 * (1 - p)); }).join('') + P('M-84 -70 L84 -70 L66 100 L-66 100Z', C.cream, 12) + P('M-79 -16 L79 -16 L71 54 L-71 54Z', C.primary, 9) + R(-98, -92, 196, 34, 14, '#8A5A3C', 11) + T(0, 42, 'FLAT WHITE', { size: 26, anchor: 'middle', chk: false }));
// card terminal: rows appear, fee row can be struck out
function terminal(x, y, s, t, o = {}) {
  const { fee = 1, cut = 0, total = '$6.09', glow = 0 } = o; let b = R(-262, -330, 524, 760, 64, C.ink) + R(-238, -306, 476, 712, 48, '#6B6155') + R(-206, -272, 412, 388, 26, '#EAF7F0', 11);
  b += T(-184, -196, 'FLAT WHITE', { size: 48, fill: C.ink }) + T(184, -196, '$6.00', { size: 52, fill: C.ink, anchor: 'end' });
  if (fee) b += R(-194, -166, 388, 86, 12, cut ? C.n2 : C.yellow) + T(-184, -104, 'CARD FEE 1.5%', { size: 41, fill: cut ? GREY : C.primary }) + T(184, -104, '$0.09', { size: 52, fill: cut ? GREY : C.primary, anchor: 'end' }) + (cut ? L([[-184, -122], [lerp(-184, 184, cut), -122]], '#D7331F', 15) : '');
  b += L([[-180, -52], [180, -52]], C.n3, 7) + T(-184, 56, 'TOTAL', { size: 62, fill: C.ink }) + T(184, 60, total, { size: 92, fill: glow ? C.greenD : C.ink, anchor: 'end' });
  for (let i = 0; i < 9; i++) b += R(-190 + (i % 3) * 132, 148 + Math.floor(i / 3) * 76, 116, 60, 16, i === 6 ? '#D7331F' : i === 8 ? C.green : C.cream, 8);
  return G(at(x, y, s), b);
}
const GREY = '#8C8378';
const card = (x, y, r, t) => G(at(x, y, 1, r), R(-150, -96, 300, 192, 24, C.orange, 12) + R(-150, -56, 300, 40, 0, C.ink) + R(-116, 14, 70, 48, 10, C.yellow, 7) + [0, 1, 2].map(i => P(`M${60 + i * 18} 20 q16 20 0 40`, 'none', 8)).join(''));
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA);
  let s = shop(t); const H0 = 'EAZY88 · BACKPACKER MONEY';
  if (t < T_OK) {
    const q = t - T_BAN, ban = q >= 0, k = ban ? prog(q, .15, .35) : 0;
    s += header(H0, true, 'Example') + (ban ? block(['SINCE 1 OCTOBER:', '*NO MORE CARD FEE*'], 300, { ...O, size: 220 }) : block(['STILL PAYING', 'A *CARD FEE?*'], 300, { ...O, size: 220 })).svg;
    if (!ban) { const pay = 24 * sin(t * 4.5); s += terminal(612, 1060, 1.1, t, { fee: t > .35 ? 1 : 0, total: t > .35 ? '$6.09' : '$6.00' }) + card(850 + pay * .5, 1500 + pay, -14, t) + cup(250, 1310, 1, t) + you(250, 1700, 1.25, { mood: t > .5 ? 'worry' : 'happy', look: [.7, -.9], blink: blinkAt(t, 2.1), t });
      if (t > .7) s += G(at(216, 960, pop(t, .7, .25), -8), chip(0, 0, 'FOR WHAT?', { size: 52, f: 'a', fill: C.cream, col: C.ink, sw: 11, padX: 30 }));
    } else { s += terminal(330, 1050, .96, t, { cut: k, total: q > .6 ? '$6.00' : '$6.09', glow: q > .6 ? 1 : 0 });
      s += ['EFTPOS', 'VISA', 'MASTERCARD'].map((n, i) => t < T_BAN + .75 + i * .32 ? '' : G(at(768, 830 + i * 152, pop(t, T_BAN + .75 + i * .32, .24), i % 2 ? 2 : -2), chip(0, 0, n, { size: 62, f: 'a', fill: C.cream, col: C.ink, sw: 11, padX: 26, h: 122 }) + G(at(-tw(n, 62, 'a', 800, .5) / 2 - 36, -56), E(0, 0, 30, 30, C.greenD, 8) + L([[-14, 1], [-4, 11], [15, -11]], C.cream, 9)))).join('');
      s += you(560, 1690, 1.3, { mood: q > .5 ? 'happy' : 'flat', look: [-.3, -1], blink: blinkAt(t, 2.1), t }) + cup(170, 1640, .9, t) + card(890, 1700, 10, t); }
  } else if (t < T_ASK) { // what is still allowed
    const q = t - T_OK; s = R(0, 0, W, H, 0, C.primary) + rays(510, 940, 1800, 16, C.sun, t * .12, .2) + header(H0, true) + block(['STILL ALLOWED:', '*WEEKEND SURCHARGE*'], 300, { ...O, size: 220 }).svg;
    const cal = (x, l, d, a, r) => G(at(x, 900 + 7 * sin(t * 3 + x), Math.max(.001, pop(q, a, .28)), r), R(-190, -220, 380, 450, 32, C.cream, 13) + R(-190, -220, 380, 120, 32, C.greenD, 13) + R(-190, -140, 380, 40, 0, C.greenD) + L([[-184, -98], [184, -98]], C.ink, 11) + T(0, -126, l, { size: 84, anchor: 'middle' }) + d);
    s += cal(290, 'SUNDAY', T(0, 118, '+10%', { size: 158, fill: C.ink, anchor: 'middle' }) + T(0, 200, 'Example', { size: 34, f: 'j', wt: 700, fill: '#6B6155', anchor: 'middle', ls: 0 }), .1, -3) + cal(730, 'HOLIDAY', T(0, 118, '+15%', { size: 158, fill: C.ink, anchor: 'middle' }) + T(0, 200, 'Example', { size: 34, f: 'j', wt: 700, fill: '#6B6155', anchor: 'middle', ls: 0 }), .3, 3);
    s += q > .8 ? G(at(510, 1240, pop(q, .8, .24), -1), chip(0, 0, 'PUBLIC HOLIDAYS TOO', { size: 78, f: 'a', fill: C.yellow, col: C.ink, sw: 11, padX: 38 })) : '';
    s += you(300, 1660, 1.3, { mood: 'flat', look: [.3, -1], blink: blinkAt(t, 2.1), t }) + kevin(790, 1660, .95, { t, look: [-.4, -1], mood: 'cool' });
  } else { // ask
    const q = t - T_ASK; s += header(H0, true) + block(['SEE A CARD FEE?', '*ASK THEM TO REMOVE IT*'], 300, { ...O, size: 220 }).svg;
    s += pal(770, 1180, 1.35, { t, style: 'bun', hair: '#5E3A26', mood: q > 1.35 ? 'happy' : 'flat', look: [-.8, .2], blink: blinkAt(t, 2.3) }) + G(at(770, 1180, 1.35), P('M-150 300 Q-150 130 -70 96 L70 96 Q150 130 150 300Z', C.cream, 10) + P('M-70 130 L70 130 L84 300 L-84 300Z', C.greenD, 9)) + pal(770, 1180, 1.35, { t, style: 'bun', hair: '#5E3A26', mood: q > 1.35 ? 'happy' : 'flat', look: [-.8, .2], blink: blinkAt(t, 2.3) });
    s += R(-20, 1400, W + 40, 64, 18, '#C98A52', 12) + R(0, 1458, W, 480, 0, '#8A5A3C', 12) + [0, 1, 2, 3, 4, 5].map(i => R(20 + i * 180, 1500, 150, 420, 14, '#A56B42', 9)).join('') + cup(560, 1300, .9, t);
    s += you(270, 1640, 1.35, { mood: 'happy', look: [.9, -.6], blink: blinkAt(t, 2.1), t }) + bubble(370, 950, ['“Could you take', 'the card fee off?”'], 300, 1060, { size: 62 }) + (q > 1.35 ? G(at(800, 850, pop(q, 1.35, .24), 4), chip(0, 0, 'SURE!', { size: 84, f: 'a', fill: C.greenL, col: C.ink, sw: 11, padX: 34 })) : '');
  }
  return s + endCard(t, T_CTA, CTA);
}
