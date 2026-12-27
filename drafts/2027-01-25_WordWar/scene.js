// Say this in the wrong state: regional words on a map of Australia (outlines: Natural Earth, public domain)
const AU = {"WA": "M337 367L337 502L302 516L272 516L236 534L221 555L143 556L135 566L101 582L72 581L40 563L40 545L48 548L55 538L55 502L42 475L37 441L23 416L20 399L2 371L5 368L10 380L16 378L7 357L13 370L16 367L19 374L24 373L24 363L7 329L14 305L15 279L22 267L22 283L26 281L34 267L76 239L91 241L127 224L138 225L168 214L196 179L194 156L209 139L222 165L223 153L228 155L229 150L220 140L223 134L248 138L240 136L245 125L242 128L239 123L240 116L246 111L254 115L249 109L253 105L260 108L256 98L266 87L266 94L274 93L275 80L286 85L293 75L305 82L320 99L317 113L326 100L337 102Z", "NT": "M337 367L337 102L342 109L343 102L351 108L351 101L355 101L345 90L355 71L364 64L362 56L372 44L377 47L386 35L389 40L416 36L415 25L397 16L406 14L415 22L421 19L426 26L469 39L484 29L479 38L486 38L487 43L491 44L495 32L506 42L497 52L495 62L484 64L483 85L473 99L492 118L528 142L528 367Z", "SA": "M337 502L337 367L592 367L591 654L579 650L566 634L565 613L549 595L555 595L555 590L532 595L539 581L530 561L522 584L504 586L507 579L515 579L526 537L523 523L512 548L495 558L483 573L485 580L478 579L467 571L474 571L469 556L459 539L450 537L445 527L448 522L436 514L405 510L383 497Z", "QLD": "M528 367L528 142L550 150L555 160L571 169L588 162L605 106L602 76L605 56L611 51L606 42L612 35L616 8L623 3L629 12L631 29L638 32L650 89L655 92L665 86L683 103L686 138L696 150L700 167L698 183L708 202L719 206L756 231L759 235L755 238L771 261L776 282L782 284L783 275L794 285L796 280L800 306L835 338L850 366L849 395L857 418L849 423L835 420L824 427L826 435L812 441L803 431L786 427L772 428L761 438L592 438L592 367Z", "TAS": "M747 750L745 747L741 754L740 775L736 776L736 769L731 768L729 772L725 766L724 776L719 775L716 786L699 784L702 779L695 778L689 770L681 753L686 759L688 756L672 733L671 716L704 727L741 718L746 722Z", "VIC": "M591 654L591 557L616 561L625 575L629 571L641 576L643 585L670 607L686 601L702 606L739 605L745 624L781 641L772 647L738 651L716 668L702 670L708 672L706 679L685 665L687 658L676 664L671 660L679 654L674 650L646 672L623 661L601 661Z", "NSW": "M592 558L592 438L761 438L772 428L786 427L803 431L812 441L826 435L824 427L835 420L849 423L857 418L859 435L845 496L835 520L810 547L797 582L787 601L781 640L743 623L739 605L702 606L686 601L672 608L643 585L641 576L629 571L625 575L616 561Z"};
const T_SWIM = 2.4, T_POT = 7.0, T_MELB = 11.6, T_CTA = 14.2, DUR = 18.4;
const CTA = ['NEW STATE, NEW WORDS.', '*SAME APP FOR YOUR DAYS.*'];
const ORDER = ['WA', 'NT', 'SA', 'QLD', 'NSW', 'VIC', 'TAS'], MID = { WA: [170, 340], NT: [430, 210], SA: [450, 470], QLD: [680, 280], NSW: [720, 530], VIC: [670, 625], TAS: [710, 750] };
const NEUTRAL = '#E9DCC6';
// map: fill per state, optional pop (scale from the state's centre)
function map(x, y, z, cols, t, wob = 0) {
  const one = (k, i) => { const [a, b] = MID[k], c = cols[k] || [NEUTRAL, 0], p = c[1] ? 1 + .10 * Math.exp(-(t - c[1]) * 6) * cos((t - c[1]) * 16) : 1, r = wob * 2.2 * sin(t * 15 + i * 1.9); return `<g transform="translate(${a} ${b}) rotate(${r.toFixed(2)}) scale(${p.toFixed(3)}) translate(${-a} ${-b})">${P(AU[k], c[0], 9)}</g>`; };
  return G(at(x, y, z), G('translate(12 16)', ORDER.map(k => P(AU[k], 'rgba(20,17,13,.35)')).join('')) + ORDER.map(one).join(''));
}
const lab = (t, t0, x, y, s, o = {}) => t < t0 ? '' : G(at(x, y, pop(t, t0, .22), o.r ?? 0), chip(0, 0, s, { size: o.size ?? 62, f: 'a', fill: o.fill ?? C.cream, col: C.ink, sw: 9, padX: 26, h: (o.size ?? 62) * 1.6 }));
// swimsuit on a line, potato slice, sea scallop
const suit = t => G(at(0, 0, 1, 4 * sin(t * 4)), P('M-70 -120 Q-62 -40 -84 0 Q-98 60 -86 96 Q-60 96 -30 140 L30 140 Q60 96 86 96 Q98 60 84 0 Q62 -40 70 -120 L42 -120 Q38 -58 0 -56 Q-38 -58 -42 -120Z', C.primary, 11) + P('M-86 14 Q0 44 86 14 L90 50 Q0 82 -91 50Z', C.cream, 0) + P('M-70 -120 Q-62 -40 -84 0 Q-98 60 -86 96 Q-60 96 -30 140 L30 140 Q60 96 86 96 Q98 60 84 0 Q62 -40 70 -120 L42 -120 Q38 -58 0 -56 Q-38 -58 -42 -120Z', 'none', 11));
const FZP = fuzzy(130, 92, 26, .06, 21);
const potato = t => G(at(0, 0, 1, 3 * sin(t * 3)), P(FZP, '#E0A03A', 11) + P(fuzzy(98, 64, 22, .05, 4), C.yellow, 0) + [[-50, -20], [30, -34], [56, 18], [-10, 26], [-66, 22]].map(p => E(p[0], p[1], 9, 6, '#C98A2C')).join('') + [-60, 0, 60].map((k, i) => { const p = (t * .9 + i / 3) % 1; return G('', P(`M${k} ${-100 - 60 * p} q16 -20 0 -40 q-16 -20 0 -40`, 'none', 9, '#fff'), .8 * (1 - p)); }).join(''));
const shell = s => G(at(0, 0, s), P('M-34 96 L-60 126 L60 126 L34 96Z', C.orange, 10) + P('M0 110 Q-150 60 -138 -30 Q-120 -120 0 -124 Q120 -120 138 -30 Q150 60 0 110Z', C.orange, 11) + [-86, -46, 0, 46, 86].map(k => L([[k * .16, 96], [k, -92 + abs(k) * .34]], C.pdark, 9)).join(''));
const O = { size: 190, out: C.ink, ow: 26, hi: C.yellow, lh: 1.09 };
const aussie = (x, y, s, o, hat) => pal(x, y, s, { ...o }) + G(at(x, y, s, o.rot ?? 0), hat);
const akubra = P('M-78 -58 Q-74 -150 -32 -150 Q0 -134 32 -150 Q74 -150 78 -58Z', '#8A5A3C', 9) + P('M-150 -56 Q-96 -80 -78 -60 Q0 -36 78 -60 Q96 -80 150 -56 Q118 -22 0 -22 Q-118 -22 -150 -56Z', '#8A5A3C', 9);
function counter(t) { // fish and chip shop
  let s = R(0, 0, W, 1920, 0, C.tealL) + rays(510, 800, 1700, 16, C.cream, t * .08, .16);
  for (let i = 0; i < 9; i++) s += P(`M${i * 130 - 40} 640 h130 v70 a65 50 0 0 1 -130 0Z`, i % 2 ? C.cream : C.primary, 9);
  s += R(-20, 620, W + 40, 34, 0, C.ink);
  return s;
}
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA);
  let s;
  if (t < T_SWIM) { // the states argue, you hold the wrong word
    const c = { WA: [C.sun, 0], NT: [C.orange, 0], SA: [C.greenL, 0], QLD: [C.yellow, 0], NSW: [C.tealL, 0], VIC: [C.leaf, 0], TAS: [C.sunset, 0] };
    s = R(0, 0, W, H, 0, C.primary) + rays(510, 1000, 1800, 16, C.sun, t * .15, .22) + map(110, 720, .94, c, t, 1);
    const f = (k, dx, dy, st, hr, m) => G(at(110 + MID[k][0] * .94 + dx, 720 + MID[k][1] * .94 + dy + 7 * abs(sin(t * 9 + dx)), 1), pal(0, 0, .58, { style: st, hair: hr, mood: m, look: [sin(t * 7 + dy), .1], t }));
    s += f('WA', 20, 20, 'beard', '#A0431C', 'scream') + f('QLD', 10, 10, 'curly', '#5E3A26', 'scream') + f('SA', 0, 10, 'bob', C.ink, 'worry') + f('NSW', 20, 20, 'short', '#5E3A26', 'scream');
    s += [['TOGS!', 800, 860, 7], ['BATHERS!', 270, 895, -6], ['COSSIE!', 830, 1112, -5]].map((a, i) => G(at(a[1], a[2], (1 + .05 * sin(t * 12 + i * 2)) * (t < .1 + i * .28 ? 1 : 1), a[3]), chip(0, 0, a[0], { size: 60, f: 'a', fill: C.cream, col: C.ink, sw: 9, padX: 24 }))).join('');
    s += you(300, 1690, 1.15, { mood: 'worry', look: [.5, -.9], blink: blinkAt(t, 2), t });
    s += header('EAZY88 · AUSSIE WORDS') + block(['SAY THIS IN THE', '*WRONG STATE* AND', "YOU'LL START A FIGHT."], 300, { ...O, size: 150, ow: 24 }).svg;
  } else if (t < T_MELB) {
    const pot = t >= T_POT, a = pot ? T_POT : T_SWIM, q = t - a;
    const steps = pot ? [[.9, ['QLD', 'NSW'], C.yellow], [2.0, ['VIC'], C.greenL], [2.9, ['SA'], C.orange]] : [[.9, ['QLD'], C.yellow], [1.8, ['NSW'], C.greenL], [2.7, ['VIC', 'SA', 'WA'], C.orange]], c = {};
    for (const [d, ks, col] of steps) if (q >= d) ks.forEach(k => c[k] = [col, a + d]);
    s = R(0, 0, W, H, 0, pot ? C.greenD : C.teal) + rays(510, 1000, 1800, 16, C.cream, t * .1, .08);
    s += map(100, 720, .96, c, t);
    s += header('EAZY88 · AUSSIE WORDS') + block(pot ? ['ORDER THIS.'] : ['PACK THIS.'], 304, { ...O, size: 190, maxW: 490 }).svg + T(80, 560, 'WHAT IS IT CALLED?', { size: 66 });
    s += G(at(790, 478, pop(t, a + .05, .3) * (pot ? 1.0 : 1.05), pot ? 0 : -4), E(0, 0, 178, 178, C.cream, 12) + G(at(0, 0, pot ? 1 : 1), (pot ? potato : suit)(t)));
    if (pot) s += lab(t, a + .9, 750, 1010, '“SCALLOP”', { r: -4, size: 72 }) + lab(t, a + 2.0, 715, 1336, '“POTATO CAKE”', { r: 3, size: 60 }) + lab(t, a + 2.9, 486, 1176, '“FRITTER”', { r: -5, size: 72 });
    else s += lab(t, a + .9, 752, 980, '“TOGS”', { r: 4, size: 80 }) + lab(t, a + 1.8, 745, 1144, '“COSSIE”', { r: -3, size: 66 }) + lab(t, a + 2.05, 765, 1232, 'OR “SWIMMERS”', { r: -2, size: 48, fill: C.greenL }) + lab(t, a + 2.7, 290, 1130, '“BATHERS”', { r: -5, size: 78 }) + lab(t, a + 2.85, 690, 1326, '“BATHERS”', { r: 3, size: 54 });
    s += you(300, 1720, 1.15, { mood: q > (pot ? 2.9 : 2.7) ? 'worry' : 'happy', look: [q > .9 && q < 2.7 ? .8 : 0, -1], blink: blinkAt(t, 2.2), t }) + G(at(760, 1735 + 5 * sin(t * 2.4)), kevin(0, 0, .8, { t, look: [-.1, -1], mood: q > 2.7 ? 'scream' : 'happy', blink: blinkAt(t, 1.9) }));
  } else { // Melbourne: you asked for a scallop and got one
    const q = t - T_MELB, plate = outCubic(clamp((q - .75) / .3)), got = q > 1.0;
    s = counter(t) + G(at(330, 1090, 1.12), boss(0, 0, 1, { t, talk: between(q, 1.0, 1.7) ? 1 : 0, look: got ? [.5, .4] : [.7, .1], blink: blinkAt(t, 1.7) }));
    s += R(-20, 1440, W + 40, 520, 0, '#C98A52', 12) + R(-20, 1412, W + 40, 60, 0, '#8A5A3C', 12) + you(800, 1560, 1.12, { mood: got ? 'scream' : 'happy', look: got ? [-.6, .8] : [-.6, -.3], t, blink: blinkAt(t, 2.1) });
    s += G(at(lerp(330, 480, plate), 1390, q > .7 ? 1 : 0), E(0, 40, 190, 34, C.cream, 10) + G(at(0, -58, 1), shell(.92)));
    if (!got) s += bubble(690, 1350, ['“One scallop,', 'please!”'], 780, 1430, { size: 62 });
    s += header('EAZY88 · AUSSIE WORDS', false) + (got ? block(['ORDER *WISELY.*'], 304, { ...O, size: 220 }).svg : block(['MEANWHILE,', 'IN MELBOURNE…'], 300, { ...O, size: 150 }).svg);
  }
  return s + endCard(t, T_CTA, CTA);
}
