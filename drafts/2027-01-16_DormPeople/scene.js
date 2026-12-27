// 5 people you meet in every dorm. (wall of bunks at night, one bed lights up at a time)
const T0 = 1.8, D = 1.9, T5 = T0 + 4 * D, T_CTA = T5 + 2.7, DUR = Math.round((T_CTA + 4.3) * 30) / 30;
const CTA = ['BE *NUMBER 5.*', 'TRACK YOUR WORK DAYS.'];
const NIGHT = '#17352F', NIGHT2 = '#1F443C', M = '#6B6155';
const BW = 500, BH = 370, X = [20, 560], Y = [690, 1080, 1470]; // six berths, drawn in wall coordinates
const berth = i => [X[i % 2], Y[Math.floor(i / 2)] ?? 1860];
const LINES = [['1. THE 5 AM PLASTIC', '*BAG PACKER*'], ['2. THE', '*CHAINSAW*'], ['3. THE 3 AM', '*VIDEO CALLER*'], ['4. “I\'M ONLY HERE', '*FOR A WEEK*”'], ['5. KNOWS EXACTLY HOW', '*MANY WORK DAYS*']];
const plastic = (x, y, r, s = 1) => G(at(x, y, s, r), P('M-62 60 Q-80 -20 -44 -40 Q-30 -84 -14 -44 L14 -44 Q30 -84 44 -40 Q80 -20 62 60 Q0 74 -62 60Z', 'rgba(254,244,230,.92)', 8) + L([[-34, -10], [-20, 34]], C.n3, 6) + L([[24, -16], [30, 26]], C.n3, 6) + L([[2, -4], [-2, 40]], C.n3, 6));
const clock = (x, y, h, on) => G(at(x, y), R(-64, -34, 128, 68, 14, C.ink) + T(0, 24, h, { size: 58, fill: on ? C.yellow : '#7a6a52', anchor: 'middle', chk: false }));
function bed(i, t, on, q, mad) { const nap = mad ? 'worry' : 'sleep', up = [.3, -1]; // contents in a BW x BH box, mattress top at y 270
  const wall = on ? ['#FCD9A8', '#A9E3C3', '#8FD0C0', '#FFE0A0', '#FFD2B0', NIGHT2][i] : NIGHT2; let s = R(0, 0, BW, BH, 18, wall, 0), z = '';
  const sheet = [C.primary, C.green, C.teal, C.sunset, C.greenD, C.pdark, C.primary, C.teal][i];
  const pillow = R(22, 214, 150, 66, 30, '#fff', 8), blanket = (x0 = 190, h = 0) => P(`M${x0} 290 L${x0} 236 Q${x0 + 20} ${206 - h} ${x0 + 110} ${212 - h} Q${x0 + 220} ${196 - h} 470 224 L484 290Z`, sheet, 9);
  if (i === 0) { const j = on ? sin(t * 42) : 0; if (on) { z += head(250, 128 + 3 * j, .78, { mood: 'flat', look: [sin(t * 4), .8], t, cap: true, blink: 1 }); z += P('M180 290 Q176 196 214 190 L290 190 Q326 196 322 290Z', C.green, 9); z += plastic(130 + 8 * j, 210, 10 * j) + plastic(386 - 9 * j, 216, -12 * j, 1.05) + plastic(440 + 5 * j, 90 + 6 * j, 14 * j, .7) + limb([[206, 214], [150 + 8 * j, 176]], C.green, 28, 8) + limb([[298, 214], [372 - 9 * j, 184]], C.green, 28, 8); } else z += pillow + head(104, 180, .62, { mood: nap, look: up, cap: true, rot: -8, t }) + blanket(); }
  if (i === 1) { const br = on ? .5 + .5 * sin(t * 5.2) : .4; z += pillow + pal(112, 176 - 6 * br, .74, { style: 'beard', hair: '#8A4B2A', mood: 'none', rot: -14, t }) + G(at(112, 176 - 6 * br, .74, -14), L([[-46, -4], [-14, -2]], C.ink, 8) + L([[14, -2], [46, -4]], C.ink, 8) + E(0, 48, 18, 10 + 18 * br, C.ink)) + blanket(196, 46 * br); if (on) z += G(at(330 + 5 * sin(t * 60), 124 + 5 * sin(t * 47), .9, -10), R(-120, -44, 110, 92, 18, C.primary, 9) + P('M-96 -44 Q-66 -92 -34 -44', 'none', 14) + R(-12, -22, 180, 46, 22, '#C9C2B4', 9) + [0, 1, 2, 3, 4, 5].map(k => P(`M${-2 + ((k * 28 + t * 220) % 160)} -22 l9 -14 l9 14Z`, C.ink)).join('')); }
  if (i === 2) { if (on) z += R(0, 0, BW, BH, 18, 'rgba(20,17,13,.18)') + rays(330, 170, 260, 10, '#fff', t * .3, .35); z += pillow + pal(150, 150, .76, { style: 'bun', hair: '#5E3A26', mood: on ? 'none' : nap, look: on ? [1, .2] : up, t }) + (on ? E(150, 184, 17, 6 + 16 * abs(sin(t * 15)), C.ink) : '') + blanket(196) + (on ? limb([[214, 250], [300, 214]], C.sun, 26, 8) + G(at(334, 160, 1, 8), R(-46, -86, 92, 172, 16, C.ink) + R(-37, -74, 74, 148, 8, C.tealL) + G(at(0, 4, .3), pal(0, 0, 1, { style: 'curly', mood: 'happy', t })) + E(26, -58, 6, 6, C.greenL)) : ''); }
  if (i === 3) { if (on) { for (let k = 0; k < 9; k++) z += E(26 + k * 56, 34 + 16 * sin(k * .8 + 1), 12, 12, [C.yellow, C.primary, C.greenL][(k + Math.floor(t * 4)) % 3], 6); z += G(at(396, 128), R(-66, -62, 132, 100, 10, C.cream, 8) + P('M-50 24 L-14 -26 L12 8 L30 -14 L52 24Z', C.green, 6) + E(34, -36, 11, 11, C.yellow, 5)) + G(at(462, 238), P('M-26 0 L26 0 L20 48 L-20 48Z', C.primary, 8) + E(-14, -24, 16, 28, C.green, 7) + E(14, -30, 16, 32, C.leaf, 7)); } z += pillow + pal(140, 156, .76, { style: 'curly', hair: '#A24A1C', mood: on ? 'smug' : nap, look: on ? [.4, -.2] : up, t, blink: blinkAt(t, 1.6) }) + blanket(200, 6) + (on ? G(at(282, 224, 1, -6), R(-60, -26, 120, 60, 10, C.cream, 8) + T(0, 22, 'BED 4', { size: 46, fill: C.ink, anchor: 'middle', chk: false })) : ''); }
  if (i === 4) { z += pillow + head(140, 150, .8, { mood: on ? 'happy' : nap, look: on ? [.8, 0] : up, t, cap: true, blink: blinkAt(t, 1.8) }) + blanket(206, 4); if (on) { const n = Math.min(24, Math.floor(clamp((q - .15) / 1.35) * 24.99)); z += G(at(362, 132, 1, 3), R(-122, -112, 244, 224, 16, '#fff', 9) + R(-122, -112, 244, 48, 16, C.greenD, 9) + T(0, -76, 'WORK DAYS', { size: 36, anchor: 'middle', chk: false }) + [...Array(24)].map((_, k) => { const x = -98 + (k % 6) * 39, y = -38 + Math.floor(k / 6) * 38; return R(x - 14, y - 14, 28, 28, 6, k < n ? C.greenL : C.n2) + (k < n ? L([[x - 7, y], [x - 2, y + 6], [x + 8, y - 7]], C.greenD, 6) : ''); }).join('')); } }
  if (i >= 5) z += pillow + G(at(200, 190, .62), kevin(0, 0, 1, { t, mood: mad ? 'happy' : 'sleep', look: up, pack: false })) + P('M120 290 L120 250 Q150 226 250 232 Q360 222 470 236 L484 290Z', sheet, 9);
  s = `<clipPath id="bd${i}"><rect x="0" y="0" width="${BW}" height="${BH}" rx="18"/></clipPath><g clip-path="url(#bd${i})">` + s + z + (on ? '' : R(0, 0, BW, BH, 0, mad ? 'rgba(15,34,30,.28)' : 'rgba(15,34,30,.55)')) + '</g>';
  return s + R(-8, 284, BW + 16, 34, 10, M, 9) + R(-8, 318, BW + 16, 52, 6, '#2A2721', 0) + R(0, 0, BW, BH, 18, 'none', 12);
}
function wall(t, on, q, zoom) {
  let s = R(-200, -200, 1480, 2400, 0, NIGHT); for (const x of [6, 540, 1074]) s += limb([[x, 640], [x, 2400]], M, 24, 8);
  for (let i = 0; i < 8; i++) { const [x, y] = berth(i); s += G(at(x, y), bed(i, t, i === on, i === on ? q : 0, zoom && i === on + 2 && q > .45)); }
  return s;
}
const cam = i => { if (i < 0) return [540, 960, 1]; const [x, y] = berth(i); return [x + BW / 2, y + BH / 2, 1.78]; };
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA);
  const k = t < T0 ? -1 : Math.min(4, Math.floor((t - T0) / D)), q = k < 0 ? t : t - T0 - k * D, on = k < 0 ? Math.floor(t * 4.4) % 5 : k;
  const a = cam(k - 1 < 0 ? -1 : k - 1), b = cam(k), e = k < 0 ? 1 : smooth(clamp(q / .34)), mid = k > 0 ? .4 * sin(e * PI) : 0;
  const cx = lerp(a[0], b[0], e), cy = lerp(a[1], b[1], e), z = lerp(a[2], b[2], e) - mid + (k < 0 ? .02 * sin(t * 3) : .025 * clamp(q - .34)), sy = lerp(k < 0 ? 960 : k === 0 ? 960 : 930, k < 0 ? 960 : 930, e);
  const sh = k === 1 && q > .3 ? 4 * sin(t * 55) : 0;
  let s = R(0, 0, W, H, 0, NIGHT) + `<g transform="translate(${510 + (k < 0 ? 30 : 30 * (1 - e)) + sh} ${sy}) scale(${z}) translate(${-cx} ${-cy})">` + wall(t, on, q, k >= 0) + '</g>';
  s += R(0, 0, W, k < 0 ? 676 : 600, 0, NIGHT) + (k < 0 ? '' : P('M0 600 H1080', 'none', 12, C.ink)) + header('EAZY88 · BACKPACKER LIFE');
  if (k < 0) return s + block(['5 PEOPLE YOU MEET'], 318, { size: 150 }).svg + block(['IN *EVERY DORM*'], 476, { size: 176, hi: C.yellow }).svg;
  s += G('', block(LINES[k], 312, { size: 126, hi: [C.sunset, C.greenL, C.tealL, C.yellow, C.greenL][k], lh: 1.14 }).svg, prog(q, .12, .12));
  // on-screen sounds and props under the bed
  if (k === 0) s += (q > .34 ? clock(860, 690, '5:00', true) : '') + [[270, 1190, -7], [720, 1210, 5], [450, 1310, -3]].map(([x, y, r], i) => q > .4 + i * .3 ? G(at(x + 4 * sin(t * 50), y, pop(q, .4 + i * .3, .16), r), shout(0, 0, 'RUSTLE', { size: 120, fill: [C.cream, C.yellow, C.cream][i] })) : '').join('');
  if (k === 1) s += [0, 1, 2, 3, 4].map(i => { const p = ((q * .75 + i / 5) % 1); return T(150 + 660 * p, 1270 - 40 * p + 26 * sin(p * 9), 'Z', { size: 100 + 90 * p, fill: C.greenL, out: C.ink, ow: 22, op: q < .3 ? 0.001 : clamp(4 * (1 - p)), anchor: 'middle', chk: false }); }).join('') + (q > .5 ? G(at(510, 1345, pop(q, .5, .2)), chip(0, 0, 'Bring earplugs.', { size: 50, fill: C.cream, col: C.ink, sw: 8 })) : '');
  if (k === 2) s += (q > .34 ? clock(860, 690, '3:00', true) : '') + (q > .35 ? G(at(510, 1215 + 4 * sin(t * 40), pop(q, .35, .2), -2), shout(0, 0, 'CAN YOU HEAR ME??', { size: 112, fill: C.cream })) : '') + (q > 1.0 ? G(at(510, 1345, pop(q, 1.0, .2)), chip(0, 0, 'Yes. All 6 of us can.', { size: 50, fill: C.tealL, col: C.ink, sw: 8 })) : '');
  if (k === 3) s += stampMark(t, T0 + 3 * D + .75, 510, 1240, 'YEAR 2', C.primary, { size: 170, rot: -6 });
  if (k === 4) s += (q > .3 ? G(at(510, 1268, pop(q, .3, .2)), T(0, 0, "THEY'VE DONE.", { size: 130, fill: C.greenL, out: C.ink, ow: 22, anchor: 'middle' })) : '') + (q > 1.75 ? G(at(510, 1345, pop(q, 1.75, .22)), chip(0, 0, 'No more guessing.', { size: 52, fill: C.cream, col: C.ink, sw: 8 })) : '');
  return s + endCard(t, T_CTA, CTA);
}
