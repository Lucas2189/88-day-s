// Kevin, episode 3: he counts his work days on the wall
const T_85 = 2.15, T_SP = 3.95, T_ONE = 5.45, T_EYE = 6.75, T_CTA = 8.35, DUR = 12.6;
const CTA = ["DON'T BE KEVIN.", 'TRACK YOUR WORK DAYS', '*ON YOUR PHONE.*'];
const GX = i => 128 + (i % 6) * 137, GY = i => 640 + Math.floor(i / 6) * 162;
const count = t => t < T_85 ? Math.floor(lerp(38, 84.99, prog(t, 0, T_85 - .1))) : 85 + Math.min(2, Math.floor((t - T_85) / .58));
function marks(n, t) { // tally in fives
  let s = ''; for (let i = 0; i < n; i++) { const g = Math.floor(i / 5), k = i % 5, x = GX(g), y = GY(g), j = ((i * 37) % 11) - 5; s += k < 4 ? L([[x + k * 27 + j * .5, y + j], [x + k * 27 - j * .4, y + 106 + j * .6]], C.pdark, 12) : L([[x - 16, y + 84 + j], [x + 98, y + 20 - j]], C.pdark, 12); }
  return s;
}
function wall(t) {
  let s = R(0, 0, W, H, 0, C.sun); const r = rnd(8);
  for (let i = 0; i < 12; i++) { const x = r() * 1000, y = 260 + r() * 1500; s += L([[x, y], [x + 50 + 60 * r(), y + 8]], '#EBC48F', 9); }
  s += [[-30, 1210], [900, 1560]].map(([x, y]) => G(at(x, y), [0, 1, 2].map(j => [0, 1].map(i => R(i * 126 + (j % 2) * 40, j * 62, 116, 52, 8, '#D98B57', 8)).join('')).join(''))).join('');
  return s + R(0, 1790, W, 140, 0, '#8A5A3C', 11) + R(0, 1790, W, 22, 0, '#A9713F');
}
// Kevin with four markers, same leg maths as kit.js
function writer(t, x, y, s, run, mood, look) {
  const F = [[176, -196], [262, -36]], cols = [C.primary, C.teal, C.greenD, C.pdark]; let pens = '';
  for (const sd of [-1, 1]) for (const i of [0, 1]) { const ph = run * sin(t * 34 + i * 1.7 + (sd > 0 ? 1.6 : 0)), fx = sd * (F[i][0] + 34 * ph), fy = F[i][1] + 26 * ph; pens += G(at(fx, fy, 1, sd * (i ? 26 : 8)), P('M-11 -62 L0 -88 L11 -62Z', C.ink) + R(-17, -64, 34, 96, 9, cols[(sd > 0 ? 2 : 0) + i], 8) + R(-17, 6, 34, 26, 8, '#fff', 7)); }
  return G(at(x, y, s), kevin(0, 0, 1, { t, run, mood, look, blink: blinkAt(t, 1.6) }) + pens);
}
const glove = (x, y, r) => G(at(x, y, 1, r), limb([[60, 40], [320, 210], [1500, 640]], C.yellow, 110, 11) + R(-120, -96, 240, 176, 30, C.leaf, 11) + R(-120, 32, 240, 48, 18, C.yellow, 9) + [[-60, -50], [10, -20], [60, -58], [-20, 2]].map(p => E(p[0], p[1], 11, 9, C.greenD)).join('') + [-66, -16, 34, 80].map((k, i) => limb([[k + 24, 66], [k, -14 + (i % 2) * 8]], C.yellow, 38, 9)).join(''));
const SWP = 1.26; // three passes, one per row
function sponge(t) { const q = clamp((t - T_SP - .08) / SWP), row = Math.min(2, Math.floor(q * 3)), u = q * 3 - row; return { q, row, x: row % 2 ? lerp(-60, 1130, smooth(u)) : lerp(1130, -60, smooth(u)), y: 694 + row * 162 + 14 * sin(t * 40) }; }
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA, peek(t));
  const O = { size: 168, fill: C.ink, hi: C.primary, lh: 1.1 };
  let s = wall(t);
  if (t >= T_EYE) { // close-up on eight wet eyes
    const q = t - T_EYE, z = lerp(1.6, 3.5, outBack(clamp(q / .3), 1.1));
    s = R(0, 0, W, H, 0, C.teal) + rays(510, 1100, 1800, 16, C.cream, t * .1, .1) + G(at(510, lerp(1200, 1140, clamp(q / .3)) + 5 * sin(t * 24), z), G('translate(0 0)', kevin(0, 0, 1, { t, mood: 'sad', look: [0, -.4], pack: false })));
    const EY = [[-36, 4, 1], [36, 4, 1], [-78, -40, .5], [-52, -58, .5], [-20, -64, .5], [20, -64, .5], [52, -58, .5], [78, -40, .5]];
    s += EY.map((e, i) => { const p = (q * 1.25 + i * .37) % 1, x = 510 + e[0] * z, y = 1140 + (e[1] + 16 * e[2]) * z + p * p * 420, k = e[2] * 2.1; return q > .2 ? G(at(x, y, k * (1 - .3 * p)), P('M0 -52 Q40 6 0 34 Q-40 6 0 -52Z', '#fff', 9) + E(-9, 6, 6, 10, C.tealL)) : ''; }).join('');
    return s + header('KEVIN · EPISODE 3') + block(['EIGHT EYES.', '*ZERO* BACKUP.'], 312, { size: 186, out: C.ink, ow: 26, hi: C.yellow, lh: 1.1 }).svg + endCard(t, T_CTA, CTA, peek(t));
  }
  const sp = sponge(t), wiping = t > T_SP + .08, done = t > T_SP + .08 + SWP;
  if (!wiping) s += marks(count(t), t);
  else if (!done) { // unwiped part of the current row + rows below
    const y0 = 624 + sp.row * 162; s += `<clipPath id="uw"><rect x="${sp.row % 2 ? sp.x.toFixed(0) : 0}" y="${y0}" width="${(sp.row % 2 ? W - sp.x : Math.max(0, sp.x)).toFixed(0)}" height="162"/><rect x="0" y="${y0 + 162}" width="${W}" height="600"/></clipPath><g clip-path="url(#uw)">${marks(87, t)}</g>`;
  }
  if (wiping) { const e = done ? 1 : 0, r = rnd(5); for (let i = 0; i < 16; i++) { const x = 90 + r() * 860, y = 690 + r() * 410, row = Math.floor((y - 624) / 162); if (!done && row >= sp.row) continue; s += E(x, y - 10 * sin(t * 2 + i), 14 + 16 * r(), 14 + 16 * r(), 'rgba(255,255,255,.75)', 5, C.tealL); } }
  if (t >= T_ONE + .12) s += L([[430, 700], [424, 900]], C.pdark, 22);
  const run = t < T_SP ? .55 : 0, mood = t < T_SP + .1 ? 'happy' : t < T_ONE + .3 ? 'scream' : 'sad';
  s += writer(t, 540, 1480 + (t < T_SP ? 6 * sin(t * 12) : 0), 1.32, run, mood, t < T_SP ? [.7 * sin(t * 9), -.9] : wiping && !done ? [clamp((sp.x - 540) / 400, -1, 1), -.9] : [-.2, -1]);
  if (wiping && !done) s += glove(sp.x, sp.y, 0);
  s += header('KEVIN · EPISODE 3', false);
  if (t < T_85) s += block(['*KEVIN* COUNTS HIS', 'DAYS ON THE WALL.'], 306, O).svg;
  else if (t < T_SP + .08) { const n = count(t); s += G(at(510, 520, 1 + .12 * Math.exp(-((t - T_85) % .58) * 14)), T(0, 0, `DAY ${n}${n === 87 ? '…' : '.'}`, { size: 226, anchor: 'middle', fill: C.ink })); }
  else if (t < T_ONE) s += G(at(510, 500, 1, 3 * sin(t * 26)), shout(0, 0, 'SQUEAK SQUEAK', { size: 136, fill: C.cream }));
  else s += block(['KEVIN IS BACK', 'TO *DAY 1.*'], 306, { ...O, size: 210 }).svg;
  return s + endCard(t, T_CTA, CTA, peek(t));
}
function peek(t) { const q = t - T_CTA; return kevin(540, 340 - 8 * sin(q * 3) + 220 * (1 - outBack(clamp((q - .5) / .4))), .92, { t, mood: q > 1.6 ? 'happy' : 'sad', wave: q > 1.6 ? 1 : 0 }); }
