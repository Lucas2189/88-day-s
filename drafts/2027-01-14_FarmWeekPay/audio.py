SEED = 114
BED = 0.42


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    a = lambda k: vo[k][0]  # noqa: E731
    ch = [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7)]
    groove(sy, m, 0.0, a("p02") - 0.1, 116, ch, lead=[523.3, 0, 659.3, 0, 587.3, 0, 493.9, 0])
    for j in range(4):
        ding(sy, m, 0.4 + j * 0.8, 0.06, (1568.0, 2093.0))
    groove(sy, m, a("p02") - 0.1, a("p06") - 0.1, 116, ch, lead=[523.3, 0, 0, 587.3, 659.3, 0, 0, 0])
    TG, TT, TN, TS = a("p02") + 1.9, a("p03") + 0.9, a("p04") + 0.1, a("p05") + 1.6
    for j in range(14):                                               # counter running up
        sy.put(m, sy.tick(0.08, 1300 + 60 * j), TG + j * 0.105)
    sy.put(m, sy.snare(0.2), TG + 1.5); ding(sy, m, TG + 1.55, 0.14, (1568.0, 2093.0))
    for j in range(5):                                                # Kevin leaves with the tax
        sy.put(m, sy.slap(0.10), TT + 0.1 + j * 0.09)
    for i, f in enumerate((392.0, 349.2, 311.1)):
        sy.put(m, sy.tone(f, 0.16, 0.12, a=0.02, r=0.08, nh=14, tilt=0.85, wah=(380, 1300)), TT + 0.6 + i * 0.17)
    ding(sy, m, TN + 0.05, 0.16, (1318.5, 1568.0, 2093.0))
    for j in range(7):
        sy.put(m, sy.bell(1760 + 110 * (j % 3), 0.05, 0.3), TN + 0.25 + j * 0.2)
    ding(sy, m, TS + 0.7, 0.13, (1568.0, 2093.0))
    pop_fx(sy, m, a("p06"), 500, 0.12)
    groove(sy, m, a("p06") - 0.1, a("p09") - 0.1, 116, ch, lead=[659.3, 0, 784, 0, 880, 0, 784, 0])
    pop_fx(sy, m, a("p07") + 0.35, 640, 0.13)
    for d in (2.75, 3.25, 3.7):                                       # highlighter marks
        sy.put(m, sy.squeak(0.12, 0.05), a("p07") + d)
    ding(sy, m, a("p08") + 0.15, 0.13)
    cta_fx(sy, m, a("p09") - 0.12)
    groove(sy, m, a("p09") + 0.3, dur - 0.1, 112, ch[:2], lead=[784, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    return sy.master(m, reverb=0.12, fade=0.4, sub=0.4)
