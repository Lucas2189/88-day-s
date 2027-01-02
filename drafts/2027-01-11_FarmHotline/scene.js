// Free phone line for farm jobs: the Harvest Trail Information Service (1800 062 332)
const A = k => VO[k][0], NUM = '1800 062 332';
const T_CTA = A('p07') - .1, DUR = Math.round((VO_END + 1.9) * 30) / 30;
const CTA = ['SAVE THIS NUMBER:', '*' + NUM + '*'], O = { size: 200, out: C.ink, ow: 26, hi: C.yellow, lh: 1.09 }, GREY = '#A79C8F', GREYL = '#DDD4C5';
function farm(t, sky = [C.sunset, C.sun]) {
  let s = `<defs><linearGradient id="sk${sky[0].slice(1)}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${sky[0]}"/><stop offset=".6" stop-color="${sky[1]}"/></linearGradient></defs>` + R(0, 0, W, 1480, 0, `url(#sk${sky[0].slice(1)})`) + rays(200, 1120, 1700, 16, C.cream, t * .06, .2);
  s += P('M0 1390 Q250 1330 520 1380 T1080 1360 L1080 1500 L0 1500Z', '#C96A3B') + R(0, 1440, W, 600, 0, C.greenD); for (let i = -7; i <= 7; i++) s += P(`M${540 + i * 40} 1440 L${540 + i * 40 + 18} 1440 L${540 + i * 210 + 90} 1920 L${540 + i * 210 - 20} 1920Z`, C.green);
  return s;
}
const bale = (x, y, s) => G(at(x, y, s), R(-330, -120, 660, 250, 40, C.yellow, 13) + [-150, 150].map(k => R(k - 14, -120, 28, 250, 0, C.pdark, 8)).join('') + [[-280, -60], [-230, 40], [-70, -40], [-20, 60], [60, -70], [90, 20], [220, -50], [270, 50]].map(p => L([p, [p[0] + 44, p[1] + 10]], '#C98A2C', 9)).join(''));
function phone(x, y, s, t, ring) { // old desk phone, original drawing
  const sh = ring ? 7 * sin(t * 46) : 0, up = ring ? -16 * abs(sin(t * 23)) : 0;
  return G(at(x, y, s, sh * .4), P('M-210 130 Q-200 -40 -96 -66 L96 -66 Q200 -40 210 130 Q0 166 -210 130Z', C.primary, 13) + E(0, 42, 92, 80, C.cream, 11) + [...Array(9).keys()].map(i => { const a = -2.5 + i * .62; return E(58 * cos(a), 42 + 50 * sin(a), 12, 11, C.ink); }).join('') + E(0, 42, 26, 22, C.orange, 8) + G(at(sh, -96 + up, 1, sh * .8), P('M-226 20 Q-250 -84 -150 -92 Q0 -122 150 -92 Q250 -84 226 20 Q180 44 138 20 Q128 -26 92 -30 L-92 -30 Q-128 -26 -138 20 Q-180 44 -226 20Z', C.pdark, 13)))
    + (ring ? [-1, 1].map(k => [0, 1, 2].map(i => L([[x + k * s * (270 + i * 34), y - s * (150 + i * 36)], [x + k * s * (300 + i * 40), y - s * (190 + i * 52)]], C.cream, 16)).join('')).join('') : '');
}
function koala(x, y, s, t, talk) {
  let b = P('M-150 400 Q-150 150 -70 110 L70 110 Q150 150 150 400Z', C.teal, 11) + P('M-44 116 L0 170 L44 116', C.cream, 8);
  for (const k of [-1, 1]) b += G(at(k * 122, -56, 1, k * 5 * sin(t * 3)), P(fuzzy(66, 62, 20, .16, 3), GREY, 9) + E(0, 6, 34, 32, GREYL));
  b += P(fuzzy(124, 104, 30, .05, 8), GREY, 10) + eyes(0, -20, 58, 22, [-.5, -.1], blinkAt(t, 2.3), .62) + R(-28, -26, 56, 82, 28, C.ink) + E(-9, -8, 8, 14, '#6B6155') + E(0, 74, 22, 5 + (talk ? 15 * abs(sin(t * 15)) : 0), C.ink);
  b += P('M-128 -20 Q-130 -136 0 -138 Q130 -136 128 -20', 'none', 30) + P('M-128 -20 Q-130 -136 0 -138 Q130 -136 128 -20', 'none', 14, C.orange) + [-1, 1].map(k => R(k * 130 - 26, -44, 52, 84, 22, C.orange, 10)).join('') + P('M-128 36 Q-120 92 -46 84', 'none', 22) + P('M-128 36 Q-120 92 -46 84', 'none', 8, C.orange) + E(-40, 84, 15, 12, C.ink);
  return G(at(x, y, s), b);
}
const numCard = (y, t, t0) => G(at(510, y, Math.max(.001, pop(t, t0, .28))), R(-430, -84, 860, 168, 40, C.yellow, 12) + T(0, 52, NUM, { size: 144, fill: C.ink, anchor: 'middle' }));
function frame(t) {
  const caps = captions(t, Object.values(VO).map((c, i, a) => [i ? c[0] - .05 : 0, i + 1 < a.length ? Math.min(a[i + 1][0] - .05, c[1] + .5) : DUR, c[2]]), 1306);
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA, '', 1010) + caps;
  let s; const H0 = 'EAZY88 · FARM WORK';
  if (t < A('p02') - .1) { // hook: the phone rings in the paddock
    const yes = t > 2.95; s = farm(t) + header(H0, false) + block(['FREE PHONE LINE', '*FOR FARM JOBS*'], 300, { ...O, size: 220 }).svg;
    s += bale(560, 1180, 1) + phone(560, 980, 1.12, t, sin(t * 2.6) > -.55);
    s += you(250, 1640, 1.3, { mood: yes ? 'happy' : 'flat', look: [.6, -.9], blink: blinkAt(t, 2.1), t }) + kevin(800, 1660, .92, { t, look: [-.5, -1], mood: yes ? 'cool' : 'happy', wave: yes ? 1 : 0, blink: blinkAt(t, 2.6) });
    if (yes) s += G(at(744, 720, pop(t, 2.95, .25), 5), chip(0, 0, 'YES, REALLY.', { size: 78, f: 'a', fill: C.greenL, col: C.ink, sw: 11, padX: 36 }));
  } else if (t < A('p03') - .1) { // its name, on a road sign
    const q = t - A('p02') + .1, sw = 1.6 * sin(t * 2.4); s = farm(t) + header(H0, false) + [300, 720].map(x => R(x - 20, 900, 40, 560, 8, '#CFC4B4', 11)).join('');
    s += G(at(510, 690, Math.max(.001, pop(q, 0, .3)), sw), R(-430, -330, 860, 660, 44, C.greenD, 15) + R(-404, -304, 808, 608, 30, 'none', 8, C.cream) + T(0, -176, 'IT\'S CALLED THE', { size: 68, anchor: 'middle', fill: C.sun }) + T(0, -10, 'HARVEST TRAIL', { size: fit(['HARVEST TRAIL'], 190, 740), anchor: 'middle', fill: C.yellow }) + T(0, 136, 'INFORMATION', { size: fit(['INFORMATION'], 150, 740), anchor: 'middle' }) + T(0, 262, 'SERVICE', { size: 116, anchor: 'middle' }));
    s += you(540, 1660, 1.3, { mood: 'happy', look: [0, -1], blink: blinkAt(t, 2.1), t });
  } else if (t < A('p05') - .1) { // dial it
    const q = t - A('p03'), n = clamp(Math.floor((q - .25) / .2) + 1, 0, NUM.length), hrs = t >= A('p04') - .1; s = R(0, 0, W, H, 0, C.teal) + rays(510, 900, 1800, 16, C.cream, t * .1, .09) + header(H0) + block(hrs ? ['MON–FRI', '*8AM–8PM*'] : ['CALL IT.', "*IT'S FREE.*"], 300, { ...O, size: 220 }).svg;
    s += R(88, 752, 844, 1300, 84, C.ink, 0) + R(116, 780, 788, 1300, 62, C.cream) + R(420, 800, 180, 26, 13, C.ink);
    s += R(146, 850, 728, 186, 34, '#fff', 9) + T(510, 1000, NUM.slice(0, n) || ' ', { size: 130, fill: C.ink, anchor: 'middle' });
    const D = '123456789'.split(''), last = NUM[n - 1]; D.forEach((d, i) => { const on = !hrs && last === d && (q - .25) % .2 < .14 && n < NUM.length + 1 && q < 2.9; s += G(at(286 + (i % 3) * 224, 1428 + Math.floor(i / 3) * 128, on ? .93 : 1), R(-96, -52, 192, 108, 32, on ? C.yellow : C.n2, 9) + T(0, 32, d, { size: 76, fill: C.ink, anchor: 'middle', chk: false })); });
    s += T(510, 1130, 'HARVEST TRAIL INFO SERVICE', { size: 66, fill: C.greenD, anchor: 'middle', op: hrs ? 0 : 1 });
    s += G(at(510, 1845 + 5 * sin(t * 5), .8 + .04 * sin(t * 9)), E(0, 0, 112, 112, C.green, 13) + G(at(0, 0, .42, -38), P('M-226 20 Q-250 -84 -150 -92 Q0 -122 150 -92 Q250 -84 226 20 Q180 44 138 20 Q128 -26 92 -30 L-92 -30 Q-128 -26 -138 20 Q-180 44 -226 20Z', C.cream, 0)));
    if (hrs) s += G(at(510, 1126, pop(t, A('p04') + .5, .25), -2), chip(0, 0, 'CLOSED ON PUBLIC HOLIDAYS', { size: 62, f: 'a', fill: C.cream, col: C.ink, sw: 11, padX: 34 }));
  } else if (t < A('p06') - .1) { // what to ask
    const q = t - A('p05') + .1; s = R(0, 0, W, H, 0, C.primary) + rays(510, 1000, 1800, 16, C.sun, t * .14, .2) + header(H0) + block(["ASK WHO'S HIRING", '*NEAR YOU*'], 300, O).svg;
    s += (q > .2 ? G(at(0, 0), bubble(410, 880, ['“Who needs', 'pickers near me?”'], 290, 970, { size: 62 })) : '') + (q > 1.35 ? G(at(0, 0), bubble(725, 1010, ['“Let me check.”'], 800, 1040, { size: 50, fill: C.greenL })) : '');
    s += you(270, 1640, 1.3, { mood: 'happy', look: [.9, -.1], blink: blinkAt(t, 2.1), t }) + limb([[150, 1900], [110, 1760], [176, 1672]], C.green, 44, 10) + G(at(178, 1650, 1, 14), R(-24, -66, 48, 128, 14, C.ink, 6)) + E(172, 1680, 30, 28, C.cream, 9) + koala(780, 1620, 1.2, t, q > 1.35) + numCard(1132, t, A('p05') + .2);
  } else { // before the bus
    const q = t - A('p06') + .1, bx = lerp(1300, 560, outCubic(q / 1.1)), go = t > A('p06') + 1.55; s = farm(t, ['#6B8FA3', '#CFC4B4']).replace(/<path d="M200[^>]*>/, '') + header(H0, false) + block(['CALL *BEFORE*', 'YOU GET ON THE BUS'], 300, O).svg;
    s += G(at(480 + 20 * sin(t), 790), E(-130, 10, 130, 84, '#8C8378', 10) + E(120, 10, 150, 90, '#8C8378', 10) + E(0, -40, 150, 110, '#A79C8F', 10) + R(-200, 24, 420, 60, 30, '#8C8378'));
    for (let i = 0; i < 26; i++) { const p = (t * 1.7 + i * .137) % 1; s += L([[150 + (i * 97) % 760 - 30 * p, 880 + 560 * p], [144 + (i * 97) % 760 - 30 * p, 922 + 560 * p]], C.tealL, 9); }
    s += G(at(bx, 1700 + 4 * sin(t * 22)), R(-470, -330, 940, 300, 54, C.cream, 13) + R(-470, -150, 940, 60, 0, C.orange, 9) + [0, 1, 2, 3].map(i => R(-420 + i * 190, -290, 160, 112, 22, '#4DB59B', 10)).join('') + R(350, -290, 100, 230, 18, '#4DB59B', 10) + [-280, 270].map(k => G(at(k, -30, 1, t * (q < 1.1 ? -500 : 0)), E(0, 0, 70, 70, C.ink) + E(0, 0, 28, 28, C.cream) + R(-6, -60, 12, 22, 4, '#6B6155'))).join('') + T(-50, -104, 'SOMEWHERE', { size: 52, fill: C.ink, anchor: 'middle', chk: false }));
    s += numCard(1132, t, A('p06') + .1) + you(300, 1830, 1.15, { mood: go ? 'flat' : 'worry', look: [go ? .6 : 0, -1], blink: blinkAt(t, 1.9), t });
  }
  return s + endCard(t, T_CTA, CTA, '', 1010) + caps;
}
