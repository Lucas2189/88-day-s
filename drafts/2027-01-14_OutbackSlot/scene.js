// Pause the video = your next outback job (8 s, seamless loop; every frame is a different draw)
const DUR = 8, w = k => 2 * PI * k / DUR, FN = 240;
const WOOD = '#8A5A3C', STEEL = '#CFC4B4', GREY = '#A79C8F', GREYL = '#DDD4C5';
// 12 jobs x 4 frames (5 turns), 8 beds x 5 frames (6 turns), 10 mates x 3 frames (8 turns): whole turns in 240 frames
const bun = s => E(0, 30, 96, 26, '#C98A52', 8) + R(-92, -8, 184, 34, 15, '#8A4B2A', 8) + P('M-98 -6 q24 24 49 0 q24 24 49 0 q24 24 49 0 q24 24 49 0', 'none', 12, C.leaf) + P('M-96 -18 Q-90 -84 0 -86 Q90 -84 96 -18Z', '#E0A867', 9) + [[-40, -52], [0, -66], [42, -50]].map(p => E(p[0], p[1], 7, 4, C.cream)).join('');
const cowF = () => P('M-50 -34 L-96 -54 L-70 -6Z M50 -34 L96 -54 L70 -6Z', C.cream, 8) + L([[-30, -46], [-42, -78]], C.sun, 13) + L([[30, -46], [42, -78]], C.sun, 13) + R(-54, -54, 108, 130, 42, C.cream, 10) + P('M-50 -24 Q-52 -52 -12 -52 Q-4 -18 -34 0Z', C.ink) + E(-24, -8, 9, 11, C.ink, 4, '#fff') + E(24, -8, 9, 11, C.ink) + R(-48, 26, 96, 54, 27, C.orange, 9) + E(-18, 52, 7, 9, C.ink) + E(18, 52, 7, 9, C.ink);
const JOBS = [
  ['ROADHOUSE COOK', () => G(at(0, 20), bun())],
  ['COW MOVER', cowF],
  ['OUTBACK BARTENDER', () => P('M-58 -70 L50 -70 L42 86 L-50 86Z', C.yellow, 11) + P('M52 -36 Q108 -36 96 20 Q88 52 46 44', 'none', 15) + [[-46, -76, 24], [-8, -88, 30], [34, -76, 24]].map(c => E(c[0], c[1], c[2], c[2] * .8, '#fff', 8)).join('') + R(-52, -66, 98, 22, 0, '#fff')],
  ['PEARL FARM CREW', () => P('M-100 20 Q-110 -84 0 -90 Q110 -84 100 20 Q50 -6 0 6 Q-50 -6 -100 20Z', C.tealL, 10) + P('M-100 30 Q-50 2 0 14 Q50 2 100 30 Q84 90 0 92 Q-84 90 -100 30Z', C.cream, 10) + E(0, 34, 27, 27, '#fff', 8) + E(-8, 26, 7, 6, C.sun)],
  ['SHED PACKER', () => R(-96, -40, 192, 124, 10, '#C98A52', 10) + L([[-96, 0], [96, 0]], C.ink, 7) + L([[-96, 42], [96, 42]], C.ink, 7) + [-58, 0, 58].map(x => E(x, -50, 32, 32, C.primary, 9) + P(`M${x} -80 q8 -18 22 -16 q-2 16 -22 16Z`, C.leaf, 5)).join('')],
  ['TREE PLANTER', () => P('M-90 84 Q-60 40 0 40 Q60 40 90 84Z', WOOD, 9) + L([[0, 46], [0, -50]], C.greenD, 14) + P('M0 -14 Q-74 -6 -80 -66 Q-20 -72 0 -14Z', C.leaf, 9) + P('M0 -36 Q66 -36 74 -96 Q12 -94 0 -36Z', C.leaf, 9)],
  ['CAMEL FEEDER', () => P('M-104 84 L-104 0 Q-96 -54 -56 -20 Q-40 -78 -6 -24 Q20 -70 40 -10 L62 -10 Q66 -66 70 -84 Q110 -94 116 -62 L92 -52 Q90 40 60 50 L60 84 L36 84 L34 46 L-66 46 L-72 84Z', '#E0A867', 10) + E(88, -72, 5, 6, C.ink)],
  ['SHEEP WRANGLER', () => [[-58, 0, 44], [-24, -36, 46], [28, -36, 44], [60, 2, 42], [20, 34, 44], [-30, 34, 44], [0, 0, 50]].map(c => E(c[0], c[1], c[2] + 8, c[2] + 8, C.ink)).join('') + [[-58, 0, 44], [-24, -36, 46], [28, -36, 44], [60, 2, 42], [20, 34, 44], [-30, 34, 44], [0, 0, 50]].map(c => E(c[0], c[1], c[2], c[2], '#fff')).join('') + R(-34, -26, 68, 84, 32, '#E9DCC6', 9) + E(-14, 4, 7, 9, C.ink) + E(14, 4, 7, 9, C.ink) + P('M-8 32 L8 32 L0 40Z', C.ink, 4)],
  ['CAMPSITE CLEANER', () => P('M-104 80 L0 -84 L104 80Z', C.leaf, 11) + P('M-34 80 L0 6 L34 80Z', C.ink) + G(at(74, 10, 1, 18), R(-8, -96, 16, 130, 6, '#C98A52', 7) + P('M-30 34 L30 34 L40 84 L-40 84Z', C.yellow, 9))],
  ['BANANA PACKER', () => [-1, 0, 1].map(i => G(at(i * 20, 0, 1, i * 20), P('M-6 -78 Q-74 20 14 86 Q34 88 34 74 Q-8 20 16 -78Z', C.yellow, 9))).join('') + R(-18, -96, 40, 30, 8, WOOD, 8)],
  ['VINEYARD HAND', () => [[-50, -30], [0, -36], [50, -30], [-26, 6], [26, 6], [0, 42]].map(p => E(p[0], p[1], 31, 31, '#7A3B66', 8) + E(p[0] - 10, p[1] - 10, 6, 5, C.cream)).join('') + L([[0, -66], [6, -92]], WOOD, 13) + P('M6 -80 Q50 -116 86 -78 Q52 -54 6 -80Z', C.leaf, 8)],
  ['FENCE FIXER', () => [-72, 72].map(x => R(x - 18, -76, 36, 160, 8, WOOD, 10)).join('') + [-40, 20].map(y => R(-106, y, 212, 32, 8, '#C98A52', 10)).join('') + G(at(0, -16, .8, -30), R(-9, -50, 18, 130, 6, '#E0A867', 8) + R(-44, -80, 88, 42, 9, STEEL, 9))],
];
const vanI = () => G(at(0, 84, .26), van(0, 0, 1, { id: 'sv' }));
const BEDS = [
  ['IN A CARAVAN', () => R(-108, -66, 216, 120, 40, C.cream, 10) + R(-108, -10, 216, 22, 0, C.primary) + R(-72, -42, 66, 44, 10, C.tealL, 8) + R(34, -42, 42, 92, 8, C.sun, 8) + E(-20, 62, 26, 26, C.ink) + E(-20, 62, 10, 10, C.cream)],
  ['IN A SHED', () => P('M-104 84 L-104 -26 L0 -88 L104 -26 L104 84Z', STEEL, 11) + [-70, -36, 36, 70].map(x => L([[x, -18], [x, 80]], GREY, 6)).join('') + R(-28, 0, 56, 84, 4, C.ink)],
  ['IN YOUR VAN', vanI],
  ['IN A TENT', () => P('M-112 80 L0 -86 L112 80Z', C.orange, 11) + P('M-36 80 L0 -2 L36 80Z', C.ink) + L([[0, -86], [0, -2]], C.ink, 7)],
  ['IN A REAL BED!', () => R(-112, -60, 20, 144, 8, WOOD, 9) + R(-100, 10, 212, 48, 12, C.cream, 10) + R(-90, -24, 76, 44, 18, '#fff', 9) + P('M-10 -6 L112 -6 L112 50 L-10 50Z', C.leaf, 9) + R(96, -14, 18, 98, 8, WOOD, 9)],
  ['ABOVE THE PUB', () => R(-98, -84, 196, 168, 8, '#C96A3B', 11) + R(-98, -84, 196, 42, 6, C.sun, 9) + T(0, -50, 'PUB', { size: 42, fill: C.ink, anchor: 'middle', chk: false }) + [-52, 52].map(x => R(x - 26, -24, 52, 42, 5, C.yellow, 8)).join('') + R(-20, 32, 40, 52, 4, C.ink)],
  ['IN A HAMMOCK', () => [-96, 96].map(x => R(x - 11, -84, 22, 168, 8, WOOD, 9)).join('') + P('M-88 -34 Q0 110 88 -34 Q0 46 -88 -34Z', C.tealL, 10)],
  ['BUNK 14, TOP', () => [-98, 82].map(x => R(x, -84, 18, 168, 7, C.primary, 9)).join('') + [-34, 44].map(y => R(-94, y, 188, 26, 8, C.cream, 9) + R(-80, y - 24, 52, 26, 12, '#fff', 8)).join('')],
];
const MATES = [
  ['KEVIN', t => G(at(0, -4, .42), kevin(0, 0, 1, { t: 0, look: [0, 0], pack: false }))],
  ['A GIANT FROG', () => E(-46, -50, 32, 32, C.leaf, 9) + E(46, -50, 32, 32, C.leaf, 9) + E(0, 14, 98, 66, C.leaf, 10) + E(-46, -52, 14, 16, C.ink) + E(46, -52, 14, 16, C.ink) + P('M-64 14 Q0 62 64 14', 'none', 9)],
  ['THE SNORER', () => G(at(0, 8, .84), pal(0, 0, 1, { style: 'beard', mood: 'sleep' })) + T(74, -46, 'Zz', { size: 56, chk: false, fill: C.ink })],
  ['A ROOSTER', () => P('M-20 84 Q-90 60 -84 -4 Q-100 -60 -60 -66 Q-50 -10 -10 -14 Q-6 -70 36 -76 Q76 -70 66 -16 Q74 60 20 84Z', '#fff', 10) + [[14, -84], [36, -94], [58, -84]].map(p => E(p[0], p[1], 15, 17, '#D7331F', 7)).join('') + P('M66 -46 L104 -34 L66 -22Z', C.yellow, 8) + E(44, -48, 7, 8, C.ink) + E(62, -6, 12, 20, '#D7331F', 7)],
  ['THE BOSS', () => G(at(0, 30, .58), boss(0, 0, 1, { t: 0 }))],
  ['A COW', cowF],
  ['THE GUITAR GUY', () => G(at(-20, -2, .76), pal(0, 0, 1, { style: 'curly', hair: '#B5532B', mood: 'happy' })) + G(at(74, 30, .8, 28), E(0, 40, 42, 40, '#C98A52', 9) + E(0, -8, 30, 28, '#C98A52', 9) + R(-8, -110, 16, 100, 4, WOOD, 7) + E(0, 30, 13, 13, C.ink))],
  ['9 BACKPACKERS', () => [[-62, -24, 'bob', '#5E3A26'], [62, -24, 'short', '#C98A2C'], [0, 16, 'bun', '#332D26']].map(p => G(at(p[0], p[1] + 8, .58), pal(0, 0, 1, { style: p[2], hair: p[3], mood: 'happy' }))).join('')],
  ['A KOALA', () => [-1, 1].map(k => G(at(k * 74, -34), P(fuzzy(42, 40, 18, .16, 3), GREY, 8) + E(0, 4, 20, 19, GREYL))).join('') + P(fuzzy(82, 72, 26, .05, 8), GREY, 9) + E(-38, -10, 10, 12, C.ink) + E(38, -10, 10, 12, C.ink) + R(-19, -16, 38, 56, 19, C.ink) + P('M-16 54 Q0 64 16 54', 'none', 7)],
  ['NOBODY. AT ALL.', () => E(0, -20, 64, 64, C.cream, 9) + R(-110, 50, 220, 34, 0, '#C96A3B', 8) + T(0, 6, '?', { size: 92, fill: C.ink, anchor: 'middle', chk: false })],
];
function row(y, lab, it, t, i, col) {
  return R(116, y, 788, 168, 26, C.cream, 11) + `<clipPath id="r${i}"><rect x="128" y="${y + 12}" width="196" height="144" rx="18"/></clipPath>` + R(128, y + 12, 196, 144, 18, col) + `<g clip-path="url(#r${i})">${G(at(226, y + 84, .72), it[1](t))}</g>` + R(128, y + 12, 196, 144, 18, 'none', 8) + T(352, y + 54, lab, { size: 44, fill: C.primary }) + T(350, y + 136, it[0], { size: fit([it[0]], 84, 530), fill: C.ink });
}
function frame(t) {
  const f = Math.floor(t * 30 + .001) % FN, j = JOBS[Math.floor(f / 4) % 12], b = BEDS[(Math.floor(f / 5) * 3) % 8], m = MATES[(Math.floor(f / 3) * 7) % 10];
  const q = (t % 2) / 2, pull = q < .12 ? smooth(q / .12) : 1 - outBack((q - .12) / .2, 1.2); // lever: every 2 s
  let s = R(0, 0, W, H, 0, C.greenD) + rays(510, 940, 1900, 16, C.leaf, t / DUR * 2 * PI / 16 * 2, .2) + header('EAZY88 · OUTBACK JOB MACHINE', true, 'Just a game');
  s += block(['*PAUSE* TO GET YOUR', 'NEXT OUTBACK JOB'], 300, { size: 150, out: C.ink, ow: 26, hi: C.yellow, lh: 1.12 }).svg;
  // machine
  s += R(924, 900, 40, 120, 12, STEEL, 10) + G(at(944, 960, 1, lerp(0, 118, pull)), R(-11, -230, 22, 230, 10, STEEL, 10) + E(0, -240, 42, 42, '#D7331F', 11) + E(-12, -254, 9, 8, C.cream));
  s += R(74, 622, 872, 720, 58, C.orange, 14) + R(74, 1246, 872, 484, 40, C.primary, 14);
  s += R(190, 640, 640, 74, 22, C.ink) + T(510, 700, 'COMMENT WHAT YOU GOT', { size: 62, fill: C.yellow, anchor: 'middle' }) + [122, 154, 866, 898].map((x, i) => E(x, 677, 12, 12, (i + Math.floor(t * 2)) % 2 ? C.yellow : C.cream, 6)).join('');
  s += row(726, 'YOUR JOB', j, t, 0, C.sun) + row(904, 'YOU SLEEP', b, t, 1, '#CDE9E2') + row(1082, 'YOUR ROOMMATE', m, t, 2, '#FAD0B0');
  const F = ['Just a game. For a 2nd visa, not every job', 'counts: check Home Affairs first.']; s += F.map((l, i) => T(510, 1314 + 46 * i, l, { size: 35, f: 'j', wt: 800, anchor: 'middle', ls: 0 })).join('');
  // tray: you wait for the result
  s += R(160, 1410, 700, 320, 30, C.ink) + `<clipPath id="tr"><rect x="170" y="1420" width="680" height="300" rx="24"/></clipPath><g clip-path="url(#tr)">` + R(160, 1410, 700, 320, 0, C.teal) + rays(510, 1580, 600, 14, C.cream, -t / DUR * 2 * PI / 14 * 2, .14) + you(340, 1590 + 8 * abs(sin(w(8) * t)), 1, { mood: 'happy', look: [.3, -1], blink: blinkAt(t, 4), t }) + kevin(660, 1590 + 8 * abs(sin(w(8) * t + 1)), .78, { t: t * w(3) / 2.2, look: [-.2, -1], mood: 'happy', blink: blinkAt(t, 4, 1.2) }) + '</g>' + R(160, 1410, 700, 320, 30, 'none', 12) + R(40, 1730, 940, 60, 20, C.pdark, 14) + R(0, 1786, W, 160, 0, '#C96A3B', 12);
  return s;
}
