// Aussie slang test: can you get 5/5?
const T0 = 2.2, RD = 3.05, TQ = T0 + 5 * RD, T_CTA = TQ + 1.55, DUR = T_CTA + 4.4;
const RND = [
  { w: ['SANGER'], q: 'Grab me a *sanger,* mate.', a: 'A SANDWICH', bg: C.teal, d: sanger },
  { w: ['STUBBY'], q: 'Two *stubbies,* thanks.', a: 'A SMALL BEER BOTTLE', bg: C.primary, d: stubby },
  { w: ['DUNNY'], q: "Where's the *dunny?*", a: 'THE TOILET', bg: C.greenD, d: dunny },
  { w: ['CHOOK'], q: 'Go feed the *chooks.*', a: 'A CHICKEN', bg: C.sunset, d: chook },
  { w: ['BUDGIE SMUGGLERS'], q: 'Nice *budgie smugglers!*', a: 'VERY TIGHT SWIM BRIEFS', bg: C.teal, d: budgies },
];
function sanger(t) {
  const b = '#E9B872', cr = '#B9773A';
  return P('M-210 92 L210 92 Q230 92 230 112 Q230 150 190 152 L-190 152 Q-230 150 -230 112 Q-230 92 -210 92Z', b, 10)
    + P('M-226 70 Q-196 112 -160 78 T-90 80 T-20 80 T50 80 T120 80 T226 72 L220 44 L-220 44Z', C.leaf, 9)
    + R(-206, 18, 412, 34, 14, C.primary, 9) + P('M-214 -14 L214 -14 L150 22 L90 -8 L10 26 L-70 -8 L-140 24Z', C.yellow, 9)
    + P('M-230 -20 Q-236 -150 -120 -152 Q0 -190 120 -152 Q236 -150 230 -20 Q0 0 -230 -20Z', b, 10) + P('M-200 -70 Q-190 -122 -116 -124', 'none', 12, '#F7D9A4')
    + [[-90, -90], [0, -116], [84, -84], [30, -62], [-34, -58]].map(p => G(at(p[0], p[1], 1, 30), E(0, 0, 11, 6, cr))).join('');
}
function stubby(t) {
  return P('M-44 -196 L44 -196 L44 -120 Q50 -84 78 -58 Q92 -42 92 -10 L92 170 Q92 192 70 192 L-70 192 Q-92 192 -92 170 L-92 -10 Q-92 -42 -78 -58 Q-50 -84 -44 -120Z', '#8A4B22', 10)
    + P('M-66 -26 L-66 150', 'none', 14, '#C07A45') + R(-92, 6, 184, 116, 0, C.cream, 9) + R(-92, 6, 184, 24, 0, C.green, 7) + T(0, 96, 'BEER', { size: 62, fill: C.ink, anchor: 'middle', chk: false })
    + R(-54, -226, 108, 40, 10, C.yellow, 9) + [0, 1, 2].map(i => { const p = (t * .7 + i / 3) % 1; return E(110 + 22 * i, 150 - 210 * p, 9 + i * 2, 9 + i * 2, C.cream, 6); }).join('')
    + L([[150, 192], [220, 192]], C.ink, 8) + L([[-220, 192], [-120, 192]], C.ink, 8);
}
function dunny(t) {
  const o = .5 + .5 * sin(t * 2.4);
  return R(-128, -110, 256, 300, 6, '#C98A52', 10) + [-76, -26, 24, 74].map(x => L([[x, -104], [x, 184]], '#8A5A3C', 6)).join('')
    + R(-80, -56, 160, 246, 4, C.ink, 9) + R(-40, 96, 80, 92, 12, '#fff', 8) + E(0, 96, 52, 16, '#fff', 8)
    + P(`M-80 -56 L${lerp(74, -20, o)} ${lerp(-56, -84, o)} L${lerp(74, -20, o)} ${lerp(190, 214, o)} L-80 190Z`, '#E0A66B', 9) + G(at(lerp(0, -50, o), 0, 1, 0), P('M14 -34 A28 28 0 1 0 14 14 A22 22 0 1 1 14 -34Z', C.ink))
    + P('M-164 -104 L0 -196 L164 -104 L150 -84 L0 -164 L-150 -84Z', '#9A9184', 10) + L([[-210, 192], [210, 192]], C.ink, 9)
    + [0, 1, 2].map(i => { const a = t * 5 + i * 2.1; return E(150 + 38 * cos(a), -30 + 26 * sin(a * 1.4) + i * 24, 7, 6, C.ink); }).join('');
}
function chook(t) {
  const p = abs(sin(t * 5)), h = 34 * p;
  return L([[-30, 130], [-30, 192], [-56, 192]], C.primary, 13) + L([[40, 130], [40, 192], [14, 192]], C.primary, 13)
    + P('M-150 30 Q-150 -40 -90 -44 Q0 -30 60 -60 L150 -150 Q176 -80 156 -30 Q150 140 10 142 Q-140 140 -150 30Z', '#fff', 10) + P('M-10 20 Q60 -20 104 30 Q70 90 0 74Z', C.n3, 9)
    + G(at(-104, -60 + h, 1, -10 * p), P('M-30 -84 Q-46 -128 -18 -116 Q-8 -146 12 -116 Q40 -128 28 -84Z', C.primary, 9) + E(0, -36, 62, 60, '#fff', 10) + P('M-54 -44 L-108 -26 L-54 -10Z', C.yellow, 9) + E(-46, 22, 13, 20, C.primary, 7) + E(-18, -46, 9, 10, C.ink))
    + [0, 1, 2, 3].map(i => E(-230 + i * 34, 186 - (i % 2) * 5, 6, 4, C.yellow, 4)).join('') + L([[-250, 197], [220, 197]], C.ink, 8);
}
function budgies(t) {
  const sw = 5 * sin(t * 2.6);
  return G('translate(0 34) scale(1.14)', L([[-260, -112], [0, -96], [260, -112]], C.ink, 9)
    + G(`translate(0 -100) rotate(${sw.toFixed(2)})`, P('M-166 0 L166 0 L150 66 Q70 84 30 176 L-30 176 Q-70 84 -150 66Z', C.green, 10) + P('M-164 14 L164 14', 'none', 12, C.yellow) + P('M-60 60 Q0 120 60 60', 'none', 8, C.greenD)
      + R(-140, -34, 26, 66, 8, C.sun, 8) + R(114, -34, 26, 66, 8, C.sun, 8))
    + G(at(30, -152 + 3 * sin(t * 6), 1, 6 * sin(t * 3)), P('M-24 40 L-8 92 L10 40Z', C.greenD, 8) + E(0, 0, 38, 48, C.leaf, 9) + E(0, -36, 30, 28, C.yellow, 9) + E(-9, -40, 5, 6, C.ink) + E(13, -40, 5, 6, C.ink) + P('M-6 -30 L8 -30 L1 -14Z', C.sunset, 6) + P('M-30 -6 Q-10 20 -26 40', 'none', 7)));
}
function dots(k, rev) { let s = ''; for (let i = 0; i < 5; i++) { const on = i < k || (i === k && rev); s += E(362 + i * 74, 326, 22, 22, on ? C.cream : 'none', 8, C.cream) + T(362 + i * 74, 337, String(i + 1), { size: 30, f: 'j', wt: 800, fill: on ? C.ink : C.cream, anchor: 'middle', ls: 0 }); } return s; }
function guy(t, q, talk, y = 1660) { return bubble(510, 1368, [q], 560, 1420, { size: 48 }) + boss(560, y, 1.16, { t, talk, blink: blinkAt(t, 2.3), look: [-.3, -.6] }); }
function ring(cx, cy, r, p, n) { const a = -PI / 2 + 2 * PI * p, x = cx + r * cos(a), y = cy + r * sin(a); return E(cx, cy, r, r, C.ink, 0) + (p < .999 ? `<path d="M${cx} ${cy - r} A${r} ${r} 0 ${p > .5 ? 0 : 1} 0 ${x.toFixed(1)} ${y.toFixed(1)}" transform="scale(-1 1) translate(${-2 * cx} 0)" fill="none" stroke="${C.orange}" stroke-width="16" stroke-linecap="round"/>` : '') + T(cx, cy + r * .43, n, { size: r * 1.2, anchor: 'middle' }); }
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, ["0/5? NO WORRIES.", "JUST DON'T LOSE COUNT", 'OF YOUR *WORK DAYS.*']);
  let s = '';
  if (t < T0) {
    s += R(0, 0, W, H, 0, C.sunset) + rays(540, 1080, 1700, 14, C.sun, t * .18, .3) + header('EAZY88 · BACKPACKER LIFE', false);
    s += block(['AUSSIE SLANG TEST:'], 330, { size: 138, fill: C.ink }).svg + block(['CAN YOU GET 5/5?'], 500, { size: 150, fill: C.cream, out: C.ink, ow: 22 }).svg;
    for (let i = 0; i < 5; i++) { const k = i - 2, out = i === 4 ? smooth(prog(t, 1.75, .4)) : 0; s += G(at(520 + k * 118 * (1 + .05 * sin(t * 3)), 1010 + k * k * 18 - 700 * out + 10 * sin(t * 4 + i), 1, k * 9 + 3 * sin(t * 3 + i)), R(-135, -180, 270, 360, 30, C.cream, 10) + T(0, 78, '?', { size: 230, fill: [C.teal, C.primary, C.greenD, C.sunset, C.teal][i], anchor: 'middle', chk: false })); }
    s += boss(560, 1660, 1.16, { t, talk: t > .3 && t < 1.7 ? 1 : 0, blink: blinkAt(t, 1.7), look: [0, -.6] });
    return s;
  }
  if (t < TQ) {
    const k = Math.floor((t - T0) / RD), r = RND[k], q = t - T0 - k * RD, rev = q >= 1.95, prev = k ? RND[k - 1].bg : C.sunset;
    s += R(0, 0, W, H, 0, prev) + `<circle cx="540" cy="880" r="${(1700 * outCubic(q / .3)).toFixed(0)}" fill="${r.bg}"/>` + rays(540, 880, 1700, 14, C.cream, t * .12, .07);
    s += header('EAZY88 · AUSSIE SLANG TEST') + dots(k, rev);
    const sz = fit(r.w, 205, 840); s += G(at(510, 590 + (sz < 180 ? -24 : 0), pop(q, .02, .3)), T(0, 0, r.w[0], { size: sz, anchor: 'middle', out: C.ink, ow: 26 }));
    if (rev) s += [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map(i => { const a = i * PI / 5 + .15, d = 330 + 170 * outCubic((q - 2.05) / .4); return G('', L([[510 + d * cos(a), 890 + d * .8 * sin(a)], [510 + (d + 50) * cos(a), 890 + (d + 50) * .8 * sin(a)]], C.sun, 14), q < 2.05 ? 0 : 1 - prog(q, 2.3, .25)); }).join('') + G(at(510, 590 + (sz < 180 ? -24 : 0)), T(0, 0, r.w[0], { size: sz, anchor: 'middle', out: C.ink, ow: 26 }));
    // flip card
    const f = q < 1.95 ? 1 : abs(cos(clamp((q - 1.95) / .26) * PI)), face = q >= 2.08, wob = q < 1.95 ? 2.5 * sin(t * 7) * smooth(prog(q, .4, .4)) : 0;
    let c = R(-330, -270, 660, 540, 44, C.cream, 12);
    if (!face) c += T(-90, 118, '?', { size: 330, fill: r.bg, anchor: 'middle', chk: false }) + G('', ring(150, 0, 92, clamp(q / 1.95), q < .98 ? '2' : '1'));
    else c += G(at(0, -58 + 8 * sin(q * 8), .98 * pop(q, 2.08, .25)), r.d(t)) + T(0, 236, r.a, { size: fit([r.a], 96, 600), fill: C.ink, anchor: 'middle' });
    s += `<g transform="translate(510 ${890}) rotate(${wob.toFixed(2)}) scale(${(Math.max(.02, f) * Math.min(1, pop(q, .08, .3) || .001)).toFixed(3)} ${Math.min(1.05, pop(q, .08, .3) || .001).toFixed(3)})">${c}</g>`;
    s += guy(t, r.q, between(q, .15, 1.3) ? 1 : 0);
  } else {
    const q = t - TQ;
    s += R(0, 0, W, H, 0, C.primary) + rays(540, 900, 1700, 14, C.sun, t * .18, .22) + header('EAZY88 · AUSSIE SLANG TEST');
    s += G(at(0, 0), block(['HOW MANY', 'DID YOU GET?'], 330, { size: 170, out: C.ink, ow: 24 }).svg);
    RND.forEach((r, i) => { const x = [250, 540, 830, 390, 690][i], y = [890, 890, 890, 1180, 1180][i]; s += G(at(x - 30, y, .5 * pop(q, .05 + i * .08, .25), 4 * sin(t * 4 + i)), R(-250, -250, 500, 480, 44, C.cream, 16) + G(at(0, 0, .95), r.d(t))); });
    s += boss(560, 1690, 1.1, { t, blink: blinkAt(t, 1.3), look: [0, -.6] });
  }
  return s + endCard(t, T_CTA, ["0/5? NO WORRIES.", "JUST DON'T LOSE COUNT", 'OF YOUR *WORK DAYS.*']);
}
