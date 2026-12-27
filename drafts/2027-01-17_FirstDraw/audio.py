SEED = 117
BED = 0.42


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    a = lambda k: vo[k][0]  # noqa: E731
    ch = [(196.0, 246.9, 293.7), (164.8, 196.0, 246.9), (220.0, 261.6, 329.6), (293.7, 370.0, 440.0)]
    groove(sy, m, 0.0, a("d03") - 0.1, 122, ch, lead=[587.3, 0, 493.9, 0, 587.3, 659.3, 0, 493.9])
    for j in range(38):                                               # balls tumbling
        sy.put(m, sy.tick(0.05 + 0.02 * (j % 3), 1500 + 170 * ((j * 7) % 5)), 0.15 + j * 0.13)
    for i in range(6):                                                # the draw
        pop_fx(sy, m, a("d02") + 0.05 + i * 0.06, 420 + 70 * i, 0.09)
    ding(sy, m, a("d02") + 0.6, 0.14)
    groove(sy, m, a("d03") - 0.1, a("d08") - 0.1, 122, ch, lead=[440, 0, 0, 493.9, 587.3, 0, 0, 0])
    ding(sy, m, a("d03") + 2.15, 0.12, (1568.0, 2093.0))
    stamp(sy, m, a("d03") + 3.49, 0.42)
    for i in (0, 1):
        stamp(sy, m, a("d04") + 2.44 + i * 0.28, 0.40)
    buzz(sy, m, a("d04") + 2.85, 0.09)
    sy.put(m, sy.whoosh(0.3, 0.12), a("d05") - 0.1)
    for d in (1.75, 2.95):
        pop_fx(sy, m, a("d05") + d, 560, 0.14)
    sy.put(m, sy.whoosh(0.3, 0.10), a("d06") - 0.1)
    stamp(sy, m, a("d07") + 1.04, 0.42); ding(sy, m, a("d07") + 1.15, 0.13)
    cta_fx(sy, m, a("d08") - 0.12)
    groove(sy, m, a("d08") + 0.3, dur - 0.1, 112, ch, lead=[784, 0, 659.3, 0, 587.3, 0, 493.9, 0])
    return sy.master(m, reverb=0.12, fade=0.4, sub=0.4)
