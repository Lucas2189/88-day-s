SEED = 104
T0, RD = 2.2, 3.05


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    TQ = T0 + 5 * RD
    CT = TQ + 1.55
    ch = [(261.6, 329.6, 392.0), (220.0, 277.2, 329.6), (293.7, 349.2, 440.0), (196.0, 246.9, 392.0)]
    groove(sy, m, 0.0, T0, 118, ch, lead=[523.3, 0, 659.3, 0, 784, 659.3, 587.3, 0])
    sy.put(m, sy.whoosh(0.4, 0.10), T0 - 0.3)
    for k in range(5):
        t = T0 + k * RD
        pop_fx(sy, m, t + 0.04, 440, 0.15)
        for j in range(3):                                        # the bloke mumbles
            sy.put(m, sy.tone(150 + 18 * (j % 2), 0.11, 0.09, a=0.01, r=0.05, nh=14, tilt=0.8, wah=(500, 1100)), t + 0.2 + j * 0.17)
        groove(sy, m, t + 0.25, t + 1.8, 118, [ch[k % 4]], amp=0.6, perc=False)
        for j in range(8):                                        # clock
            sy.put(m, sy.tick(0.06 + 0.008 * j, 1900 if j % 2 else 1500), t + j * 0.244)
        sy.put(m, sy.whoosh(0.22, 0.09), t + 1.93)
        ding(sy, m, t + 2.08, 0.09, (1046.5, 1318.5, 1568.0))
        if k == 1:
            sy.put(m, sy.tick(0.16, 2600), t + 2.14)
        if k == 3:                                                # bok bok
            for j in range(3):
                sy.put(m, sy.tone(520 + 120 * (j == 2), 0.07 + 0.1 * (j == 2), 0.10, a=0.005, r=0.04, nh=10, tilt=0.8, glide=(400, 0.02)), t + 2.3 + j * 0.15)
    for j in range(5):
        pop_fx(sy, m, TQ + 0.05 + j * 0.08, 500 + 90 * j, 0.10)
    groove(sy, m, TQ + 0.3, CT, 118, ch, lead=[784, 0, 880, 0, 1046.5, 0, 880, 0])
    cta_fx(sy, m, CT)
    groove(sy, m, CT + 0.45, dur - 0.1, 112, ch, lead=[784, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    return sy.master(m, reverb=0.14, fade=0.35, sub=0.4)
