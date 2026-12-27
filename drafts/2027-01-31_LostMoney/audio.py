SEED = 131
BED = 0.40


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    a = lambda k: vo[k][0]  # noqa: E731
    ch = [(233.1, 293.7, 349.2), (196.0, 233.1, 293.7), (155.6, 196.0, 233.1), (174.6, 220.0, 261.6)]
    ch = [tuple(f * 1.12246 for f in c) for c in ch]
    sy.put(m, sy.whoosh(2.4, 0.15, 0.4), 0.1)                         # plane
    for j in range(14):                                               # the jar runs, coins rattle
        sy.put(m, sy.tick(0.10, 2100 + 300 * (j % 3)), 0.1 + j * 0.2); sy.put(m, sy.slap(0.05), 0.1 + j * 0.2)
    groove(sy, m, 0.05, a("s05") - 0.2, 114, ch, lead=[784, 0, 659.3, 0, 523.3, 0, 659.3, 0])
    for i in range(6):
        sy.put(m, sy.scratch(0.10), a("s02") + i * 0.22)
    for i in range(7):                                                # 12 % drops into the jar
        ding(sy, m, a("s03") + 0.32 + i * 0.17, 0.07, (1568.0 + 90 * i,))
    pop_fx(sy, m, a("s04") + 0.2, 480, 0.13)
    for d in (0.05, 1.0):
        pop_fx(sy, m, a("s4b") + d, 520 + 120 * d, 0.13)
    ding(sy, m, a("s4b") + 0.75, 0.10); stamp(sy, m, a("s4b") + 2.0, 0.24)
    for j, f in enumerate((392.0, 370.0, 349.2)):                     # the catch
        sy.put(m, sy.tone(f, 0.3, 0.10, a=0.01, r=0.12, nh=12, vib=0.02, vib_rate=7, vib_delay=0.1), a("s05") - 0.05 + j * 0.22)
    for j in range(8):                                                # straw
        sy.put(m, sy.squeak(0.13, 0.06, 520 + 50 * (j % 3), 980), a("s05") + 1.0 + j * 0.14)
    groove(sy, m, a("s05") + 0.7, a("s07") - 0.2, 104, [ch[1], ch[2]], amp=0.7, perc=False)
    cut = a("s06") + 1.85
    sy.put(m, sy.whoosh(0.5, 0.15), cut); sy.put(m, sy.slap(0.3), cut + 0.05); ding(sy, m, cut + 0.5, 0.12, (1174.7, 1480.0, 1760.0))
    pop_fx(sy, m, cut + 1.25, 620, 0.12)
    groove(sy, m, a("s07") - 0.1, a("s08") - 0.15, 114, ch, lead=[784, 0, 880, 0, 784, 0, 659.3, 0])
    for i in range(3):
        pop_fx(sy, m, a("s07") + 1.07 + i * 0.3, 440 + 100 * i, 0.13)
    cta_fx(sy, m, a("s08") - 0.12)
    groove(sy, m, a("s08") + 0.3, dur - 0.1, 112, ch, lead=[784, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    return sy.master(m, reverb=0.12, fade=0.4, sub=0.4)
