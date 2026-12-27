SEED = 132
T0, RD, REV = 1.9, 3.05, 1.8


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    TQ = T0 + 5 * RD
    CT = TQ + 1.6
    ch = [(196.0, 246.9, 293.7), (261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (185.0, 220.0, 293.7), (246.9, 293.7, 392.0)]
    groove(sy, m, 0.0, T0, 128, ch, lead=[587.3, 740, 784, 0, 740, 587.3, 493.9, 0])
    for k in range(5):
        t = T0 + k * RD
        sy.put(m, sy.whoosh(0.3, 0.10), t - 0.12)
        pop_fx(sy, m, t + 0.1, 480 + 40 * k, 0.12); pop_fx(sy, m, t + 0.22, 600 + 40 * k, 0.12)
        groove(sy, m, t + 0.2, t + REV - 0.1, 128, [ch[k]], amp=0.6, perc=False)
        for j in range(6):
            sy.put(m, sy.tick(0.07 + 0.012 * j, 1900 if j % 2 else 1500), t + 0.4 + j * 0.235)
        ding(sy, m, t + REV + 0.02, 0.12, (1174.7, 1480.0, 1760.0)); sy.put(m, sy.slap(0.18), t + REV)
    P = lambda k: T0 + k * RD + REV  # noqa: E731
    for j in range(5):
        plop(sy, m, P(0) + 0.3 + j * 0.13, 0.09, 420 + 60 * (j % 2))  # boiling pot
    sy.put(m, sy.tone(196, 0.7, 0.14, a=0.05, r=0.2, nh=18, tilt=0.7, vib=0.02, vib_rate=5, vib_delay=0, glide=(156, 0.4)), P(3) + 0.35)
    for i in range(6):
        pop_fx(sy, m, TQ + 0.1 + i * 0.07, 440 + 70 * i, 0.10)
    groove(sy, m, TQ + 0.1, CT, 128, ch, lead=[587.3, 0, 740, 0, 880, 0, 740, 0])
    cta_fx(sy, m, CT)
    groove(sy, m, CT + 0.45, dur - 0.1, 112, ch, lead=[784, 0, 740, 0, 587.3, 0, 493.9, 0])
    return sy.master(m, reverb=0.14, fade=0.35, sub=0.4)
