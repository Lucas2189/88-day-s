// 40 degrees on the farm: do you have to keep working? (Safe Work Australia, model WHS law)
const A = k => VO[k][0];
const T_CTA = A('p07') - .1, DUR = Math.round((VO_END + 2.0) * 30) / 30;
const CTA = ['SEND IT TO A MATE', '*ON A FARM.*'], O = { size: 200, out: C.ink, ow: 26, hi: C.yellow, lh: 1.09 }, RED = '#D7331F';
function field(t, hot = 1) {
  let s = `<defs><linearGradient id="hf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${hot ? C.primary : C.sunset}"/><stop offset=".7" stop-color="${hot ? C.orange : C.sun}"/></linearGradient></defs>` + R(0, 0, W, 1500, 0, 'url(#hf)') + rays(780, 900, 1800, 18, C.sun, t * .14, .28);
  s += R(0, 1420, W, 600, 0, '#C96A3B') + R(0, 1416, W, 9, 0, C.ink); for (let i = -7; i <= 7; i++) s += P(`M${540 + i * 40} 1424 L${540 + i * 40 + 18} 1424 L${540 + i * 210 + 90} 1920 L${540 + i * 210 - 20} 1920Z`, '#A8532A');
  return s;
}
const sun = (x, y, s, t) => G(at(x, y, s), G(at(0, 0, 1, t * 22), [...Array(12).keys()].map(i => { const a = i * PI / 6, r = 232 + 14 * sin(t * 6 + i * 2); return P(`M${170 * cos(a - .16)} ${170 * sin(a - .16)} L${r * cos(a)} ${r * sin(a)} L${170 * cos(a + .16)} ${170 * sin(a + .16)}Z`, C.yellow, 9); }).join('')) + E(0, 0, 162, 162, C.yellow, 12) + R(-112, -58, 96, 66, 22, C.ink) + R(16, -58, 96, 66, 22, C.ink) + L([[-16, -38], [16, -38]], C.ink, 14) + L([[-92, -40], [-62, -40]], '#fff', 8) + L([[36, -40], [66, -40]], '#fff', 8) + P('M-52 54 Q6 98 66 42', 'none', 12) + E(-104, 40, 22, 14, C.orange) + E(108, 34, 22, 14, C.orange));
function thermo(x, y, s, v, t, lab) { // v 0-1
  const h = 560 * v; return G(at(x, y, s), R(-62, -640, 124, 700, 62, C.cream, 13) + E(0, 110, 112, 112, C.cream, 13) + R(-26, -20 - h, 52, h + 90, 26, RED) + E(0, 110, 82, 82, RED, 0) + E(-28, 84, 18, 14, '#fff') + [0, 1, 2, 3, 4].map(i => L([[62, -60 - i * 130], [34, -60 - i * 130]], C.ink, 9)).join('') + (lab ? T(0, 134, lab, { size: 82, anchor: 'middle' }) : ''));
}
const drops = (x, y, t, n = 4) => [...Array(n).keys()].map(i => { const p = (t * 1.5 + i / n) % 1, sd = i % 2 ? 1 : -1; return G(at(x + sd * (96 + 60 * p), y - 90 + 170 * p * p, 1 - .3 * p), P('M0 -24 Q20 6 0 18 Q-20 6 0 -24Z', C.tealL, 7), 1 - p * .6); }).join('');
const ICO = { // four ways to manage the heat
  w: () => P('M-26 -84 L26 -84 L26 -58 Q56 -40 56 0 L56 74 Q56 88 42 88 L-42 88 Q-56 88 -56 74 L-56 0 Q-56 -40 -26 -58Z', C.tealL, 11) + R(-32, -104, 64, 28, 9, C.primary, 9) + R(-56, 6, 112, 42, 0, C.cream, 8),
  s: () => P('M-112 -8 Q-100 -92 0 -96 Q100 -92 112 -8 Q84 -30 56 -8 Q28 -30 0 -8 Q-28 -30 -56 -8 Q-84 -30 -112 -8Z', C.leaf, 11) + L([[0, -8], [0, 92]], C.ink, 14) + R(-74, 62, 148, 20, 8, '#C98A52', 8),
  b: t => R(-96, 10, 192, 26, 9, '#C98A52', 10) + R(-80, 36, 20, 52, 6, '#8A5A3C', 8) + R(60, 36, 20, 52, 6, '#8A5A3C', 8) + G(at(0, -42, .62), head(0, 0, 1, { mood: 'sleep' })) + R(-96, 4, 192, 26, 9, '#C98A52', 10),
  c: () => E(0, 0, 92, 92, C.cream, 12) + L([[0, 0], [0, -56]], C.ink, 13) + L([[0, 0], [-40, 22]], C.ink, 13) + E(0, 0, 10, 10, C.primary) + [0, 1, 2, 3].map(i => E(74 * cos(i * PI / 2), 74 * sin(i * PI / 2), 6, 6, C.ink)).join(''),
};
const SPLIT = { 2: [1.85, 'But your boss has to manage the heat:'.length], 3: [2.15, 'And if you reasonably believe your health'.length] }; // long lines: two subtitles, two lines max
function frame(t) {
  const cues = Object.values(VO).flatMap((c, i, a) => { const t0 = i ? c[0] - .05 : 0, t1 = i + 1 < a.length ? Math.min(a[i + 1][0] - .05, c[1] + .5) : DUR, sp = SPLIT[i]; return sp ? [[t0, c[0] + sp[0], c[2].slice(0, sp[1])], [c[0] + sp[0], t1, c[2].slice(sp[1])]] : [[t0, t1, c[2]]]; }).map(c => [c[0], c[1], c[2].trim()]);
  const caps = captions(t, cues, 1306);
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA, '', 1010) + caps;
  let s; const H0 = 'EAZY88 · FARM WORK', worker = (x, y, z, o) => you(x, y, z, { blink: blinkAt(t, 2.1), t, ...o }) + (o.wet ? drops(x, y, t) : '');
  if (t < A('p02') - .1) { // hook
    s = field(t) + header(H0, false) + block(['40°C AT THE FARM.', '*KEEP WORKING?*'], 300, { ...O, size: 220 }).svg + sun(700, 930, 1.05, t) + thermo(220, 1060, .72, .72 + .24 * smooth(prog(t, 0, 1.6)) + .02 * sin(t * 9), t, '40°');
    s += worker(700, 1640, 1.35, { mood: t > 1.3 ? 'worry' : 'flat', look: [-.2, -1], wet: 1 }) + kevin(250, 1690, .9, { t, look: [.4, -1], mood: 'scream' });
  } else if (t < A('p03') - .1) { // no number in the law
    const q = t - A('p02') + .1, c = ['35°', '38°', '40°', '42°', '45°'][Math.floor(t * 7) % 5], stop = q > 1.5; s = R(0, 0, W, H, 0, C.teal) + rays(510, 900, 1800, 16, C.cream, t * .1, .09) + header(H0) + block(['THE LAW HAS', '*NO MAGIC NUMBER*'], 300, { ...O, size: 220 }).svg;
    s += G(at(510, 940, Math.max(.001, pop(q, 0, .3)), 1.2 * sin(t * 2)), P('M0 -250 Q-200 -310 -410 -250 L-410 250 Q-200 190 0 250Z', C.cream, 13) + P('M0 -250 Q200 -310 410 -250 L410 250 Q200 190 0 250Z', C.cream, 13) + [0, 1, 2, 3, 4].map(i => L([[-350, -170 + i * 70], [-70, -185 + i * 70]], C.n3, 11)).join('') + T(208, -130, '“STOP WORK', { size: 62, fill: '#6B6155', anchor: 'middle' }) + T(208, -60, 'TEMPERATURE”', { size: 62, fill: '#6B6155', anchor: 'middle' }) + T(208, 130, stop ? '???' : c, { size: 190, fill: C.primary, anchor: 'middle' }));
    s += worker(540, 1660, 1.3, { mood: stop ? 'worry' : 'flat', look: [.3, -1], wet: 1 });
  } else if (t < A('p04') - .15) { // what the boss has to do
    s = field(t, 0) + header(H0, false) + block(['YOUR BOSS MUST', '*MANAGE THE HEAT*'], 300, { ...O, size: 190 }).svg;
    const I = [['w', 'WATER', 2.05], ['s', 'SHADE', 2.6], ['b', 'BREAKS', 3.1], ['c', 'COOLER HOURS', 3.55]];
    s += I.map(([k, l, a], i) => { const x = i % 2 ? 732 : 288, y = 768 + Math.floor(i / 2) * 306, on = A('p03') + a; return G(at(x, y), R(-202, -140, 404, 286, 34, 'rgba(20,17,13,.14)')) + (t < on ? '' : G(at(x, y + 3 * sin(t * 4 + i), pop(t, on, .26), i % 2 ? 1.5 : -1.5), R(-202, -140, 404, 286, 34, [C.cream, '#CDEFD9', '#FAD0B0', C.sun][i], 12) + G(at(0, -40, .84), ICO[k](t)) + T(0, 122, l, { size: 70, fill: C.ink, anchor: 'middle' }))); }).join('');
    const n = I.filter(i => t >= A('p03') + i[2]).length; s += worker(250, 1680, 1.2, { mood: n > 2 ? 'happy' : 'flat', look: [.3, -1], wet: n < 1 ? 1 : 0 }) + G(at(760, 1680, 1.1), boss(0, 0, 1, { t, look: [-.3, -.9], blink: blinkAt(t, 2.5), mug: false }));
  } else if (t < A('p06') - .2) { // you can stop
    const tell = t >= A('p05') - .1, q = t - A('p04') + .15, go = t > A('p04') + 3.75; s = field(t, tell ? 0 : 1) + header(H0, false);
    s += (tell ? block(['TELL YOUR BOSS', '*STRAIGHT AWAY*'], 300, { ...O, size: 200 }) : block(go ? ['SERIOUS RISK NOW?', '*YOU CAN STOP.*'] : ['SERIOUS RISK TO', '*YOUR HEALTH?*'], 300, { ...O, size: 200 })).svg;
    if (!tell) { const k = pop(t, A('p04') + 3.75, .26); s += sun(510, 910, go ? .78 : .95, t) + (go ? G(at(510, 900, Math.max(.001, k), 3 * sin(t * 4)), P([...Array(8).keys()].map(i => `${i ? 'L' : 'M'}${(252 * cos(PI / 8 + i * PI / 4)).toFixed(1)} ${(252 * sin(PI / 8 + i * PI / 4)).toFixed(1)}`).join(' ') + 'Z', C.cream, 14) + P([...Array(8).keys()].map(i => `${i ? 'L' : 'M'}${(220 * cos(PI / 8 + i * PI / 4)).toFixed(1)} ${(220 * sin(PI / 8 + i * PI / 4)).toFixed(1)}`).join(' ') + 'Z', RED) + T(0, 68, 'STOP', { size: 190, anchor: 'middle' })) : '');
      s += worker(540, 1650, 1.38, { mood: go ? 'flat' : q > 1.6 ? 'scream' : 'worry', look: [0, -1], wet: 1 }) + (go ? '' : thermo(170, 1120, .5, .97, t, '') + thermo(850, 1120, .5, .97, t, '')); }
    else { const k = t > A('p05') + 1.75; s += bubble(390, 860, ["“It's too hot.", 'I need to stop.”'], 300, 1040, { size: 68 }) + (k ? G(at(0, 0), bubble(660, 1120, ['“OK. Shed job', 'instead.”'], 780, 1230, { size: 60, fill: C.greenL })) : '');
      s += worker(260, 1650, 1.28, { mood: 'flat', look: [.9, -.1], wet: k ? 0 : 1 }) + G(at(770, 1650, 1.12), boss(0, 0, 1, { t, talk: k ? 1 : 0, look: [-.9, 0], blink: blinkAt(t, 2.5) })); }
    const F = 'Model WHS law. Victoria has its own rules.', wd = tw(F, 32, 'j', 700, 0); s += R(510 - wd / 2 - 26, 1386, wd + 52, 54, 27, C.ink) + T(510, 1424, F, { size: 32, f: 'j', wt: 700, anchor: 'middle', ls: 0, chk: false });
  } else { // emergency
    const q = t - A('p06') + .2, fl = .5 + .5 * sin(t * 6); s = R(0, 0, W, H, 0, RED) + rays(510, 900, 1800, 16, C.sun, t * .25, .14 + .08 * fl) + header(H0) + block(['HEAT STROKE?', '*CALL 000*'], 300, { ...O, size: 250 }).svg;
    s += G(at(510, 990, Math.max(.001, pop(q, .15, .28)), 2.5 * sin(t * 30) * (Math.floor(t * 1.5) % 2)), R(-168, -250, 336, 520, 54, C.ink) + R(-142, -222, 284, 464, 36, C.cream) + T(0, -50, '000', { size: 150, fill: RED, anchor: 'middle' }) + T(0, 20, 'TRIPLE ZERO', { size: 44, fill: C.ink, anchor: 'middle' }) + E(0, 130, 70, 70, C.green, 11) + G(at(0, 130, .26, -38), P('M-226 20 Q-250 -84 -150 -92 Q0 -122 150 -92 Q250 -84 226 20 Q180 44 138 20 Q128 -26 92 -30 L-92 -30 Q-128 -26 -138 20 Q-180 44 -226 20Z', C.cream)));
    s += [-1, 1].map(k => [0, 1].map(i => P(`M${510 + k * (230 + i * 62)} ${900 - i * 44} Q${510 + k * (276 + i * 76)} 990 ${510 + k * (230 + i * 62)} ${1080 + i * 44}`, 'none', 18, C.cream)).join('')).join('');
    s += you(300, 1660, 1.28, { mood: 'scream', look: [.3, -1], t }) + kevin(790, 1670, .95, { t, look: [-.3, -1], mood: 'scream', run: .3 });
  }
  return s + endCard(t, T_CTA, CTA, '', 1010) + caps;
}
