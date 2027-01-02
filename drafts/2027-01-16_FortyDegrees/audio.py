SEED = 216
BED = 0.42


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    a = lambda k: vo[k][0]  # noqa: E731
    ch = [(220.0, 261.6, 329.6), (196.0, 246.9, 293.7), (174.6, 220.0, 261.6), (164.8, 207.7, 246.9)]
    ch = [tuple(f * 1.5 for f in c) for c in ch]
    groove(sy, m, 0.0, a("p02") - 0.1, 108, ch, lead=[659.3, 0, 0, 784, 0, 659.3, 0, 587.3])
    for j in range(10):                                               # cicadas
        sy.put(m, sy.squeak(0.10, 0.03, 3400, 3700), 0.1 + j * 0.27)
    sy.put(m, sy.tone(330, 1.4, 0.09, a=0.1, r=0.2, nh=6, tilt=1.5, detune=(0,), glide=(660, 1.3)), 0.1)
    sy.put(m, sy.whoosh(0.3, 0.1), a("p02") - 0.15)
    for j in range(10):
        sy.put(m, sy.tick(0.07, 1300 + 120 * (j % 4)), a("p02") + j * 0.15)
    for i, f in enumerate((392.0, 349.2)):
        sy.put(m, sy.tone(f, 0.18, 0.11, a=0.02, r=0.08, nh=14, tilt=0.85, wah=(380, 1300)), a("p02") + 1.5 + i * 0.2)
    groove(sy, m, a("p02") - 0.1, a("p04") - 0.15, 108, ch, lead=[659.3, 0, 784, 0, 880, 0, 784, 0])
    for i, d in enumerate((2.05, 2.6, 3.1, 3.55)):
        pop_fx(sy, m, a("p03") + d, 500 + 80 * i, 0.15); ding(sy, m, a("p03") + d + 0.06, 0.06)
    groove(sy, m, a("p04") - 0.1, a("p05") - 0.1, 108, [ch[0], ch[3]], amp=0.8, perc=False)
    stamp(sy, m, a("p04") + 3.75, 0.36)
    groove(sy, m, a("p05") - 0.1, a("p06") - 0.2, 108, ch, lead=[659.3, 0, 784, 0, 880, 0, 0, 0])
    pop_fx(sy, m, a("p05"), 520, 0.12); pop_fx(sy, m, a("p05") + 1.75, 680, 0.13)
    for k in range(3):                                                # phone alarm
        for j, f in enumerate((880, 1174.7)):
            sy.put(m, sy.tone(f, 0.16, 0.10, a=0.01, r=0.04, nh=6, tilt=1.2, detune=(0,)), a("p06") - 0.1 + k * 0.72 + j * 0.2)
    groove(sy, m, a("p06") - 0.1, a("p07") - 0.1, 108, [ch[3]], amp=0.6, perc=False)
    cta_fx(sy, m, a("p07") - 0.1)
    groove(sy, m, a("p07") + 0.4, dur - 0.1, 112, ch[:2], lead=[880, 0, 784, 0, 659.3, 0, 587.3, 0])
    return sy.master(m, reverb=0.12, fade=0.4, sub=0.4)
