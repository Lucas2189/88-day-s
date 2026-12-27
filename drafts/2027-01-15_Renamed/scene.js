// Australians will rename you in 3 days. (work badges crossed out with a marker)
const T0 = 2.0, D = 1.3, T_YOU = T0 + 4 * D, T_RULE = T_YOU + 2.0, T_CTA = T_RULE + 2.3, DUR = Math.round((T_CTA + 4.4) * 30) / 30;
const CTA = ["THEY'LL FORGET YOUR NAME.", "DON'T FORGET YOUR", '*WORK DAYS.*'];
const N = [['BARRY', 'BAZZA', C.primary], ['SHARON', 'SHAZZA', C.green], ['DAVID', 'DAVO', C.teal], ['JONATHAN', 'JONO', C.sunset], ['YOU', '“FRENCHIE”', C.pdark]];
const BG = [C.tealL, C.sun, C.sunset, C.greenL, C.yellow];
const strike = (w, p, c) => { let d = [], n = Math.round(46 * p); for (let i = 0; i <= n; i++) { const u = i / 46, k = u * 3; const seg = Math.min(2, Math.floor(k)), f = k - seg; d.push([lerp(-w / 2, w / 2, seg % 2 ? 1 - f : f), [-34, 18, 22][seg] + [52, 4, -58][seg] * f + 6 * sin(i * 1.7)]); } return n > 0 ? L(d, c, 26) : ''; };
const marker = (x, y, r = 24) => G(at(x, y, 1, r), P('M-11 -8 L11 -8 L5 -40 L-5 -40Z', C.ink).replace('M-11 -8', 'M-11 -40').replace('L11 -8', 'L11 -40').replace('L5 -40', 'L6 -4').replace('L-5 -40', 'L-6 -4') + R(-24, -110, 48, 72, 12, C.cream, 8) + R(-30, -300, 60, 200, 18, C.ink) + R(-30, -210, 60, 60, 0, C.primary));
function badge(t, q, i, x = 510, y = 850) { // q = local time
  const [a, b, c] = N[i], drop = 1 - outBack(clamp(q / .22), 1.4), st = i === 4 ? .75 : .38, wr = i === 4 ? 1.1 : .62, crossed = prog(q, st, .22), written = prog(q, wr, .28);
  const rot = 5 * sin(t * 2.6) * .4 + (i % 2 ? 2 : -2) + 10 * drop, wa = tw(a, 170), sb = Math.min(230, 700 / tw(b, 100) * 100);
  let s = P('M-30 -262 Q-44 -372 0 -372 Q44 -372 30 -262', 'none', 34) + P('M-30 -262 Q-44 -372 0 -372 Q44 -372 30 -262', 'none', 18, c);
  s += R(-400 + 12, -270 + 16, 800, 540, 46, 'rgba(51,45,38,.25)') + R(-400, -270, 800, 540, 46, '#fff', 13) + P('M-400 -110 L-400 -224 Q-400 -270 -354 -270 L354 -270 Q400 -270 400 -224 L400 -110Z', c, 13) + T(0, -164, "G'DAY, MY NAME IS", { size: 90, anchor: 'middle', chk: false });
  s += T(0, 32, a, { size: 150, fill: '#8C7F6F', anchor: 'middle', chk: false }) + G(at(0, -22), strike(wa, crossed, C.ink));
  if (written > 0) { const w = tw(b, sb), id = 'wr' + i; s += `<clipPath id="${id}"><rect x="${-w / 2 - 20}" y="40" width="${(w + 40) * written}" height="230"/></clipPath><g clip-path="url(#${id})">` + G(at(0, 226, 1, -2), T(0, 0, b, { size: sb, fill: C.primary, anchor: 'middle', chk: false })) + '</g>'; }
  if (between(q, st - .12, wr + .36)) { const w = tw(b, sb), mx = q < wr ? lerp(-wa / 2, wa / 2, crossed) : lerp(-w / 2, w / 2, written), my = q < wr ? 10 : 226 - 20 * abs(sin(q * 40)); s += marker(mx, my, 24); }
  return G(at(x, y - 900 * drop, 1, rot), s);
}
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA);
  let s = '', k = t < T0 ? -1 : Math.min(4, Math.floor((t - T0) / D)), q = k < 0 ? t : t - T0 - k * D;
  const bg = k < 0 ? C.orange : BG[k];
  s += R(0, 0, W, H, 0, k > 0 && q < .3 ? BG[k - 1] : k === 0 && q < .3 ? C.orange : bg) + (k >= 0 && q < .3 ? `<circle cx="540" cy="850" r="${(1700 * outCubic(q / .3)).toFixed(0)}" fill="${bg}"/>` : '') + rays(540, 850, 1700, 16, C.cream, t * .12, .16) + header('EAZY88 · AUSSIE SLANG', false);
  const O = { size: 150, fill: C.ink, hi: C.cream, lh: 1.12 };
  if (k < 0) {
    s += block(['AUSTRALIANS WILL'], 318, { size: 124, fill: C.ink }).svg + block(['RENAME YOU', 'IN 3 DAYS.'], 450, { size: 208, out: C.ink, ow: 28, lh: 1.08 }).svg;
    s += G(at(510, 1040, .82, 3 * sin(t * 3)), R(-388, -184, 800, 400, 46, 'rgba(51,45,38,.25)') + R(-400, -200, 800, 400, 46, '#fff', 13) + P('M-400 -50 L-400 -154 Q-400 -200 -354 -200 L354 -200 Q400 -200 400 -154 L400 -50Z', C.primary, 13) + T(0, -94, "G'DAY, MY NAME IS", { size: 90, anchor: 'middle', chk: false }) + T(0, 126, 'YOUR NAME', { size: 150, fill: '#8C7F6F', anchor: 'middle', chk: false }) + G(at(0, 72), strike(tw('YOUR NAME', 150), prog(t, .35, .7), C.ink)) + (t < 1.25 ? marker(lerp(-280, 280, prog(t, .35, .7)), 100) : ''));
  } else if (t < T_RULE) {
    const [a, b] = N[k], w = k === 4 ? 1.1 : .62; const z = fit([a + ' → ' + b], 190, 836); s += T(80, 500, a + ' →', { size: z, fill: C.ink }) + (q > w ? G(at(80 + tw(a + ' → ', z), 500, pop(q, w, .2)), T(0, 0, b, { size: z, out: C.ink, ow: 24, fill: C.cream })) : '');
    s += badge(t, q, k, 510, 900);
    if (k === 4) s += stampMark(t, T_YOU + 1.45, 700, 1220, 'FOREVER.', C.primary, { size: 130, rot: -7 });
  } else {
    s += block(['THE RULE:'], 318, { size: 130, fill: C.ink }).svg + block(['CUT IT SHORT, THEN ADD'], 460, { size: 110, fill: C.ink }).svg;
    s += [['-O', C.primary], ['-Y', C.green], ['-ZZA', C.teal]].map(([l, c], i) => { const a = T_RULE + .45 + i * .35, x = [196, 462, 770][i], w = [232, 232, 328][i]; return t < a ? '' : G(at(x, 850, pop(t, a, .25) * (1 + .03 * sin(t * 7 + i * 2)), [-5, 3, -3][i]), R(-w / 2, -150, w, 300, 44, c, 13) + T(0, 80, l, { size: [210, 210, 172][i], anchor: 'middle' })); }).join('');
    if (t > T_RULE + 1.5) s += G(at(510, 1130, pop(t, T_RULE + 1.5, .22)), chip(0, 0, '“Mate” still works for everyone.', { size: 46, fill: C.cream, col: C.ink, sw: 8 }));
  }
  const hit = k === 4 && q > 1.1;
  s += boss(300, 1610, 1.2, { t, talk: k >= 0 && t < T_RULE && q > (k === 4 ? 1.1 : .62) && q < 1.15 + (k === 4 ? .6 : 0) ? 1 : 0, blink: blinkAt(t, 1.9), look: [.5, -.6] }) + you(790, 1640, 1.25, { mood: hit ? 'worry' : k < 0 ? 'happy' : 'flat', t, look: hit ? [-.6, -.4] : [-.3, -1], blink: blinkAt(t, 2.5) });
  return s + endCard(t, T_CTA, CTA);
}
