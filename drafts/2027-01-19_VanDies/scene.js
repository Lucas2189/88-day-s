// Your van dies in the outback: walk or stay? (AI voice, SA Police advice)
const A = k => VO[k][0], T_Q = A('v01') + 1.62, T_CTA = A('v07') - .12, DUR = Math.round((VO_END + 1.5) * 30) / 30;
const T_AIR = A('v04') + 1.72, T_W = A('v05') + 2.02, T_10 = A('v06') + 1.95;
const CTA = ['CHECK THE WATER + ROUTE.', '*TRACK THE DAYS.*'];
const steam = (t, x, y, s = 1) => [0, 1, 2, 3, 4, 5].map(i => { const p = (t * .8 + i / 6) % 1; return G('', E(x + 70 * p * sin(i * 2 + 1) - 60 * p, y - 260 * p * s, (22 + 58 * p) * s, (20 + 52 * p) * s, '#fff', 7, C.n3), 1 - p * p); }).join('');
const sweat = t => [0, 1].map(i => { const p = (t * 1.5 + i / 2) % 1; return E(-92 + i * 184, -40 + 80 * p, 9, 14, C.tealL, 6); }).join('');
const seat = (t, mood, look) => G(at(0, 34, .6), head(0, 0, 1, { mood, look, blink: blinkAt(t, 2.2), t }));
function heat(t, gy) { return [0, 1, 2].map(i => P(`M${-60} ${gy - 30 - i * 46} ${[...Array(9)].map((_, k) => `q34 ${(k % 2 ? 16 : -16) * sin(t * 3 + i)} 68 0`).join(' ')} q34 0 68 0 q34 0 68 0 q34 0 68 0 q34 0 68 0 q34 0 68 0 q34 0 68 0 q34 0 68 0`, 'none', 7, 'rgba(255,246,216,.5)')).join(''); }
const walkArt = t => R(-196, -190, 392, 330, 26, C.sun) + `<clipPath id="wa"><rect x="-196" y="-190" width="392" height="330" rx="26"/></clipPath><g clip-path="url(#wa)">` + E(90, -110, 50, 50, C.cream) + rays(90, -110, 420, 12, C.cream, t * .3, .5) + R(-200, 40, 400, 120, 0, '#C96A3B') + G(at(-20, 118, .56), youWalk(0, 0, 1, { t, walk: 1, mood: 'worry' })) + '</g>' + R(-196, -190, 392, 330, 26, 'none', 9);
const stayArt = t => `<clipPath id="wb"><rect x="-196" y="-190" width="392" height="330" rx="26"/></clipPath><g clip-path="url(#wb)">` + R(-200, -200, 400, 360, 0, C.sun) + E(110, -130, 44, 44, C.cream) + rays(110, -130, 420, 12, C.cream, t * .3, .5) + R(-200, 60, 400, 120, 0, '#C96A3B') + G(at(4, 92, .43), van(0, 0, 1, { id: 'vs', win: ['', '', seat(t, 'happy', [0, 0])] })) + '</g>' + R(-196, -190, 392, 330, 26, 'none', 9);
function card(i, t, won) {
  const q = t - T_Q, right = i === 1, k = Math.max(.001, pop(q, i * .16, .28)), z = won ? (right ? 1 + .06 * outBack((t - A('v03')) / .25) : 1 - .1 * smooth(prog(t, A('v03'), .2))) : 1;
  const c = R(-214, -218, 428, 488, 40, won && right ? C.greenL : C.cream, 12) + G(at(0, 14), (right ? stayArt : walkArt)(t)) + T(0, 248, right ? 'STAY' : 'WALK', { size: 104, fill: C.ink, anchor: 'middle' }) + (won && right ? G(at(170, -190, Math.max(.001, pop(t, A('v03') + .08, .25))), E(0, 0, 56, 56, C.greenD, 9) + L([[-26, 2], [-7, 21], [28, -19]], C.cream, 15)) : '');
  return G(at(i ? 740 : 280, 950 + 7 * sin(t * 2.6 + i * 2), k * z, (i ? 1 : -1) * 1.6), c, won && !right ? .45 : 1);
}
const bottle = (x, y, s, col, k) => G(at(x, y, s * Math.max(.001, k)), R(-34, -88, 68, 34, 10, C.primary, 8) + R(-46, -60, 92, 160, 26, col, 9) + R(-46, -6, 92, 54, 0, C.cream, 7) + T(0, 36, '1 L', { size: 42, fill: C.ink, anchor: 'middle', chk: false }));
function aerial(t) {
  const q = t - T_AIR, d = 40 * q; let s = R(0, 0, W, H, 0, '#C96A3B'); const r = rnd(12);
  for (let i = 0; i < 40; i++) { const x = r() * 1240 - 80, y = ((r() * 2100 + d * 2) % 2100) - 90; s += i % 3 ? E(x, y, 18 + 16 * r(), 14 + 12 * r(), C.greenD, 6) : P(`M${x} ${y} q30 -14 60 0 t60 0`, 'none', 7, '#A8532A'); }
  s += G(at(330, 960, 1, 14), R(-105, -1500, 210, 3000, 0, '#4A443C', 11) + [...Array(16)].map((_, i) => R(-7, -1500 + i * 190, 14, 90, 5, C.sun)).join(''));
  s += G(at(345, 900, 1.02, 14), R(-98 + 26, -176 + 26, 196, 352, 46, 'rgba(51,45,38,.4)') + R(-98, -176, 196, 352, 46, C.orange, 11) + R(-74, -146, 148, 54, 18, C.bg, 8) + R(-34, -80, 68, 236, 34, C.cream, 9) + R(-7, -66, 14, 208, 7, C.green) + R(-98, -40, 14, 160, 0, C.primary) + R(84, -40, 14, 160, 0, C.primary));
  s += G(at(800, 1080), E(10, 12, 24, 20, 'rgba(51,45,38,.4)') + E(0, 0, 20, 17, C.green, 6) + E(0, -2, 13, 13, C.primary, 5));
  const z = 1 + .04 * sin(t * 7); s += G(at(345, 900, Math.max(.001, pop(q, .15, .28)) * z), E(0, 0, 262, 262, 'none', 26) + E(0, 0, 262, 262, 'none', 12, C.greenL)) + G(at(800, 1080, Math.max(.001, pop(q, .75, .28)) * z), E(0, 0, 66, 66, 'none', 22) + E(0, 0, 66, 66, 'none', 10, C.yellow));
  s += G(at(345, 1168, pop(q, .3, .22)), chip(0, 0, 'YOUR VAN', { size: 58, f: 'a', fill: C.greenL, col: C.ink, sw: 9 })) + G(at(790, 962, pop(q, .9, .22)), chip(0, 0, 'YOU', { size: 58, f: 'a', fill: C.yellow, col: C.ink, sw: 9 }));
  const px = lerp(1250, -260, prog(q, -.1, 3.2)); return s + G(at(px, 700 + 60 * sin(q), 1, -90), P('M0 -130 Q22 -110 22 -40 L150 40 L150 70 L22 40 L16 110 L52 140 L52 160 L0 148 L-52 160 L-52 140 L-16 110 L-22 40 L-150 70 L-150 40 L-22 -40 Q-22 -110 0 -130Z', 'rgba(51,45,38,.45)'));
}
function frame(t) {
  const caps = captions(t, Object.values(VO).map((c, i, a) => [i ? c[0] - .05 : 0, i + 1 < a.length ? Math.min(a[i + 1][0] - .05, c[1] + .5) : DUR, c[2]]), 1306);
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA, '', 1000) + caps;
  const O = { size: 190, out: C.ink, ow: 26, hi: C.yellow, lh: 1.09 }; let s, foot = t >= A('v03') - .05;
  if (t < T_Q) {
    const jolt = t < .5 ? 8 * sin(t * 50) * (1 - t / .5) : 0;
    s = outback(t, 0, 1010, { sx: 850, sy: 700 }) + heat(t, 1000) + van(470 + jolt, 1180, 1.0, { rot: -1.2, win: ['', '', seat(t, 'scream', [.3, .1])], roof: '' }) + steam(t, 880, 1060) + header('EAZY88 · OUTBACK QUIZ', false);
    s += block(['YOUR VAN DIES', 'IN THE OUTBACK.'], 304, O).svg + (t > 1.0 ? G(at(255, 770, pop(t, 1.0, .22), -4), chip(0, 0, 'NO SIGNAL', { size: 66, f: 'a', fill: C.cream, col: C.ink, sw: 9 })) : '');
  } else if (t < A('v04') - .1) {
    const won = t >= A('v03') - .02; s = R(0, 0, W, H, 0, won ? C.greenD : C.primary) + rays(510, 950, 1800, 16, C.cream, t * .12, .1) + header('EAZY88 · OUTBACK QUIZ');
    s += won ? block(['STAY WITH', 'THE VAN.'], 304, { ...O, size: 172 }).svg : block(['WALK OR STAY?'], 304, { ...O, size: 220 }).svg;
    s += card(0, t, won) + card(1, t, won);
    const n = t < A('n3') - .05 ? 0 : t < A('n2') - .05 ? 3 : t < A('n1') - .05 ? 2 : 1;
    if (n && !won) { const q = t - A('n' + n) + .05; s += G(at(510, 850, 1 + .5 * Math.exp(-q * 12)), E(0, 0, 128, 128, C.yellow, 13) + P(`M0 0 L0 -112 A112 112 0 ${q / .74 > .5 ? 0 : 1} 1 ${(-112 * sin(clamp(q / .74) * 2 * PI) * -1).toFixed(1)} ${(-112 * cos(clamp(q / .74) * 2 * PI)).toFixed(1)}Z`, 'rgba(219,101,48,.35)') + T(0, 72, String(n), { size: 200, fill: C.ink, anchor: 'middle' })); }
    s += you(510, 1660, 1.3, { mood: won ? 'happy' : 'worry', look: won ? [.5, -.9] : [.8 * sin(t * 5), -.9], blink: blinkAt(t, 2.1), t });
  } else if (t < T_AIR) {
    s = outback(t, 0, 1010, { sx: 860, sy: 690 }) + heat(t, 1000) + P('M130 1186 L880 1186 L700 1290 L-60 1290Z', 'rgba(20,17,13,.42)') + van(560, 1176, .98, { win: ['', '', ''] });
    s += G(at(230, 1090, .74), you(0, 0, 1, { mood: 'happy', look: [.5, .1], blink: blinkAt(t, 1.6), t })) + P('M60 1262 L410 1262 L410 1410 L60 1410Z', '#C96A3B');
    s += header('EAZY88 · OUTBACK QUIZ', false) + block(['THE VAN IS', '*SHADE.*'], 304, { ...O, size: 220 }).svg;
  } else if (t < A('v05') - .15) {
    s = aerial(t) + header('EAZY88 · OUTBACK QUIZ') + block(['MUCH EASIER', 'TO *SPOT.*'], 304, O).svg;
  } else {
    const w = t >= A('v06') - .05; s = R(0, 0, W, H, 0, w ? C.teal : C.sunset) + rays(510, 900, 1800, 16, C.cream, t * .1, .1) + header('EAZY88 · OUTBACK QUIZ', w);
    if (!w) {
      const q = A('v05'); s += block(['BEFORE', 'YOU LEAVE:'], 304, { ...O, size: 200 }).svg;
      const row = (y, a, lab, art, tick) => G(at(510, y, Math.max(.001, pop(t, a, .26))), R(-430, -118, 860, 236, 34, C.cream, 12) + G(at(-300, 0), art) + T(-176, lab.length > 1 ? -8 : 28, lab[0], { size: 84, fill: C.ink }) + (lab[1] ? T(-176, 82, lab[1], { size: 84, fill: C.primary }) : '') + (t > tick ? G(at(382, -100, pop(t, tick, .22)), E(0, 0, 48, 48, C.greenD, 9) + L([[-22, 2], [-6, 18], [24, -16]], C.cream, 13)) : ''));
      s += row(840, q + .1, ['TELL SOMEONE', 'YOUR ROUTE'], R(-62, -94, 124, 188, 22, C.ink) + R(-50, -78, 100, 156, 10, C.sun) + P('M-28 54 Q-40 0 6 -4 T26 -50', 'none', 11, C.primary) + E(-28, 54, 12, 12, C.greenD, 5) + G(at(26, -52 - 5 * abs(sin(t * 6)), .62), P('M0 0 Q-34 -40 -30 -62 Q-24 -92 0 -92 Q24 -92 30 -62 Q34 -40 0 0Z', C.primary, 9) + E(0, -62, 11, 11, C.cream)), q + 1.35);
      s += t > T_W - .3 ? row(1108, T_W - .25, ['CARRY WATER'], G(at(0, 4, 1, 5 * sin(t * 5)), P('M-70 -50 L-30 -88 L64 -88 L64 88 L-70 88Z', C.tealL, 11) + R(-8, -108, 54, 24, 8, C.ink) + P('M-44 -44 L36 -44', 'none', 11) + P('M0 -16 Q34 34 0 62 Q-34 34 0 -16Z', '#fff', 8)), T_W + .5) : '';
      s += you(510, 1690, 1.25, { mood: 'happy', look: [0, -1], blink: blinkAt(t, 2.1), t });
    } else {
      const hot = t >= T_10, q = A('v06'), n = hot ? 10 : 6; s += T(80, 366, 'WATER · PER PERSON, PER DAY', { size: fit(['WATER · PER PERSON, PER DAY'], 84, 856), fill: C.cream });
      if (hot) s = R(0, 0, W, H, 0, C.primary) + rays(510, 760, 1800, 18, C.yellow, t * .25, .35) + header('EAZY88 · OUTBACK QUIZ') + T(80, 366, 'WATER · PER PERSON, PER DAY', { size: fit(['WATER · PER PERSON, PER DAY'], 84, 856), fill: C.cream });
      s += G(at(0, 0), T(80, 620, hot ? '10 L' : '6 L', { size: 270, fill: hot ? C.yellow : C.cream, out: C.ink, ow: 28 })) + G(at(700, 530, pop(t, hot ? T_10 + .1 : q + .3, .22), 4), chip(0, 0, hot ? 'EXTREME HEAT' : 'MILD WEATHER', { size: 66, f: 'a', fill: C.cream, col: C.ink, sw: 9 }));
      for (let i = 0; i < n; i++) { const a = i < 6 ? q + .1 + i * .11 : T_10 + (i - 6) * .09, x = 510 + ((i % 5) - 2) * 156 - (n === 6 && i > 4 ? -312 : 0), y = 800 + Math.floor(i / 5) * 232; s += bottle(n === 6 ? 510 + ((i % 3) - 1) * 230 : x, n === 6 ? 800 + Math.floor(i / 3) * 236 : y, n === 6 ? 1.12 : 1.02, i % 2 ? C.tealL : '#8CCFBE', pop(t, a, .22)); }
      s += you(510, 1690, 1.25, { mood: hot ? 'worry' : 'happy', look: [0, -1], blink: blinkAt(t, 2.1), t }) + (hot ? G(at(510, 1690, 1.25), sweat(t)) : '');
    }
  }
  if (foot) { const F = 'Source: SA Police remote travel advice. In an emergency, call 000.'; let z = 26; while (tw(F, z, 'j', 700, 0) > 800) z -= .5; s += R(80, 1376, 860, 42, 21, C.ink) + T(510, 1397 + z * .36, F, { size: z, f: 'j', wt: 700, anchor: 'middle', ls: 0 }); }
  return s + endCard(t, T_CTA, CTA, '', 1000) + caps;
}
