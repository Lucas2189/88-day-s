// "Yeah, nah." / "Nah, yeah." One of these means NO.
const T_CTA = 11.0, DUR = 15.2;
const Q = [
  { t: 2.1, you: ['Can I finish', 'early today?'], b: ['Yeah, *nah.*'], s: '= NO', c: C.primary },
  { t: 5.0, you: ["So I'm working", 'Saturday?'], b: ['Nah, *yeah.*'], s: '= YES', c: C.greenD },
  { t: 7.9, you: ['Did I do', 'a good job?'], b: ['Yeah… nah… *yeah.*'], s: '= GOOD LUCK', c: C.primary },
];
function bg(t) {
  let s = `<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${C.sunset}"/><stop offset=".55" stop-color="${C.sun}"/></linearGradient></defs>` + R(0, 0, W, 1500, 0, 'url(#sk)');
  s += rays(860, 1010, 1300, 14, C.cream, t * .06, .14) + E(860, 1010, 120, 120, C.cream);
  s += P('M0 1200 Q200 1110 420 1170 T840 1150 T1080 1180 L1080 1500 L0 1500Z', '#C96A3B') + P('M0 1290 Q300 1230 560 1270 T1080 1250 L1080 1500 L0 1500Z', C.greenD);
  // shed
  s += G(at(210, 1190), R(-130, -110, 260, 170, 0, '#C98A52', 9) + [-80, -30, 20, 70].map(x => L([[x, -104], [x, 54]], '#8A5A3C', 6)).join('') + P('M-160 -104 L0 -190 L160 -104Z', '#9A9184', 9) + R(-44, -50, 88, 110, 0, C.ink, 8));
  // fence + paddock, two sheep walking
  s += R(0, 1380, W, 560, 0, C.green) + P('M0 1384 Q500 1350 1080 1390 L1080 1440 L0 1440Z', C.green);
  for (let i = 0; i < 7; i++) s += limb([[i * 180 - 10, 1300], [i * 180 - 10, 1410]], '#8A5A3C', 14, 6); s += L([[-20, 1330], [1100, 1330]], C.ink, 9) + L([[-20, 1370], [1100, 1370]], C.ink, 9);
  return s;
}
function frame(t) {
  if (t >= T_CTA + .45) return endCard(t, T_CTA, ["THE BOSS IS CONFUSING.", "YOUR WORK DAYS", "*DON'T HAVE TO BE.*"]);
  let k = -1; Q.forEach((q, i) => { if (t >= q.t) k = i; });
  const q = k >= 0 ? Q[k] : null, u = q ? t - q.t : 0;
  let s = bg(t) + header('EAZY88 · BACKPACKER LIFE', false);
  if (!q) { const p = 1; s += block(['*“YEAH, NAH.”*', '“NAH, YEAH.”'], 325, { size: 176, fill: C.cream, hi: C.cream, out: C.ink, ow: 24, lh: 1.14 }).svg + block(['ONE OF THESE', 'MEANS *NO.*'], 735, { size: 122, fill: C.ink, hi: C.pdark }).svg; }
  else { const tip = t > 7.15; s += G(at(80, 384, tip ? lerp(1.05, 1, smooth(prog(t, 7.15, .2))) : 1), T(0, 0, tip ? 'TIP: THE *LAST WORD* WINS.' : 'ONE OF THESE MEANS *NO.*', { size: 84, fill: C.ink, hi: C.pdark })); }
  const talkB = q && between(u, .95, k === 2 ? 2.1 : 1.45), sip = q ? (between(u, .1, .8) ? smooth(prog(u, .1, .2)) * (1 - smooth(prog(u, .6, .2))) : 0) : .5 + .5 * sin(t * 2.6);
  const stamped = q && u > (k === 2 ? 2.25 : 1.75), mood = !q ? 'worry' : stamped ? ['worry', 'flat', 'scream'][k] : 'happy';
  s += you(250, 1500, 1.22, { mood, look: [.9, -.2], blink: blinkAt(t, 2.1), rot: q && between(u, .05, .8) ? 3 * sin(t * 14) : 0 });
  s += boss(770, 1490, 1.3, { t, talk: talkB ? 1 : (!q && t > .3 && t < 1.8 ? 1 : 0), mug: true, sip, look: [-.9, stamped ? .2 : .5], blink: blinkAt(t, 2.9, 1), flip: 1 });
  if (q) {
    if (u > .04) s += G(at(330, 640, pop(u, .04, .25)), G(at(-330, -640), bubble(330, 640, q.you, 270, 716, { size: 56 })));
    const w = k === 2 ? 555 : 600;
    if (u > .92) s += G(at(w, 830, pop(u, .92, .25)), G(at(-w, -830), bubble(w, 900, q.b, 790, 1120, { size: k === 2 ? 74 : 92 })));
    const ts = k === 2 ? 2.25 : 1.75; s += stampMark(u, ts, k === 2 ? 425 : 360, 1072, q.s, q.c, { size: k === 2 ? 138 : 190, rot: -8 });
  }
  const sh = q ? (() => { const v = u - (k === 2 ? 2.25 : 1.75) - .12; return v > 0 && v < .25 ? 9 * (1 - v / .25) * sin(v * 90) : 0; })() : 0;
  return (sh ? G(`translate(${(sh - 21.6).toFixed(1)} -38) scale(1.04)`, s) : s) + endCard(t, T_CTA, ["THE BOSS IS CONFUSING.", "YOUR WORK DAYS", "*DON'T HAVE TO BE.*"]);
}
