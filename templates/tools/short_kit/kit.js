// Eazy88 short_kit: full-frame illustrated shorts, drawn as SVG by code (one string per frame).
// Brand tokens: brand/brand-identity.md. Everything is original artwork; the only bitmap is the official app icon.
const W = 1080, H = 1920, FPS = 30;
const C = { bg: '#14110D', surface: '#1F1B16', line: '#2E2822', line2: '#3A332B', cream: '#FEF4E6', muted: '#CFC4B4',
  primary: '#DB6530', orange: '#F99660', sunset: '#F2803F', pdark: '#A0431C', sun: '#FCD9A8', green: '#1EAD54',
  greenL: '#72D89A', greenD: '#147839', leaf: '#3FC370', teal: '#0B7F6E', tealL: '#4DB59B', yellow: '#FBB817',
  ink: '#332D26', n1: '#F7F2EA', n2: '#EDE6DA', n3: '#DDD4C5' };
const SAFE = { x0: 80, y0: 220, x1: 940, y1: 1380 };

// ---------- maths
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const smooth = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const lerp = (a, b, e) => a + (b - a) * e;
const prog = (t, t0, d) => clamp((t - t0) / d);
const outCubic = x => 1 - Math.pow(1 - clamp(x), 3);
const outBack = (x, k = 1.9) => { x = clamp(x) - 1; return 1 + (k + 1) * x ** 3 + k * x * x; };
const pop = (t, t0, d = 0.32) => t < t0 ? 0 : outBack((t - t0) / d);
const between = (t, a, b) => t >= a && t < b;
const sin = Math.sin, cos = Math.cos, PI = Math.PI, abs = Math.abs;
function rnd(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let z = s; z = Math.imul(z ^ (z >>> 15), z | 1); z ^= z + Math.imul(z ^ (z >>> 7), z | 61); return ((z ^ (z >>> 14)) >>> 0) / 4294967296; }; }
function mix(a, b, e) { const h = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)); const A = h(a), B = h(b); return '#' + A.map((v, i) => Math.round(lerp(v, B[i], clamp(e))).toString(16).padStart(2, '0')).join(''); }

