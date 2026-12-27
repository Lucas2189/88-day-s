SEED = 123
T0, RD = 1.35, 1.95


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    SK, TIP = T0 + 3 * RD, T0 + 3 * RD + 2.7
    CT = TIP + 2.5
    ch = [(233.1, 293.7, 349.2), (196.0, 233.1, 293.7), (155.6, 196.0, 233.1), (174.6, 220.0, 261.6)]
    groove(sy, m, 0.0, SK - 0.05, 128, ch, amp=0.85, lead=[466.2, 0, 587.3, 0, 698.5, 587.3, 0, 523.3])
    for j in range(9):                                                # calculator keys
        sy.put(m, sy.tick(0.10, 1500 + 160 * ((j * 5) % 6)), 0.06 + j * 0.13)
    for k in range(3):
        t = T0 + k * RD
        sy.put(m, sy.whoosh(0.26, 0.10), t - 0.1)
        ding(sy, m, t + 0.45, 0.09, (1568.0, 2093.0))                 # saved
    buzz(sy, m, T0 + 0.57, 0.10); stamp(sy, m, T0 + 0.6, 0.25)
    for j in range(5):                                                # sink
        plop(sy, m, T0 + RD + 0.85 + j * 0.2, 0.12, 700 + 120 * (j % 3))
    sy.put(m, sy.whoosh(1.1, 0.16), T0 + 2 * RD + 0.05)               # the bus
    pop_fx(sy, m, T0 + 2 * RD + 0.72, 480, 0.14)
    for j in range(6):
        sy.put(m, sy.slap(0.07), T0 + 2 * RD + 0.3 + j * 0.27)
    sy.put(m, sy.whoosh(2.4, 0.20, 0.3), SK - 0.05)                   # free fall
    for j in range(9):
        sy.put(m, sy.tone(440 * 2 ** (j / 12), 0.16, 0.06, a=0.01, r=0.06, nh=10), SK + 0.05 + j * 0.14)
    pop_fx(sy, m, SK + 0.52, 520, 0.14)
    for d in (0, 0.13):                                               # tap. approved.
        sy.put(m, sy.tone(1976, 0.09, 0.09, a=0.004, r=0.02, nh=3), SK + 1.36 + d)
    stamp(sy, m, SK + 1.5, 0.40)
    for j in range(5):
        ding(sy, m, SK + 1.62 + j * 0.08, 0.05, (2093.0 + 150 * j,))
    groove(sy, m, TIP, CT, 116, ch, amp=0.9, lead=[587.3, 0, 698.5, 0, 784, 0, 698.5, 0])
    for a in (0.35, 0.6):
        for i in range(4):                                            # coins in the jars
            ding(sy, m, TIP + a + i * 0.28 + 0.33, 0.06, (1864.7 + 120 * i, 2489.0))
    cta_fx(sy, m, CT)
    groove(sy, m, CT + 0.45, dur - 0.1, 112, ch, lead=[932.3, 0, 784, 0, 698.5, 0, 587.3, 0])
    return sy.master(m, reverb=0.14, fade=0.35, sub=0.4)
