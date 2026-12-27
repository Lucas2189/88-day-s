// Leaving Australia? Don't leave this money behind (AI voice; DASP, ATO)
const A = k => VO[k][0], T_CTA = A('s08') - .12, DUR = Math.round((VO_END + 1.5) * 30) / 30;
const CTA = ['YOUR PAYSLIPS SHOW IT.', '*KEEP THEM TOGETHER.*'];
const T_WORK = A('s02') - .15, T_12 = A('s03') - .05, T_CLAIM = A('s04') - .12, T_CATCH = A('s05') - .12, T_NUM = A('s06') - .12, T_YOURS = A('s07') - .12, T_WHO = A('s07') + .95;
const O = { size: 200, out: C.ink, ow: 26, hi: C.yellow, lh: 1.09 };
const coin = (x, y, r = 30) => E(x, y, r, r, C.yellow, 7) + E(x, y, r * .58, r * .58, 'none', 4, C.sunset);
// the super jar: a character with legs. fill 0-1, mood: sad | happy | scream | flat
function jar(x, y, s, t, o = {}) {
  const { fill = 1, mood = 'flat', run = 0, look = [0, 0], rot = 0, id = 'j', lab = 'SUPER' } = o, a = run * sin(t * 18), up = 12 * run * abs(cos(t * 18)), h = 300 * fill;
  let b = limb([[-52, 0], [-60 - 24 * a, 60], [-60 - 62 * a, 112]], C.sun, 24, 9) + limb([[52, 0], [60 - 24 * a, 60], [60 - 62 * a, 112]], C.sun, 24, 9) + E(-52 - 62 * a, 118, 34, 18, C.pdark, 8) + E(68 - 62 * a, 118, 34, 18, C.pdark, 8);
  const body = 'M-120 -330 Q-160 -310 -160 -260 L-160 -40 Q-160 10 -110 10 L110 10 Q160 10 160 -40 L160 -260 Q160 -310 120 -330Z';
  b += limb(run ? [[-150, -150], [-220, -210 - 30 * a], [-250, -300 + 26 * a]] : [[-150, -130], [-206, -90], [-196, -30]], C.sun, 24, 9) + limb(run ? [[150, -150], [220, -210 + 30 * a], [262, -300 - 26 * a]] : mood === 'happy' ? [[150, -140], [216, -190], [236, -276]] : [[150, -130], [206, -90], [196, -30]], C.sun, 24, 9);
  b += P(body, '#DDEFE9', 0) + `<clipPath id="${id}"><path d="${body}"/></clipPath><g clip-path="url(#${id})">` + R(-170, 14 - h, 340, h + 10, 0, C.yellow); const r = rnd(3);
  for (let i = 0; i < 34; i++) { const cx = -140 + r() * 280, cy = 0 - r() * 300; if (-cy < h - 6) b += coin(cx, cy, 30); }
  for (let i = 0; i < 6 && h > 20; i++) b += coin(-140 + i * 56, 14 - h + 5 * sin(i * 2), 30);
  b += '</g>' + P(body, 'none', 12) + L([[-126, -270], [-126, -90]], 'rgba(255,255,255,.75)', 14) + R(-136, -384, 272, 62, 20, C.primary, 11);
  b += R(-112, -250, 224, 74, 14, C.cream, 9) + T(0, -192, lab, { size: 64, fill: C.ink, anchor: 'middle', chk: false }) + eyes(0, -118, 44, 32, look, blinkAt(t, 2.3), .56);
  b += mood === 'happy' ? P('M-34 -64 Q0 -26 34 -64', 'none', 10) : mood === 'scream' ? E(0, -46, 24, 26, C.ink) + E(0, -36, 13, 12, C.primary) : mood === 'sad' ? P('M-30 -44 Q0 -74 30 -44', 'none', 10) + L([[-84, -158], [-38, -172]], C.ink, 9) + L([[84, -158], [38, -172]], C.ink, 9) : L([[-24, -54], [24, -54]], C.ink, 10);
  return G(at(x, y - up, s, rot), b);
}
const plane = (x, y, s, r) => G(at(x, y, s, r), P('M-250 -10 L-300 -120 L-236 -120 L-170 -34Z', C.primary, 11) + P('M-270 -6 Q-240 -62 -120 -62 L150 -62 Q270 -52 290 0 Q270 46 150 46 L-150 46 Q-240 44 -270 -6Z', C.cream, 12) + P('M60 10 L-70 150 L-130 150 L-60 10Z', C.primary, 11) + P('M210 -46 Q258 -36 272 -10 L214 -10Z', C.bg, 8) + [0, 1, 2, 3, 4].map(i => R(-110 + i * 58, -34, 32, 36, 12, C.teal, 7)).join(''));
const cash = (x, y, r = 0, s = 1) => G(at(x, y, s, r), R(-92, -44, 184, 88, 10, C.greenL, 8) + E(0, 0, 28, 28, C.leaf, 5) + T(0, 17, '$', { size: 44, fill: C.greenD, anchor: 'middle', chk: false }));
const cards = (t, y, a, tick, art, l1, l2) => t < a ? '' : G(at(510, y, pop(t, a, .26)), R(-430, -118, 860, 236, 34, C.cream, 12) + G(at(-296, 0), art) + T(-150, -6, l1, { size: 82, fill: C.ink }) + T(-150, 84, l2, { size: 82, fill: C.primary }) + (t > tick ? G(at(378, -96, pop(t, tick, .22)), E(0, 0, 50, 50, C.greenD, 9) + L([[-23, 2], [-6, 19], [25, -17]], C.cream, 14)) : ''));
function frame(t) {
  const caps = captions(t, Object.values(VO).map((c, i, a) => [i ? c[0] - .05 : 0, i + 1 < a.length ? Math.min(a[i + 1][0] - .05, c[1] + .5) : DUR, c[2]]), 1306);
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA, '', 1000) + caps;
  let s, foot = t >= T_WORK - .02; const H_ = (l, d = true) => header('EAZY88 · MONEY TIPS', d);
  if (t < T_WORK) { // the jar chases you through the airport
    s = R(0, 0, W, H, 0, C.teal) + R(-20, 820, W + 40, 560, 0, C.sun, 12) + rays(540, 1100, 900, 14, C.cream, t * .1, .0) + `<clipPath id="wn"><rect x="0" y="826" width="1080" height="548"/></clipPath><g clip-path="url(#wn)">` + R(0, 826, W, 560, 0, C.sunset) + E(860, 1130, 120, 120, C.cream) + rays(860, 1130, 1500, 14, C.cream, t * .08, .2) + P('M0 1300 L1080 1290 L1080 1400 L0 1400Z', '#C96A3B') + plane(lerp(380, 700, t / 3.4), lerp(1090, 960, smooth(t / 3.4)), .92, -9) + '</g>' + [270, 810].map(x => R(x - 12, 820, 24, 560, 0, C.cream, 9)).join('');
    s += R(-20, 1380, W + 40, 560, 0, '#CFC4B4', 12) + [0, 1, 2, 3, 4].map(i => { const X = ((i * 300 - t * 420) % 1500 + 1500) % 1500 - 200; return P(`M${X} 1392 L${X + 90} 1392 L${X + 10} 1920 L${X - 120} 1920Z`, '#DDD4C5'); }).join('');
    s += youWalk(740, 1880, 1.04, { t, walk: 1, mood: 'happy', look: [.6, 0], blink: blinkAt(t, 1.6) }) + jar(270 + 14 * sin(t * 5), 1740, .84, t, { run: 1, mood: 'scream', look: [.9, -.1], rot: 6 }) + G(at(500, 1500, 1 + .06 * sin(t * 14), -8), shout(0, 0, 'WAIT!', { size: 104, chk: false }));
    s += H_() + block(['LEAVING AUSTRALIA?', "DON'T LEAVE", '*THIS MONEY* BEHIND.'], 300, { ...O, size: 158 }).svg;
  } else if (t < T_CLAIM) { // employer pays wages, plus 12% super on top
    const q = t - T_WORK, on = t >= T_12, k = clamp((t - T_12) / 1.2); s = R(0, 0, W, H, 0, C.greenD) + rays(510, 1100, 1800, 16, C.cream, t * .1, .09) + H_();
    s += on ? block(['*+12%* SUPER,', 'ON TOP OF WAGES.'], 304, { ...O, size: 200 }).svg : block(['YOUR EMPLOYERS', 'HAD TO *PAY SUPER.*'], 304, { ...O, size: 180 }).svg;
    s += [0, 1, 2, 3, 4, 5].map(i => { const a = T_WORK + .15 + i * .22; return t < a ? '' : cash(250 + (i % 2) * 12, 1150 - i * 46 - 160 * Math.pow(1 - clamp((t - a) / .18), 2), (i * 37) % 9 - 4, 1.12); }).join('') + G(at(250, 740, pop(t, T_WORK + .3, .25)), chip(0, 0, 'WAGES', { size: 66, f: 'a', fill: C.greenL, col: C.ink, sw: 9 }));
    s += jar(700, 1090, .92, t, { fill: on ? lerp(.12, .92, smooth(k)) : .12, mood: on ? 'happy' : 'flat', look: on ? [0, -.7] : [-.6, .3], id: 'j2' });
    if (on) for (let i = 0; i < 7; i++) { const p = (t - T_12 - i * .17) / .42; if (p > 0 && p < 1) s += coin(700 + 40 * sin(i * 2), lerp(560, 720, p * p), 32); }
    s += G(at(510, 1610, 1.12), boss(0, 0, 1, { t, look: [on ? .6 : -.6, -.8], blink: blinkAt(t, 2.1) }));
  } else if (t < T_CATCH) {
    s = R(0, 0, W, H, 0, C.sunset) + rays(510, 1000, 1800, 16, C.cream, t * .1, .14) + H_(0, false) + block(['CLAIM IT', '*AFTER* YOU LEAVE.'], 304, { ...O, size: 200 }).svg;
    s += cards(t, 850, A('s4b') + .05, A('s4b') + .75, plane(0, 6, .4, -12), "YOU'VE LEFT", 'AUSTRALIA') + cards(t, 1104, A('s4b') + 1.0, A('s4b') + 2.0, R(-74, -92, 148, 184, 16, C.greenD, 10) + E(0, -16, 38, 38, 'none', 8, C.yellow) + T(0, 66, 'VISA', { size: 44, fill: C.yellow, anchor: 'middle', chk: false }) + G(at(8, 0, 1, -16), R(-92, -26, 184, 54, 8, C.cream, 7) + T(0, 17, 'EXPIRED', { size: 46, fill: C.primary, anchor: 'middle', chk: false })), 'YOUR VISA', 'HAS EXPIRED');
    if (t < A('s4b') + .05) s += G(at(510, 950, pop(t, T_CLAIM + .3, .28), -3 + 2 * sin(t * 3)), R(-380, -170, 760, 340, 40, C.cream, 13) + T(0, -34, 'WORKING HOLIDAY', { size: 96, fill: C.ink, anchor: 'middle' }) + T(0, 96, 'VISA', { size: 130, fill: C.primary, anchor: 'middle' }));
    s += you(290, 1650, 1.24, { mood: 'happy', look: [.3, -1], blink: blinkAt(t, 2), t }) + jar(760, 1770, .74, t, { mood: 'happy', look: [-.3, -.6], id: 'j3' });
  } else if (t < T_NUM) { // Kevin and a very long straw
    const q = t - T_CATCH, dr = smooth(prog(t, A('s05') + 1.0, 1.1)); s = R(0, 0, W, H, 0, C.primary) + rays(510, 1000, 1800, 16, C.sun, t * .12, .18) + H_() + block(q < .85 ? ['THE CATCH…'] : ['TAXED AT', '*65%.*'], 304, { ...O, size: q < .85 ? 220 : 230 }).svg;
    s += jar(320, 1200, 1.02, t, { fill: lerp(.95, .34, dr), mood: dr > 0 ? 'scream' : 'flat', look: [.8, -.3], id: 'j4' });
    const kx = 760, ky = 1070, st = [[kx - 24, ky + 40], [610, 900 + 6 * sin(t * 20)], [420, 780], [372, 1000]]; s += kevin(kx, ky + 4 * sin(t * 20), .98, { t, look: [-.8, .1], mood: 'happy', pack: false }) + limb(st, C.cream, 22, 9) + (dr > 0 && dr < 1 ? [0, 1, 2].map(i => { const p = 1 - (t * 1.7 + i / 3) % 1, n = p * 3, a = Math.min(2, Math.floor(n)), e = n - a; return coin(lerp(st[a][0], st[a + 1][0], e), lerp(st[a][1], st[a + 1][1], e), 22); }).join('') : '') + G(at(kx + 50, ky - 238, 1, 3 * sin(t * 4)), chip(0, 0, 'TAX', { size: 74, f: 'a', fill: C.yellow, col: C.ink, sw: 10 }));
    s += you(510, 1690, 1.28, { mood: q > 1 ? 'scream' : 'flat', look: [q > 1 ? .4 : -.4, -1], t });
  } else if (t < T_YOURS) { // $1,000 -> about $350
    const cut = A('s06') + 1.85, k = smooth(prog(t, cut, .5)); s = R(0, 0, W, H, 0, C.teal) + rays(510, 1000, 1800, 16, C.cream, t * .1, .09) + H_() + (t < cut ? T(80, 372, '$1,000 OF SUPER', { size: 90 }) : T(80, 372, 'IN YOUR POCKET: ABOUT', { size: 90 }));
    s += G(at(80, 640, 1 + (t > cut ? .08 * Math.exp(-(t - cut) * 6) : 0)), T(0, 0, '$' + Math.round(lerp(1000, 350, k)).toLocaleString('en-US'), { size: 290, fill: t < cut ? C.cream : C.greenL, out: C.ink, ow: 30 }));
    s += R(80, 742, 860, 190, 34, C.ink) + (t < cut ? R(94, 756, 832, 162, 24, C.yellow) : '') + G(at(0, 330 * Math.pow(clamp((t - cut - .55) / .6), 2)), t > cut ? R(94 + 832 * .35, 756, 832 * .65, 162, 24, C.pdark, 10) + T(94 + 832 * .675, 866, '65% TAX', { size: 92, anchor: 'middle', chk: false }) : '', 1 - prog(t, cut + .7, .45)) + (t > cut ? R(94, 756, 832 * .35, 162, 24, C.greenL, 10) + T(94 + 832 * .175, 866, '$350', { size: 92, fill: C.ink, anchor: 'middle', chk: false }) : '') + (t > cut + 1.0 ? G('', R(94 + 832 * .35 + 14, 756, 832 * .65 - 14, 162, 24, 'none', 6, '#6B6155')) : '');
    s += jar(740, 1780, .84, t, { fill: lerp(.95, .35, k), mood: t > cut + 1 ? 'happy' : 'flat', look: [-.7, -.4], id: 'j5' }) + you(290, 1650, 1.26, { mood: t < cut ? 'happy' : t < cut + .9 ? 'worry' : 'smug', look: [.5, -.9], blink: blinkAt(t, 2), t });
    if (t > cut + 1.25) s += G(at(510, 1080, pop(t, cut + 1.25, .25), -2), chip(0, 0, 'THAT IS A LOT OF HOSTEL PASTA.', { size: 60, f: 'a', fill: C.cream, col: C.ink, sw: 9 }));
  } else { // who did you work for?
    const w = t >= T_WHO; s = R(0, 0, W, H, 0, w ? C.pdark : C.greenD) + rays(510, 1100, 1800, 16, C.cream, t * .1, .1) + H_();
    s += w ? block(['REMEMBER WHO', 'YOU *WORKED FOR.*'], 304, { ...O, size: 190 }).svg : block(['STILL', '*YOUR* MONEY.'], 304, { ...O, size: 220 }).svg;
    if (!w) s += jar(510, 1190, 1.1, t, { fill: .5, mood: 'happy', id: 'j6', look: [0, .5] });
    else [['THE MANGO FARM?', 372, 830, -5, C.yellow], ['THAT CAFÉ?', 730, 950, 4, C.cream], ['“DAVE”??', 330, 1090, 3, C.greenL]].forEach(([l, x, y, r, f], i) => { const a = T_WHO + .12 + i * .3; s += t < a ? '' : G(at(x, y + 7 * sin(t * 3 + i), pop(t, a, .24), r), chip(0, 0, l, { size: 74, f: 'a', fill: f, col: C.ink, sw: 10 })); });
    s += you(510, 1670, 1.3, { mood: w ? 'worry' : 'happy', look: [w ? sin(t * 4) : 0, -1], blink: blinkAt(t, 2), t }) + (w ? limb([[690, 1850], [760, 1640], [664, 1560 + 8 * sin(t * 16)]], C.green, 48, 10) + E(650, 1552 + 8 * sin(t * 16), 34, 32, C.cream, 10) : '');
  }
  if (foot) { const F = 'Source: ATO. General info, not tax advice. Working holiday visas 417 and 462.'; let z = 26; while (tw(F, z, 'j', 700, 0) > 800) z -= .5; s += R(80, 1376, 860, 42, 21, C.ink) + T(510, 1397 + z * .36, F, { size: z, f: 'j', wt: 700, anchor: 'middle', ls: 0 }); }
  return s + endCard(t, T_CTA, CTA, '', 1000) + caps;
}
