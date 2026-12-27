// 5 free things in Australia nobody told me about (7 s, seamless loop; the list is in the caption)
const DUR = 7, w = k => 2 * PI * k / DUR; // whole cycles in 7 s
const T_G = 3.3; // the gull grabs a sausage
const snag = (x, y, r = 0, c = '#B5532B') => G(at(x, y, 1, r), R(-62, -19, 124, 38, 19, c, 9) + [-30, 0, 30].map(k => L([[k - 7, -9], [k + 5, 9]], C.ink, 5)).join('') + L([[-70, 0], [-62, 0]], C.ink, 8) + L([[62, 0], [70, 0]], C.ink, 8));
const TAGS = [
  () => R(-32, -40, 64, 80, 8, '#fff', 7) + T(0, -6, 'TFN', { size: 32, fill: C.ink, anchor: 'middle', chk: false }) + [0, 1].map(i => R(-20, 8 + i * 14, 40, 7, 3, C.n3)).join(''),
  () => P('M-42 -34 Q-42 -42 -32 -42 L32 -42 Q42 -42 42 -34 L42 10 Q42 20 32 20 L-6 20 L-26 42 L-24 20 L-32 20 Q-42 20 -42 10Z', C.greenL, 7) + T(0, 8, '$?', { size: 46, fill: C.ink, anchor: 'middle', chk: false }),
  () => G(at(0, 6, .62, -18), snag(0, 0)) + [-22, 0, 22].map(k => P(`M${k} -22 q8 -10 0 -20`, 'none', 5)).join(''),
  () => R(-32, -40, 48, 80, 8, C.primary, 7) + R(-22, -30, 28, 24, 4, C.cream, 5) + P('M16 -14 Q36 -14 34 8 Q32 26 40 26 Q48 26 46 0 L30 -22', 'none', 7),
  () => icon(-42, -42, 84),
];
function gull(t) { // swoop from the right, grab, climb out to the left
  const q = t - T_G; if (q < -1.0 || q > 1.5) return '';
  const a = q < 0 ? prog(q, -1, 1) : 0, x = q < 0 ? lerp(1250, 700, smooth(a) * .4 + a * .6) : 700 - 900 * smooth(prog(q, .08, 1.3)), y = q < 0 ? lerp(700, 1070, a * a) : lerp(1070, 800, smooth(prog(q, .06, 1.2))), f = sin(q * 26) * (q < -.45 ? .25 : 1);
  let b = P(`M10 -10 Q50 ${-120 * f - 20} 170 ${-110 * f} Q110 ${-30 * f} 50 14Z`, '#9A9184', 9);
  b += P('M-90 0 Q-60 -52 20 -40 Q80 -30 140 6 Q80 34 10 34 Q-60 36 -90 0Z', '#fff', 10) + E(-92, -22, 40, 36, '#fff', 10) + E(-104, -30, 7, 8, C.ink) + P('M-126 -22 L-176 -8 L-126 2Z', C.yellow, 8) + P('M120 -4 L186 -14 L176 18Z', C.ink, 6);
  b += P(`M-10 -10 Q20 ${-140 * f - 20} 110 ${-150 * f} Q80 ${-40 * f} 40 14Z`, '#DDD4C5', 9) + (q > 0 ? snag(-190, 10, 8) : '');
  return G(at(x, y, 1.12, q < 0 ? -14 : 12), b);
}
function frame(t) {
  const k = Math.floor(t / 1.4) % 5; let s = `<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.sunset}"/><stop offset="1" stop-color="${C.sun}"/></linearGradient></defs>` + R(0, 0, W, 1010, 0, 'url(#sk)') + E(800, 890, 120, 120, C.cream) + rays(800, 890, 1500, 14, C.cream, t / DUR * 2 * PI / 14, .2);
  // bay and sand
  s += R(0, 940, W, 300, 0, C.teal) + R(0, 936, W, 9, 0, C.ink); for (let i = 0; i < 9; i++) { const X = (i * 260 + 60 * sin(w(1) * t + i)) % 1240 - 80; s += P(`M${X} ${990 + (i % 3) * 56} q24 -22 48 0 t48 0`, 'none', 9, C.tealL); }
  s += G(at(180 + 24 * sin(w(1) * t), 936 + 5 * sin(w(2) * t)), P('M-60 0 L60 0 L44 26 L-44 26Z', C.cream, 8) + P('M0 -8 L0 -104 L54 -8Z', C.primary, 7) + P('M-8 -8 L-8 -84 L-44 -8Z', C.cream, 7));
  s += R(0, 1190, W, 760, 0, C.greenD) + R(0, 1186, W, 9, 0, C.ink); for (let i = 0; i < 22; i++) { const X = (i * 317) % 1080, Y = 1240 + (i * 211) % 640; s += P(`M${X - 16} ${Y} L${X - 8} ${Y - 26} L${X} ${Y} L${X + 9} ${Y - 30} L${X + 18} ${Y}`, 'none', 6, C.green); }
  // you, behind the barbecue
  const near = between(t, T_G - .7, T_G + 1.5), gx = near ? clamp((700 - 900 * smooth(prog(t, T_G + .08, 1.3)) - 355) / 300, -1, 1) : .2 * sin(w(2) * t), thr = prog(t, 5.35, .55);
  const hx = lerp(560, 660, smooth(prog(t, 5.0, .4)) * (1 - smooth(prog(t, 5.95, .5)))), hy = 1048 + 10 * sin(w(6) * t) - 60 * sin(clamp((t - 5.0) / 1.4) * PI);
  s += G(at(355, 992, 1.0), P('M-150 420 Q-156 150 -76 112 L76 112 Q156 150 150 420Z', C.green, 10) + R(-28, 70, 56, 60, 18, C.cream, 8) + head(0, 0, 1, { mood: between(t, T_G - .1, T_G + 1.6) ? 'scream' : t > 4.9 && t < 6.6 ? 'flat' : 'happy', look: [gx, near ? .1 : .5], blink: blinkAt(t, 3.5), t }) + P('M-70 210 L70 210 L84 420 L-84 420Z', C.cream, 9) + T(0, 316, 'SNAGS', { size: 50, fill: C.primary, anchor: 'middle', chk: false }));
  // barbecue: brick base + steel plate
  s += R(180, 1190, 780, 620, 18, '#D98B57', 12); for (let r = 0; r < 8; r++) for (let c = 0; c < 6; c++) s += R(196 + c * 128 - (r % 2) * 46 + (r % 2 && !c ? 46 : 0), 1206 + r * 74, (r % 2 && !c) ? 72 : 118, 62, 6, r % 2 ? '#C97A48' : '#D98B57', 6);
  s += R(140, 1126, 860, 74, 16, '#CFC4B4', 12) + R(196, 1118, 748, 30, 12, '#6B6155', 9);
  s += kevin(700, 1650, .95, { t: t * w(3) / 2.2, look: [near ? gx : -.2, -.9], mood: between(t, T_G, T_G + 1.6) ? 'scream' : 'happy', blink: blinkAt(t, 3.5, 1.1), pack: true });
  // smoke, sausages
  for (let i = 0; i < 6; i++) { const p = ((t / DUR) * 5 + i / 6) % 1, X = 470 + (i * 97) % 440 + 18 * sin(p * 9 + i); s += G('', E(X, 1080 - 190 * p, 13 + 26 * p, 13 + 26 * p, '#fff'), .5 * (1 - p)); }
  const jig = i => 3 * sin(w(12) * t + i * 2), gone = t >= T_G && t < 5.85;
  for (const [i, X] of [450, 600, 760, 890].entries()) if (!(i === 1 && gone)) s += snag(X - (i === 1 ? 0 : 0), 1104 + jig(i), jig(i), i % 2 ? '#B5532B' : '#A5451F');
  if (thr > 0 && thr < 1 && t < 5.9) s += snag(lerp(470, 600, thr), 1104 - 220 * sin(thr * PI), 360 * thr);
  s += limb([[420, 1150], [470, 1130], [hx - 60, hy + 14]], C.green, 42, 9) + E(hx - 56, hy + 14, 28, 26, C.cream, 9) + limb([[hx - 36, hy + 6], [hx + 44, hy + 34 + 4 * sin(w(6) * t)]], '#CFC4B4', 9, 6) + limb([[hx - 36, hy + 20], [hx + 40, hy + 50]], '#CFC4B4', 9, 6);
    // five tags on a string
  s += P('M-10 690 Q510 752 1090 690', 'none', 8);
  TAGS.forEach((a, i) => { const x = 146 + i * 182, y = 708 + 18 * (1 - ((x - 510) / 420) ** 2), on = i === k, z = on ? 1.0 + .06 * abs(sin(w(5) * t)) : .84; s += G(at(x, y, z, 5 * sin(w(3) * t + i * 1.2)), L([[0, -8], [0, 20]], C.ink, 6) + R(-70, 16, 140, 172, 18, on ? C.yellow : C.cream, 9) + G(at(0, 76), a()) + T(0, 174, '$0', { size: 52, fill: on ? C.ink : C.primary, anchor: 'middle', chk: false }) + G(at(-62, 24), E(0, 0, 25, 25, C.ink) + T(0, 13, String(i + 1), { size: 36, anchor: 'middle', chk: false }))); });
  s += gull(t) + (between(t, T_G + .25, T_G + 1.5) ? G(at(770, 1050, pop(t, T_G + .25, .2), -6), shout(0, 0, 'OI!', { size: 170 })) : '') + header('EAZY88 · BACKPACKER TIPS', false);
  s += block(['5 *FREE* THINGS', 'IN AUSTRALIA'], 302, { size: 138, fill: C.cream, hi: C.yellow, out: C.ink, ow: 24, lh: 1.1 }).svg + T(80, 662, 'NOBODY TOLD ME ABOUT', { size: 80, fill: C.ink });
  const a = smooth(prog(t, 2.0, .3)) * (1 - smooth(prog(t, 6.65, .3)));
  if (a < .5) s += G(at(510, 1330, 1, 0, Math.max(.02, 1 - 2 * a)), R(-330, -50, 660, 100, 50, C.ink) + T(-26, 17, 'The list is in the caption', { size: 42, f: 'j', wt: 800, anchor: 'middle', ls: 0 }) + G(at(284, 6 * sin(w(7) * t)), P('M0 -24 L0 18 M-18 2 L0 22 L18 2', 'none', 9, C.yellow)));
  else s += G(at(510, 1330, 1, 0, 2 * a - 1), R(-430, -52, 860, 104, 52, C.cream, 10) + icon(-410, -36, 72) + T(-316, 15, 'Number 5: search *EAZY88* · App Store', { size: 37, f: 'j', wt: 800, fill: C.ink, hi: C.primary, ls: 0 }));
  return s;
}