// ---------- shapes (fill, stroke width; outline colour = ink)
const st = (sw, col = C.ink) => sw ? ` stroke="${col}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round"` : '';
const G = (tr, s, op = 1) => op <= 0 ? '' : `<g transform="${tr}"${op < 1 ? ` opacity="${op.toFixed(3)}"` : ''}>${s}</g>`;
const at = (x, y, s = 1, r = 0, sy = null) => `translate(${x.toFixed(2)} ${y.toFixed(2)}) rotate(${r.toFixed(2)}) scale(${s.toFixed(4)} ${(sy ?? s).toFixed(4)})`;
const P = (d, fill = 'none', sw = 0, col) => `<path d="${d}" fill="${fill}"${st(sw, col)}/>`;
const R = (x, y, w, h, r, fill, sw = 0, col) => `<rect x="${x}" y="${y}" width="${Math.max(0, w)}" height="${Math.max(0, h)}" rx="${r}" fill="${fill}"${st(sw, col)}/>`;
const E = (cx, cy, rx, ry, fill, sw = 0, col) => `<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${ry}" fill="${fill}"${st(sw, col)}/>`;
const L = (pts, col, w) => `<polyline points="${pts.map(p => p.map(v => v.toFixed(1)).join(',')).join(' ')}" fill="none" stroke="${col}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const limb = (pts, col, w, ow = 9) => L(pts, C.ink, w + 2 * ow) + L(pts, col, w);

// ---------- text
const _cv = document.createElement('canvas').getContext('2d');
const fam = { a: "'Anton'", j: "'Jakarta'" };
function tw(s, size, f = 'a', wt = 400, ls = 1) { _cv.font = `${f === 'a' ? 400 : wt} ${size}px ${fam[f]}`; const p = s.replace(/\*/g, ''); return _cv.measureText(p).width + ls * p.length; }
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
// *word* = highlight colour. y = baseline. o: size,f,wt,fill,hi,anchor,out (outline colour),ow,ls,op
function T(x, y, s, o = {}) {
  const { size = 60, f = 'a', wt = 700, fill = C.cream, hi = C.orange, anchor = 'start', out = null, ow = 14, ls = 1, op = 1, chk = true } = o;
  let h = false; const spans = s.split('*').map((p, i) => { const r = p ? `<tspan fill="${i % 2 ? hi : fill}">${esc(p)}</tspan>` : ''; return r; }).join('');
  return `<text class="${chk ? 'chk' : ''}" x="${x}" y="${y}" font-family=${fam[f].replace(/'/g, '"')} font-weight="${f === 'a' ? 400 : wt}" font-size="${size}" letter-spacing="${ls}" text-anchor="${anchor}"${op < 1 ? ` opacity="${op}"` : ''}${out ? ` stroke="${out}" stroke-width="${ow}" stroke-linejoin="round" paint-order="stroke"` : ''} xml:space="preserve">${spans}</text>`;
}
function fit(lines, size, maxW, f = 'a', wt = 400) { while (size > 30 && Math.max(...lines.map(l => tw(l, size, f, wt))) > maxW) size -= 2; return size; }
// block of Anton lines, returns {svg, bottom, size}; top = top of capital letters
function block(lines, top, o = {}) {
  const maxW = o.maxW ?? 860, x = o.x ?? (o.anchor === 'middle' ? 510 : 80), size = fit(lines, o.size ?? 120, maxW), lh = o.lh ?? 1.16;
  const cap = 0.865 * size; let y = top + cap, s = '';
  lines.forEach((l, i) => { s += T(x, y, l, { ...o, size }); if (i < lines.length - 1) y += size * lh; });
  return { svg: s, bottom: y, size };
}
function chip(cx, cy, s, o = {}) {
  const { size = 38, fill = C.ink, col = C.cream, padX = 30, h = size * 1.9, wt = 800, f = 'j', sw = 0, hi } = o, w = tw(s, size, f, wt, 0.5) + 2 * padX;
  return R(cx - w / 2, cy - h / 2, w, h, h / 2, fill, sw) + T(cx, cy + size * 0.355, s, { size, f, wt, fill: col, hi, anchor: 'middle', ls: 0.5 });
}
// speech bubble: lines of Jakarta text, tail pointing to (tx,ty)
function bubble(cx, bottom, lines, tx, ty, o = {}) {
  const { size = 50, fill = C.cream, col = C.ink, hi = C.primary, sw = 8, wt = 800 } = o, lh = size * 1.22;
  const w = Math.max(...lines.map(l => tw(l, size, 'j', wt, 0.3))) + 84, h = lines.length * lh + 50, x = cx - w / 2, y = bottom - h;
  const bx = clamp(tx, x + 60, x + w - 60);
  const tail = `M${bx - 30} ${bottom - 6} L${tx} ${ty} L${bx + 30} ${bottom - 6}`;
  return R(x, y, w, h, 34, fill, sw) + P(tail + 'Z', fill, sw) + R(bx - 36, bottom - 16, 72, 12, 0, fill) + lines.map((l, i) => T(cx, y + 25 + lh * (i + 0.77), l, { size, f: 'j', wt, fill: col, hi, anchor: 'middle', ls: 0.3 })).join('');
}
const shout = (x, y, s, o = {}) => T(x, y, s, { size: 110, anchor: 'middle', out: C.ink, ow: 26, ...o });

// ---------- brand
const ICON = 'icon.png';
const icon = (x, y, s) => `<image href="${ICON}" x="${x}" y="${y}" width="${s}" height="${s}"/>`;
function header(label, dark = true, right = 'Illustration') { // small, not an intro
  const c = dark ? C.cream : C.ink;
  return icon(80, 222, 54) + T(148, 258, label, { size: 27, f: 'j', wt: 800, fill: c, ls: 0.6 }) + T(940, 258, right, { size: 24, f: 'j', wt: 600, fill: c, anchor: 'end', op: 0.8, ls: 0 });
}
function rays(cx, cy, r, n, col, rot, op = 0.25) { let d = ''; for (let i = 0; i < n; i++) { const a = rot + i * 2 * PI / n, b = a + PI / n; d += `M${cx} ${cy}L${(cx + r * cos(a)).toFixed(1)} ${(cy + r * sin(a)).toFixed(1)}L${(cx + r * cos(b)).toFixed(1)} ${(cy + r * sin(b)).toFixed(1)}Z`; } return `<path d="${d}" fill="${col}" opacity="${op}"/>`; }
const magnifier = (x, y, s, col, w = 9) => `<circle cx="${x}" cy="${y}" r="${s}" fill="none" stroke="${col}" stroke-width="${w}"/>` + L([[x + s * .72, y + s * .72], [x + s * 1.5, y + s * 1.5]], col, w + 2);
// End card. lines = 1-3 Anton lines specific to the video. extra(t) = art behind the text (mascot…)
function endCard(t, t0, lines, extra = '', minY = 1100) {
  const q = t - t0; if (q < 0) return '';
  const r = 1500 * outCubic(q / 0.38), cx = 540, cy = 520;
  let s = `<clipPath id="ec"><circle cx="${cx}" cy="${cy}" r="${r.toFixed(1)}"/></clipPath><g clip-path="url(#ec)">`;
  s += R(0, 0, W, H, 0, C.bg) + rays(cx, 520, 1700, 14, C.pdark, q * 0.12, 0.42) + `<circle cx="${cx}" cy="520" r="330" fill="${C.sunset}" opacity="0.28"/>`;
  s += extra;
  const k = pop(q, 0.12, 0.4);
  s += G(at(cx, 520 + 6 * sin(q * 3), Math.max(0.001, k)), `<rect x="-154" y="-146" width="308" height="308" rx="70" fill="#000" opacity="0.35"/>` + icon(-150, -150, 300));
  const b = block(lines, 740, { size: 100, anchor: 'middle', x: 510, lh: 1.14 });
  s += G(at(0, 26 * (1 - smooth(prog(q, .25, .3)))), b.svg, prog(q, .25, .25));
  const y = Math.max(minY, b.bottom + 62), pw = 760, ph = 124, px = 510 - pw / 2, typed = 'eazy88'.slice(0, Math.floor(clamp((q - .75) / .7) * 6.001));
  const sk = pop(q, .45, .35);
  s += G(at(510, y + ph / 2, Math.max(.001, sk)), G(at(-510, -(y + ph / 2)), R(px, y, pw, ph, 62, C.cream, 0) + magnifier(px + 66, y + 54, 22, C.primary) + T(px + 126, y + 80, 'Search ', { size: 52, f: 'j', wt: 600, fill: '#6B6155', ls: 0 }) + T(px + 126 + tw('Search ', 52, 'j', 600, 0), y + 80, typed ? 'EAZY88'.slice(0, typed.length) : '', { size: 54, f: 'j', wt: 800, fill: C.ink, ls: 1 }) + (Math.floor(q * 2.4) % 2 ? '' : R(px + 132 + tw('Search ', 52, 'j', 600, 0) + tw('EAZY88'.slice(0, typed.length), 54, 'j', 800, 1), y + 34, 5, 58, 2, C.primary))));
  s += T(510, y + ph + 74, "on the App Store. *It's free.*", { size: 50, f: 'j', wt: 800, anchor: 'middle', ls: 0, op: prog(q, .7, .25), hi: C.greenL });
  return s + '</g>';
}
// burned-in subtitle: cues [[t0,t1,text]]
function captions(t, cues, y = 1300) {
  const c = cues.find(c => t >= c[0] && t < c[1]); if (!c) return '';
  const size = 44, max = 800, words = c[2].split(' '), lines = ['']; for (const w of words) { const n = (lines[lines.length - 1] + ' ' + w).trim(); if (tw(n, size, 'j', 700, 0) > max) lines.push(w); else lines[lines.length - 1] = n; }
  if (lines.length === 2) { let best = null; for (let i = 1; i < words.length; i++) { const a = words.slice(0, i).join(' '), b = words.slice(i).join(' '), m = Math.max(tw(a, size, 'j', 700, 0), tw(b, size, 'j', 700, 0)); if (!best || m < best[0]) best = [m, a, b]; } lines[0] = best[1]; lines[1] = best[2]; }
  const w = Math.max(...lines.map(l => tw(l, size, 'j', 700, 0))) + 60, h = lines.length * 58 + 30;
  return R(510 - w / 2, y - h / 2, w, h, 22, 'rgba(10,9,7,0.88)') + lines.map((l, i) => T(510, y - h / 2 + 15 + 58 * i + 44, l, { size, f: 'j', wt: 700, anchor: 'middle', ls: 0 })).join('');
}

// ---------- characters
function eyes(x, y, d, r, look = [0, 0], blink = 1, pr = .5) { return [-1, 1].map(s => G(at(x + s * d, y, 1, 0, Math.max(.08, blink)), E(0, 0, r, r, '#fff', 6) + E(look[0] * r * .42, look[1] * r * .42, r * pr, r * pr, C.ink) + E(look[0] * r * .42 - r * .15, look[1] * r * .42 - r * .18, r * .15, r * .15, '#fff'))).join(''); }
const blinkAt = (t, per = 2.7, off = 0) => { const p = ((t + off + per * .45) % per); return p < .12 ? abs(p / .06 - 1) : 1; };
// fuzzy closed outline
function fuzzy(rx, ry, n, amp, seed) { const r = rnd(seed); let d = ''; for (let i = 0; i < n; i++) { const a = i / n * 2 * PI, b = (i + .5) / n * 2 * PI, k = 1 + amp * (.6 + .8 * r()); d += `${i ? 'L' : 'M'}${(rx * cos(a)).toFixed(1)} ${(ry * sin(a)).toFixed(1)}L${(rx * k * cos(b)).toFixed(1)} ${(ry * k * sin(b)).toFixed(1)}`; } return d + 'Z'; }
const FZ1 = fuzzy(96, 78, 30, .1, 5), FZ2 = fuzzy(88, 104, 34, .09, 9);
// Kevin the huntsman (recurring character). o: t, run (0-1 leg speed), wave, look, mood: happy|scream|sleep|sad|cool, pack
function kevin(x, y, s, o = {}) {
  const { t = 0, run = 0, wave = 0, look = [0, 0], mood = 'happy', pack = true, rot = 0, blink = 1 } = o, col = '#8A5A3C', col2 = '#B98256', dk = '#5E3A26';
  const K = [[118, -128], [168, -74], [172, 0], [124, 62]], F = [[176, -196], [262, -36], [268, 92], [176, 176]];
  let legs = '';
  for (const sd of [-1, 1]) for (let i = 3; i >= 0; i--) {
    const ph = run * sin(t * 34 + i * 1.7 + (sd > 0 ? 1.6 : 0)), br = 4 * sin(t * 2.2 + i);
    let k = [K[i][0] + 10 * ph, K[i][1] + 14 * ph + br], f = [F[i][0] + 34 * ph, F[i][1] + 26 * ph];
    if (wave && sd > 0 && i === 0) { const a = -1.05 + .42 * sin(t * 13) * wave; k = [128, -118]; f = [128 + 128 * cos(a), -118 + 128 * sin(a)]; }
    const b = [52, -26 + i * 20], pts = [b, k, f].map(p => [sd * p[0], p[1]]);
    legs += L(pts, C.ink, 40) + L(pts, col, 24);
    const m1 = [lerp(pts[1][0], pts[2][0], .3), lerp(pts[1][1], pts[2][1], .3)], m2 = [lerp(pts[1][0], pts[2][0], .48), lerp(pts[1][1], pts[2][1], .48)], m3 = [lerp(pts[1][0], pts[2][0], .72), lerp(pts[1][1], pts[2][1], .72)], m4 = [lerp(pts[1][0], pts[2][0], .84), lerp(pts[1][1], pts[2][1], .84)];
    legs += `<path d="M${m1} L${m2} M${m3} L${m4}" stroke="${col2}" stroke-width="24" fill="none"/>`;
    for (let h = 1; h < 5; h++) { const e = h / 5, px = lerp(pts[1][0], pts[2][0], e), py = lerp(pts[1][1], pts[2][1], e), dx = pts[2][0] - pts[1][0], dy = pts[2][1] - pts[1][1], n = Math.hypot(dx, dy); legs += L([[px - dy / n * 19, py + dx / n * 19], [px - dy / n * 31, py + dx / n * 31]], C.ink, 6) + L([[px + dy / n * 19, py - dx / n * 19], [px + dy / n * 31, py - dx / n * 31]], C.ink, 6); }
  }
  let b = '';
  if (pack) b += R(-84, -152, 168, 170, 46, C.green, 9) + R(-52, -172, 104, 34, 16, C.greenD, 8) + R(-70, -190, 140, 44, 22, C.orange, 8);
  b += legs + G(at(0, 92), P(FZ2, col, 9) + E(0, 14, 46, 62, col2) + P('M-26 -14 L0 6 L26 -14 M-26 22 L0 42 L26 22', 'none', 9, dk));
  b += P(FZ1, col, 9);
  if (pack) b += L([[-70, -44], [-58, 44]], C.greenD, 16) + L([[70, -44], [58, 44]], C.greenD, 16);
  const ey = -16;
  if (mood === 'sleep') b += P('M-62 -16 Q-36 8 -10 -16 M10 -16 Q36 8 62 -16', 'none', 9);
  else if (mood === 'scream') b += eyes(0, ey - 6, 38, 38, look, 1, .28);
  else b += eyes(0, ey, 36, 34, look, blink, .58);
  if (mood !== 'sleep') for (const e of [[-78, -44, 9], [-52, -62, 8], [-20, -68, 7], [20, -68, 7], [52, -62, 8], [78, -44, 9]]) b += E(e[0], e[1], e[2], e[2], C.ink) + E(e[0] - 2, e[1] - 3, 2.4, 2.4, '#fff');
  if (mood === 'cool') b += R(-78, -44, 72, 46, 16, C.ink, 6) + R(6, -44, 72, 46, 16, C.ink, 6) + L([[-8, -28], [8, -28]], C.ink, 10) + L([[-64, -32], [-46, -32]], '#fff', 6) + L([[20, -32], [38, -32]], '#fff', 6);
  if (mood === 'scream') b += E(0, 48, 20, 24, C.ink) + E(0, 58, 12, 11, C.primary);
  else if (mood === 'sad') b += P('M-20 50 Q0 32 20 50', 'none', 8);
  else b += P('M-26 34 Q0 60 26 34', 'none', 8) + P('M-12 45 L-7 57 L-1 48 M12 45 L7 57 L1 48', '#fff', 4);
  if (mood === 'happy') b += E(-66, 30, 12, 8, C.orange) + E(66, 30, 12, 8, C.orange);
  return G(at(x, y, s, rot), b);
}
// The backpacker ("you"): head only, orange cap. mood: flat|happy|scream|sleep|worry|smug
function head(x, y, s, o = {}) {
  const { mood = 'flat', look = [0, 0], t = 0, rot = 0, cap = true, blink = 1, face = 1 } = o; let b = E(-74, 8, 14, 18, C.cream, 8) + E(74, 8, 14, 18, C.cream, 8) + E(0, 0, 76, 80, C.cream, 9);
  if (mood === 'sleep') b += P('M-46 4 Q-30 18 -14 4 M14 4 Q30 18 46 4', 'none', 8);
  else if (mood === 'scream') b += eyes(0, -6, 30, 22, look, 1, .32); else b += G(at(0, 0, 1, 0, blink > .5 ? 1 : 1), E(-28 + look[0] * 9, 0 + look[1] * 7, 9, 11 * Math.max(.15, blink), C.ink) + E(28 + look[0] * 9, 0 + look[1] * 7, 9, 11 * Math.max(.15, blink), C.ink));
  if (mood === 'flat') b += L([[-18, 38], [18, 38]], C.ink, 8);
  if (mood === 'happy') b += P('M-26 30 Q0 58 26 30', 'none', 8);
  if (mood === 'smug') b += P('M-14 40 Q10 46 24 30', 'none', 8);
  if (mood === 'worry') b += P('M-24 42 Q-12 32 0 42 T24 42', 'none', 8) + L([[-42, -22], [-18, -28]], C.ink, 7) + L([[42, -22], [18, -28]], C.ink, 7);
  if (mood === 'scream') b += E(0, 46, 22, 26, C.ink) + E(0, 56, 13, 12, C.primary);
  if (mood === 'sleep') b += E(0, 40, 8, 8, C.ink);
  if (cap) b += P('M-80 -26 Q-78 -96 0 -98 Q78 -96 80 -26 Q0 -44 -80 -26Z', C.primary, 9) + P(`M${-86 * face} -28 Q0 -58 ${86 * face} -28 L${134 * face} -20 Q${90 * face} -4 ${20 * face} -30Z`, C.pdark, 9) + E(0, -98, 9, 7, C.pdark, 6);
  return G(at(x, y, s, rot), b);
}
// The Aussie boss (recurring): hat, moustache, work shirt; bust. o: t, talk (0/1), mug, mood: flat|happy, look
function boss(x, y, s, o = {}) {
  const { t = 0, talk = 0, mug = false, look = [0, 0], blink = 1, sip = 0, flip = 1 } = o, m = talk ? abs(sin(t * 17)) : 0;
  let b = P('M-230 420 Q-236 190 -120 156 L120 156 Q236 190 230 420Z', C.sun, 10) + P('M-60 152 L0 236 L60 152', C.cream, 9) + L([[0, 240], [0, 420]], C.ink, 8) + E(0, 300, 8, 8, C.ink) + E(0, 370, 8, 8, C.ink);
  b += R(-40, 80, 80, 90, 20, C.cream, 9) + E(-104, 6, 18, 24, C.cream, 9) + E(104, 6, 18, 24, C.cream, 9) + R(-102, -96, 204, 212, 92, C.cream, 10);
  b += E(-38 + look[0] * 10, -6 + look[1] * 8, 10, 12 * Math.max(.12, blink), C.ink) + E(38 + look[0] * 10, -6 + look[1] * 8, 10, 12 * Math.max(.12, blink), C.ink) + L([[-58, -34], [-22, -30]], C.pdark, 11) + L([[58, -34], [22, -30]], C.pdark, 11) + E(0, 22, 15, 12, C.orange, 7);
  b += E(0, 78 + 6 * m, 24, 4 + 17 * m, C.ink);
  b += P('M0 38 Q-34 26 -66 52 Q-84 66 -92 50 Q-88 92 -44 84 Q-14 80 0 62 Q14 80 44 84 Q88 92 92 50 Q84 66 66 52 Q34 26 0 38Z', C.pdark, 8);
  b += P('M-96 -72 Q-92 -176 -40 -178 Q0 -160 40 -178 Q92 -176 96 -72Z', '#8A5A3C', 10) + P('M-96 -92 Q0 -72 96 -92 L96 -70 Q0 -50 -96 -70Z', C.ink) + P('M-188 -74 Q-120 -100 -96 -76 Q0 -48 96 -76 Q120 -100 188 -74 Q150 -30 0 -30 Q-150 -30 -188 -74Z', '#8A5A3C', 10);
  if (mug) { const mx = lerp(-165, -60, sip), my = lerp(250, 70, sip); b += limb([[-196, 330], [mx - 40, my + 60]], C.sun, 56, 10) + G(at(mx, my, 1, sip * 24), P('M44 -20 Q92 -20 84 22 Q78 52 40 44', 'none', 16) + R(-46, -46, 94, 104, 16, C.green, 9) + R(-46, -46, 94, 20, 10, C.greenD, 0)) + E(mx - 40, my + 34, 30, 28, C.cream, 9); }
  return G(`translate(${x} ${y}) scale(${s * flip} ${s})`, b);
}
// "You", bust with green tee and backpack straps
function you(x, y, s, o = {}) {
  return G(at(x, y, s), R(-128, 70, 60, 210, 26, C.orange, 9) + P('M-150 420 Q-156 150 -76 112 L76 112 Q156 150 150 420Z', C.green, 10) + R(-28, 70, 56, 60, 18, C.cream, 8) + L([[-74, 128], [-66, 330]], C.greenD, 20) + L([[74, 128], [66, 330]], C.greenD, 20) + head(0, 0, 1, o));
}
// rubber stamp slammed at t0
function stampMark(t, t0, x, y, s, col, o = {}) { if (t < t0) return ''; const q = clamp((t - t0) / .14), k = lerp(2.4, 1, q * q), size = o.size ?? 150, w = tw(s, size) + 70; return G(at(x, y, k * (1 + .03 * sin(clamp((t - t0 - .14) / .2) * PI)), o.rot ?? -8), R(-w / 2, -size * .68, w, size * 1.36, 18, C.cream, 12, col) + T(0, size * .43, s, { size, fill: col, anchor: 'middle' }), .25 + .75 * q); }
// "You" full body, side view, feet at (x, y). walk 0-1 ; rider = art drawn on the backpack
function youWalk(x, y, s, o = {}) {
  const { t = 0, walk = 0, mood = 'flat', look = [.4, 0], blink = 1, rider = '', arm = null } = o, a = walk * sin(t * 11), up = 8 * walk * abs(cos(t * 11)), pants = '#6B6155';
  const leg = (k, c) => { const fx = 62 * k, fy = -Math.max(0, -cos(t * 11) * k * 18) * walk; return limb([[0, -150], [14 + 34 * k, -80], [fx, -14 + fy]], c, 40, 9) + R(fx - 26, -30 + fy, 70, 32, 14, C.pdark, 8); };
  let b = leg(-a, mix(pants, C.ink, .3)) + G(at(0, -up), R(-128, -330, 92, 190, 34, C.orange, 9) + R(-132, -268, 60, 60, 16, C.primary, 8) + rider + P('M-62 -150 Q-72 -318 0 -324 Q72 -318 62 -150Z', C.green, 10)) + leg(a, pants);
  const h = arm ?? [44 + 50 * a, -190]; b += G(at(0, -up), limb([[6, -290], [30 + 20 * a, -236], h], C.green, 34, 9) + E(h[0], h[1], 24, 23, C.cream, 8) + head(12, -392, .94, { mood, look, blink, t }));
  return G(at(x, y, s), b);
}
// The orange van (recurring, same design as templates/tools/van_kit.py), facing right, wheels on (x, y).
// o: dist (px travelled, turns the wheels), win [rear, middle, front] art drawn inside each window (origin = window centre), surf, roof, dark
function van(x, y, s, o = {}) {
  const { dist = 0, win = ['', '', ''], surf = true, roof = '', rot = 0, lights = 0, id = 'v' } = o, WX = [[-254, 186], [-38, 186], [178, 182]];
  let b = '';
  if (surf) b += R(-197, -346, 20, 40, 4, C.ink) + R(158, -346, 20, 40, 4, C.ink) + R(-331, -386, 633, 44, 22, C.cream, 9) + R(-216, -369, 404, 10, 5, C.green);
  b += roof + R(-408, -318, 816, 262, 72, C.orange, 11) + `<clipPath id="${id}b"><rect x="-402" y="-312" width="804" height="250" rx="66"/></clipPath><g clip-path="url(#${id}b)">` + R(-410, -160, 820, 22, 0, C.cream) + R(-410, -84, 820, 30, 0, C.primary) + '</g>';
  WX.forEach(([wx, ww], i) => { b += R(wx, -284, ww, 108, 26, C.bg, 9) + `<clipPath id="${id}${i}"><rect x="${wx + 4}" y="-280" width="${ww - 8}" height="100" rx="22"/></clipPath><g clip-path="url(#${id}${i})">${G(at(wx + ww / 2, -230), win[i])}${L([[wx + 26, -196], [wx + 70, -268]], 'rgba(255,255,255,.13)', 16)}</g>` + R(wx, -284, ww, 108, 26, 'none', 9); });
  b += L([[-60, -132], [-60, -66]], C.primary, 7) + R(-104, -126, 34, 11, 5, C.ink) + E(378, -112, 20, 22, lights ? '#FFF6D8' : C.sun, 8) + R(-420, -104, 22, 40, 8, C.primary, 7);
  for (const cx of [-221, 221]) b += P(`M${cx - 88} -58 A88 88 0 0 1 ${cx + 88} -58Z`, C.ink) + G(at(cx, -72, 1, dist / 72 * 180 / PI), E(0, 0, 72, 72, C.ink) + E(0, 0, 28, 28, C.cream) + [0, 1, 2, 3].map(i => E(17 * cos(i * PI / 2), 17 * sin(i * PI / 2), 4, 4, C.ink)).join('') + R(-5, -66, 10, 18, 4, '#6B6155') + R(-5, 48, 10, 18, 4, '#6B6155'));
  return G(at(x, y, s, rot), b);
}
// Outback road. x = distance travelled, gy = top of the road
function outback(t, x, gy, o = {}) {
  const { sx = 800, sy = 820, id = 'ob' } = o, m = (v, p) => ((v % p) + p) % p; let s = `<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.sunset}"/><stop offset=".62" stop-color="${C.sun}"/></linearGradient></defs>` + R(0, 0, W, gy + 20, 0, `url(#${id})`);
  s += E(sx, sy, 130, 130, C.cream) + rays(sx, sy, 1500, 14, C.cream, t * .06, .14);
  for (const [k, h, y, c] of [[.08, 90, gy - 150, '#D98B57'], [.2, 60, gy - 80, '#C96A3B']]) { let d = `M-10 ${gy + 10}`; for (let i = 0; i <= 24; i++) { const X = i * 46 - 10, w = (X + x * k) / 170; d += ` L${X} ${(y - h * (.5 + .5 * sin(w) * cos(w * .37 + 1))).toFixed(1)}`; } s += P(d + ` L1100 ${gy + 10}Z`, c); }
  s += R(0, gy - 46, W, 60, 0, '#B9582C'); const r = rnd(4);
  for (let i = 0; i < 9; i++) { const X = m(i * 190 + 60 * r() - x * .5, 1500) - 200, k = .7 + .5 * r(); s += G(at(X, gy - 6, k), E(-40, -22, 46, 34, C.greenD, 8) + E(34, -20, 42, 32, C.greenD, 8) + E(0, -44, 50, 42, C.green, 8)); }
  s += R(0, gy, W, 230, 0, '#4A443C') + R(0, gy, W, 11, 0, C.ink) + R(0, gy + 222, W, 11, 0, C.ink); for (let i = 0; i < 6; i++) s += R(m(i * 250 - x, 1500) - 220, gy + 108, 130, 15, 6, C.sun);
  s += R(0, gy + 232, W, H - gy, 0, '#C96A3B'); for (let i = 0; i < 26; i++) { const row = i % 5, X = m(i * 331 + (i * i * 97) % 700 - x * (1.1 + .12 * row), 1640) - 280, Y = gy + 290 + row * 84 + (i * 53) % 40; s += i % 3 ? L([[X, Y], [X + 60 + 12 * row, Y]], '#A8532A', 9 + row) : G(at(X, Y, .7 + .16 * row), P('M-44 0 Q-40 -44 -18 -8 Q-10 -66 4 -10 Q20 -56 26 -6 Q42 -30 46 0Z', C.yellow, 8)); }
  return s;
}
// Dorm mates: the same head as "you" with hair instead of the cap. style: bob | curly | bun | beard | short
function pal(x, y, s, o = {}) {
  const { hair = '#5E3A26', style = 'short', rot = 0 } = o; let back = '', f = '';
  if (style === 'bob') { back = P('M-92 70 Q-120 -110 0 -112 Q120 -110 92 70 Q70 84 56 60 L-56 60 Q-70 84 -92 70Z', hair, 9); f = P('M-80 -14 Q-86 -96 0 -98 Q86 -96 80 -14 Q40 -26 24 -62 Q-20 -22 -80 -14Z', hair, 9); }
  if (style === 'curly') f = [[-72, -30, 30], [-56, -70, 34], [-16, -92, 36], [30, -88, 36], [66, -58, 32], [80, -20, 26]].map(c => E(c[0], c[1], c[2], c[2], hair, 8)).join('') + P('M-66 -34 Q-40 -84 0 -84 Q44 -82 68 -30 Q20 -56 -66 -34Z', hair);
  if (style === 'bun') { back = E(0, -120, 40, 36, hair, 9); f = P('M-80 -10 Q-88 -98 0 -100 Q88 -98 80 -10 Q60 -58 0 -60 Q-60 -58 -80 -10Z', hair, 9); }
  if (style === 'short' || style === 'beard') f = P('M-82 -6 Q-96 -94 0 -100 Q96 -94 82 -6 Q64 -46 18 -42 Q-34 -34 -82 -6Z', hair, 9);
  if (style === 'beard') f += P('M-78 14 Q-80 96 0 100 Q80 96 78 14 Q56 26 30 22 Q0 12 -30 22 Q-56 26 -78 14Z M-22 44 Q0 56 22 44 Q0 36 -22 44Z', hair, 8);
  return G(at(x, y, s, rot), back + head(0, 0, 1, { ...o, rot: 0, cap: false }) + f);
}
