SEED = 212
BED = 0.42


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    a = lambda k: vo[k][0]  # noqa: E731
    ch = [(220.0, 277.2, 329.6), (185.0, 220.0, 277.2), (293.7, 370.0, 440.0), (164.8, 207.7, 246.9)]
    ch = [tuple(f * 1.25 for f in c) for c in ch]
    groove(sy, m, 0.0, a("p02") - 0.1, 120, ch, lead=[554.4, 0, 659.3, 0, 880, 0, 659.3, 0])
    for j in range(8):                                                # oranges dropping in the bucket
        plop(sy, m, 0.25 + j * 0.31, 0.10, 420 + 50 * (j % 3))
    groove(sy, m, a("p02") - 0.1, a("p04") - 0.1, 120, ch, amp=0.85, lead=[554.4, 0, 0, 659.3, 0, 0, 740, 0])
    TB = a("p02") + 0.3
    for j in range(14):                                               # the pay bar fills up
        plop(sy, m, TB + 0.25 + j * 0.2, 0.08, 380 + 26 * j)
    sy.put(m, sy.snare(0.16), TB + 3.1)
    sy.put(m, sy.whoosh(0.5, 0.13), a("p03") + 0.1); ding(sy, m, a("p03") + 0.55, 0.13)
    for i, f in enumerate((370.0, 349.2, 311.1)):                     # below the line: oh no
        sy.put(m, sy.tone(f, 0.16, 0.10, a=0.02, r=0.08, nh=14, tilt=0.85, wah=(380, 1300)), a("p03") + 2.6 + i * 0.17)
    groove(sy, m, a("p04") - 0.1, a("p06") - 0.1, 120, ch, lead=[659.3, 0, 880, 0, 987.8, 0, 880, 0])
    for j in range(9):                                                # the top-up coins
        sy.put(m, sy.bell(1568 + 120 * (j % 3), 0.07, 0.3), a("p04") + 1.35 + j * 0.16)
    ding(sy, m, a("p04") + 2.1, 0.14, (1318.5, 1661.2, 2093.0))
    for j in range(7):
        plop(sy, m, a("p05") + 0.3 + j * 0.13, 0.09, 420 + 60 * j)
    ding(sy, m, a("p05") + 0.95, 0.13)
    groove(sy, m, a("p06") - 0.1, a("p07") - 0.1, 120, ch, amp=0.8)
    for j in range(3):                                                # pencil strokes
        sy.put(m, sy.squeak(0.16, 0.05), a("p06") + 0.5 + j * 0.65); pop_fx(sy, m, a("p06") + 0.85 + j * 0.65, 600 + 60 * j, 0.09)
    cta_fx(sy, m, a("p07") - 0.1)
    groove(sy, m, a("p07") + 0.4, dur - 0.1, 112, ch[:2], lead=[880, 0, 740, 0, 659.3, 0, 554.4, 0])
    return sy.master(m, reverb=0.12, fade=0.4, sub=0.4)
