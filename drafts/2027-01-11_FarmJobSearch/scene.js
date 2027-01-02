// How to find farm jobs on Workforce Australia (replaces the closed phone line video). Steps: official help page "How to search and apply for jobs".
// The browser is an original, simplified drawing, not a copy of the site. Map outlines: Natural Earth (public domain).
const A = k => VO[k][0], B = k => VO[k][1];
const T_CTA = A('p08') - .1, DUR = Math.round((VO_END + 1.9) * 30) / 30;
const CTA = ['SAVE THIS FOR YOUR', '*NEXT FARM JOB.*'], O = { size: 200, out: C.ink, ow: 26, hi: C.yellow, lh: 1.09 }, H0 = 'EAZY88 · FARM WORK', NOTE = 'Illustration, not the real site';
const AU = {"WA": "M337 367L337 502L302 516L272 516L236 534L221 555L143 556L135 566L101 582L72 581L40 563L40 545L48 548L55 538L55 502L42 475L37 441L23 416L20 399L2 371L5 368L10 380L16 378L7 357L13 370L16 367L19 374L24 373L24 363L7 329L14 305L15 279L22 267L22 283L26 281L34 267L76 239L91 241L127 224L138 225L168 214L196 179L194 156L209 139L222 165L223 153L228 155L229 150L220 140L223 134L248 138L240 136L245 125L242 128L239 123L240 116L246 111L254 115L249 109L253 105L260 108L256 98L266 87L266 94L274 93L275 80L286 85L293 75L305 82L320 99L317 113L326 100L337 102Z", "NT": "M337 367L337 102L342 109L343 102L351 108L351 101L355 101L345 90L355 71L364 64L362 56L372 44L377 47L386 35L389 40L416 36L415 25L397 16L406 14L415 22L421 19L426 26L469 39L484 29L479 38L486 38L487 43L491 44L495 32L506 42L497 52L495 62L484 64L483 85L473 99L492 118L528 142L528 367Z", "SA": "M337 502L337 367L592 367L591 654L579 650L566 634L565 613L549 595L555 595L555 590L532 595L539 581L530 561L522 584L504 586L507 579L515 579L526 537L523 523L512 548L495 558L483 573L485 580L478 579L467 571L474 571L469 556L459 539L450 537L445 527L448 522L436 514L405 510L383 497Z", "QLD": "M528 367L528 142L550 150L555 160L571 169L588 162L605 106L602 76L605 56L611 51L606 42L612 35L616 8L623 3L629 12L631 29L638 32L650 89L655 92L665 86L683 103L686 138L696 150L700 167L698 183L708 202L719 206L756 231L759 235L755 238L771 261L776 282L782 284L783 275L794 285L796 280L800 306L835 338L850 366L849 395L857 418L849 423L835 420L824 427L826 435L812 441L803 431L786 427L772 428L761 438L592 438L592 367Z", "TAS": "M747 750L745 747L741 754L740 775L736 776L736 769L731 768L729 772L725 766L724 776L719 775L716 786L699 784L702 779L695 778L689 770L681 753L686 759L688 756L672 733L671 716L704 727L741 718L746 722Z", "VIC": "M591 654L591 557L616 561L625 575L629 571L641 576L643 585L670 607L686 601L702 606L739 605L745 624L781 641L772 647L738 651L716 668L702 670L708 672L706 679L685 665L687 658L676 664L671 660L679 654L674 650L646 672L623 661L601 661Z", "NSW": "M592 558L592 438L761 438L772 428L786 427L803 431L812 441L826 435L824 427L835 420L849 423L857 418L859 435L845 496L835 520L810 547L797 582L787 601L781 640L743 623L739 605L702 606L686 601L672 608L643 585L641 576L629 571L625 575L616 561Z"};
function farm(t, sky = [C.sunset, C.sun]) {
  let s = `<defs><linearGradient id="sk${sky[0].slice(1)}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${sky[0]}"/><stop offset=".6" stop-color="${sky[1]}"/></linearGradient></defs>` + R(0, 0, W, 1480, 0, `url(#sk${sky[0].slice(1)})`) + rays(200, 1120, 1700, 16, C.cream, t * .06, .2);
  s += P('M0 1390 Q250 1330 520 1380 T1080 1360 L1080 1500 L0 1500Z', '#C96A3B') + R(0, 1440, W, 600, 0, C.greenD); for (let i = -7; i <= 7; i++) s += P(`M${540 + i * 40} 1440 L${540 + i * 40 + 18} 1440 L${540 + i * 210 + 90} 1920 L${540 + i * 210 - 20} 1920Z`, C.green);
  return s;
}
const MID = { QLD: [680, 280] }, NEUTRAL = '#E9DCC6';
const map = (x, y, z, on, t, t0) => G(at(x, y, z), G('translate(14 18)', Object.values(AU).map(d => P(d, 'rgba(20,17,13,.35)')).join('')) + Object.keys(AU).map(k => k === 'QLD' && on ? '' : P(AU[k], NEUTRAL, 12)).join('') + (on ? G(at(680, 280, 1 + .14 * Math.exp(-(t - t0) * 6) * cos((t - t0) * 16)), G('translate(-680 -280)', P(AU.QLD, C.yellow, 14))) : ''));
const pin = (x, y, s) => G(at(x, y, s), P('M0 0 Q-62 -84 -62 -128 Q-58 -188 0 -190 Q58 -188 62 -128 Q62 -84 0 0Z', '#D7331F', 11) + E(0, -126, 24, 24, C.cream, 8));
const hand = (x, y, s, r = -16) => G(at(x, y, s, r), P('M-22 0 Q-24 -30 0 -32 Q24 -30 22 0 L24 70 Q60 62 84 82 Q96 96 92 140 Q88 200 40 206 L-16 206 Q-46 200 -62 160 L-84 116 Q-86 92 -60 96 L-22 124Z', C.cream, 11) + L([[24, 70], [26, 104]], C.ink, 8) + L([[56, 74], [56, 106]], C.ink, 8));
const note = s => { const wd = tw(s, 32, 'j', 700, 0); return R(510 - wd / 2 - 26, 1386, wd + 52, 54, 27, C.ink) + T(510, 1424, s, { size: 32, f: 'j', wt: 700, anchor: 'middle', ls: 0, chk: false }); };
const type = (s, t, t0, step = .09) => s.slice(0, clamp(Math.floor((t - t0) / step) + 1, 0, s.length));
function browser(y, h, url) { // window frame + address bar
  return R(80, y, 860, h, 40, C.cream, 13) + P(`M80 ${y + 40} Q80 ${y} 120 ${y} L900 ${y} Q940 ${y} 940 ${y + 40} L940 ${y + 100} L80 ${y + 100}Z`, C.greenD, 13) + [0, 1, 2].map(i => E(126 + i * 40, y + 50, 13, 13, [C.orange, C.yellow, C.greenL][i], 6)).join('') + R(250, y + 20, 660, 62, 31, '#fff', 7) + T(282, y + 63, url, { size: 38, f: 'j', wt: 800, fill: C.ink, ls: 0 });
}
function field(y, label, v, on, t, cur) { // search field
  return T(122, y, label, { size: 46, fill: on ? C.primary : '#6B6155' }) + R(120, y + 18, 780, 108, 24, '#fff', on ? 12 : 8, on ? C.primary : C.ink) + (v ? T(152, y + 95, v, { size: 64, f: 'j', wt: 800, fill: C.ink, ls: 0 }) : '') + (on && cur && Math.floor(t * 3) % 2 ? R(160 + (v ? tw(v, 64, 'j', 800, 0) : 0), y + 40, 7, 64, 3, C.primary) : '');
}
const btn = (y, k) => G(at(510, y, k), R(-390, -56, 780, 112, 56, C.green, 12) + T(0, 26, 'SEARCH', { size: 76, anchor: 'middle' }));
function arrow(y, s, txt, dir, r, col) { // plank on the signpost
  const w = 560, d = dir > 0 ? `M${-w / 2} -62 L${w / 2 - 60} -62 L${w / 2 + 20} 0 L${w / 2 - 60} 62 L${-w / 2} 62Z` : `M${w / 2} -62 L${-w / 2 + 60} -62 L${-w / 2 - 20} 0 L${-w / 2 + 60} 62 L${w / 2} 62Z`;
  return G(at(510 + dir * 26, y, s, r), P(d, col, 12) + T(-dir * 14, 32, txt, { size: 88, anchor: 'middle', fill: C.ink }));
}
function frame(t) {
  const cues = Object.values(VO).map((c, i, a) => [i ? c[0] - .05 : 0, i + 1 < a.length ? Math.min(a[i + 1][0] - .05, c[1] + .5) : DUR, c[2]]), caps = captions(t, cues, 1306);
  if (t >= T_CTA + .45) return endCard(t, T_CTA, CTA, '', 1010) + caps;
  let s; const T2 = A('p02') - .15, T3 = A('p03') - .15, T4 = A('p04') - .15, T5 = A('p05') - .2, T6 = A('p06') - .15, T7 = A('p07') - .1;
  if (t < T2) { // hook: lost at the signpost, then one clear sign
    const go = 2.05, on = t >= go; s = farm(t) + header(H0, false) + block(['LOOKING FOR FARM WORK', 'IN AUSTRALIA?', "*HERE'S WHERE TO START*"], 300, { ...O, size: 170 }).svg;
    s += R(486, 690, 48, 800, 10, '#8A5A3C', 12);
    if (!on) s += arrow(790, 1, 'THIS WAY?', 1, 3 * sin(t * 5 + 1), C.yellow) + arrow(950, 1, 'THAT WAY?', -1, 3 * sin(t * 5.6 + 2), C.orange) + arrow(1110, 1, 'NO IDEA?', 1, 3 * sin(t * 6.1), C.greenL);
    else { const k = pop(t, go, .28); s += G(at(510, 900, k, 2 * sin(t * 4)), R(-360, -170, 720, 330, 44, C.greenD, 14) + R(-336, -146, 672, 282, 30, 'none', 7, C.cream) + T(0, 52, 'START HERE', { size: fit(['START HERE'], 190, 600), anchor: 'middle', fill: C.yellow })); }
    s += you(240, 1650, 1.3, { mood: on ? 'happy' : 'worry', look: on ? [.6, -.9] : [.8 * sin(t * 4), -.8], blink: blinkAt(t, 2.1), t }) + kevin(810, 1670, .92, { t, look: [-.6, -1], mood: on ? 'cool' : 'happy', blink: blinkAt(t, 2.6) });
  } else if (t < T3) { // the site
    const q = t - T2; s = R(0, 0, W, H, 0, C.teal) + rays(510, 900, 1800, 16, C.cream, t * .1, .09) + header(H0) + block(['GO TO', '*WORKFORCE AUSTRALIA*'], 300, O).svg;
    s += G(at(510, 930, Math.max(.001, pop(q, 0, .3))), G('translate(-510 -930)', browser(660, 540, type('workforceaustralia.gov.au', t, T2 + .2, .035)) + (q > 1.1 ? G(at(510, 890, pop(q, 1.1, .25)), T(0, 30, 'FREE JOB SITE', { size: 120, anchor: 'middle', fill: C.primary })) + G(at(510, 1050, pop(q, 1.3, .25), -2), chip(0, 0, 'RUN BY THE GOVERNMENT', { size: 62, f: 'a', fill: C.greenL, col: C.ink, sw: 10, padX: 34 })) : [800, 880, 960, 1040].map((y, i) => R(140, y, [620, 740, 560, 680][i], 34, 17, C.n2)).join(''))));
    s += note(NOTE) + you(270, 1700, 1.25, { mood: 'happy', look: [.4, -1], blink: blinkAt(t, 2.1), t }) + kevin(790, 1720, .8, { t, look: [-.3, -1], mood: 'happy', blink: blinkAt(t, 2.6) });
  } else if (t < T5) { // fill the two fields
    const loc = t >= T4, k1 = type('harvest', t, A('p03') + .55, .09), k2 = type('QLD', t, A('p04') + .7, .1), dd = t >= A('p04') + 1.15, tp = A('p04') + 2.1, sel = t >= tp, T_Q = A('p04') + .9;
    s = R(0, 0, W, H, 0, C.primary) + rays(510, 1000, 1800, 16, C.sun, t * .14, .2) + header(H0) + block(loc ? ['2. TYPE YOUR STATE,', '*THEN PICK A REGION*'] : ['1. IN KEYWORDS,', '*TYPE “HARVEST”*'], 300, O).svg;
    s += browser(650, 570, 'workforceaustralia.gov.au') + field(816, 'KEYWORDS', k1, !loc, t, true);
    s += field(1000, 'LOCATION', sel ? 'QLD - Regional (ALL)' : k2, loc, t, !sel);
    if (loc && !sel && dd) s += G(at(0, 0), R(120, 1126, 780, 92, 20, '#fff', 9) + R(126, 1132, 768, 80, 16, C.greenL) + T(152, 1188, 'QLD - Regional (ALL)', { size: 46, f: 'j', wt: 800, fill: C.ink, ls: 0 }));
    if (loc) s += map(560, 1452, .5, t >= T_Q, t, T_Q) + (sel ? pin(900, 1600 - 60 * (1 - outCubic((t - tp) / .2)), .62) : '');
    if (loc && dd && t < tp + .25) { const e = outCubic((t - A('p04') - 1.2) / .7); s += hand(lerp(1080, 742, e), 1172, t > tp - .1 ? .7 : .78, -72); }
    if (!loc) s += kevin(790, 1720, .8, { t, look: [-.3, -1], mood: 'happy', blink: blinkAt(t, 2.6) });
    s += note(NOTE) + you(270, 1700, 1.25, { mood: 'happy', look: [.5, -1], blink: blinkAt(t, 2.1), t });
  } else if (t < T6) { // search and read
    const q = t - T5, press = t < A('p05') + .55; s = R(0, 0, W, H, 0, C.primary) + rays(510, 1000, 1800, 16, C.sun, t * .14, .2) + header(H0) + block(['3. HIT SEARCH,', '*READ THE ADS*'], 300, O).svg + browser(650, 570, 'workforceaustralia.gov.au');
    if (press) { const hit = t > A('p05') + .2 && t < A('p05') + .4; s += T(122, 830, 'harvest', { size: 64, f: 'j', wt: 800, fill: C.ink, ls: 0 }) + T(122, 920, 'QLD - Regional (ALL)', { size: 64, f: 'j', wt: 800, fill: C.ink, ls: 0 }) + btn(1070, hit ? .93 : 1) + hand(hit ? 690 : 706, 1076, hit ? .7 : .78, -72); }
    else s += ['FRUIT PICKER', 'SHED PACKER'].map((n, i) => { const e = pop(t, A('p05') + .55 + i * .22, .3), y = 874 + i * 212; return G(at(510, y, Math.max(.001, e)), R(-394, -92, 788, 190, 26, '#fff', 10) + R(-370, -66, 136, 138, 20, i ? C.sunset : C.greenL, 8) + (i ? R(-346, -18, 88, 66, 8, '#C98A52', 8) + E(-322, -22, 20, 20, C.orange, 7) + E(-282, -22, 20, 20, C.orange, 7) : E(-302, 8, 42, 42, C.orange, 9) + P('M-302 -34 Q-290 -62 -264 -56', 'none', 9, C.greenD)) + T(-206, -4, n, { size: 76, fill: C.ink }) + R(-206, 24, 380, 22, 11, C.n2) + R(-206, 58, 260, 22, 11, C.n2) + T(372, -44, 'Example', { size: 30, f: 'j', wt: 700, fill: '#6B6155', anchor: 'end', ls: 0 })); }).join('');
    s += note(NOTE) + map(560, 1452, .5, true, t, -9) + pin(900, 1600, .62) + you(270, 1700, 1.25, { mood: press ? 'flat' : 'happy', look: [.5, -1], blink: blinkAt(t, 2.1), t });
  } else { // not every job counts: check it
    const q = t - T6, ck = t >= T7; s = R(0, 0, W, H, 0, C.teal) + rays(510, 900, 1800, 16, C.cream, t * .1, .09) + header(H0) + block(ck ? ['CHECK WITH', '*HOME AFFAIRS FIRST*'] : ['WANT ANOTHER VISA?', '*NOT EVERY JOB COUNTS*'], 300, O).svg;
    const rows = [['THE WORK', .25], ['THE POSTCODE', .95]];
    s += G(at(510, 940, Math.max(.001, pop(q, 0, .3)), ck ? 0 : 1.5 * sin(t * 3)), R(-400, -270, 800, 550, 36, '#C98A52', 13) + R(-360, -226, 720, 474, 18, C.cream, 9) + R(-130, -312, 260, 84, 24, '#A79C8F', 11) + (ck
      ? rows.map(([n, d], i) => { const on = t > A('p07') + d; return R(-320, -176 + i * 150, 110, 110, 22, on ? C.yellow : '#fff', 10) + (on ? G(at(-272, -128 + i * 150, pop(t, A('p07') + d, .25)), magnifier(0, 0, 24, C.ink, 10)) : '') + T(-180, -84 + i * 150, n, { size: 92, fill: C.ink }); }).join('') + (t > A('p07') + 1.5 ? G(at(0, 184, pop(t, A('p07') + 1.5, .25)), chip(0, 0, 'immi.homeaffairs.gov.au', { size: 44, fill: C.greenD, col: C.cream, sw: 8, padX: 30 })) : '')
      : T(0, -96, 'HARVEST JOB', { size: 118, fill: C.ink, anchor: 'middle' }) + [0, 1].map(i => R(-300, -50 + i * 50, [600, 440][i], 26, 13, C.n2)).join('') + (t > A('p06') + 2.05 ? G(at(0, 130, pop(t, A('p06') + 2.05, .25), -5), R(-300, -76, 600, 152, 24, C.cream, 14, '#D7331F') + T(0, 42, 'COUNTS?', { size: 124, fill: '#D7331F', anchor: 'middle' })) : '')));
    s += note('Working Holiday visas 417 and 462') + you(ck ? 300 : 270, 1700, 1.25, { mood: ck ? 'happy' : 'worry', look: [.5, -1], blink: blinkAt(t, 2.1), t }) + kevin(790, 1720, .8, { t, look: [-.3, -1], mood: ck ? 'cool' : 'sad', blink: blinkAt(t, 2.6) });
  }
  return s + endCard(t, T_CTA, CTA, '', 1010) + caps;
}
