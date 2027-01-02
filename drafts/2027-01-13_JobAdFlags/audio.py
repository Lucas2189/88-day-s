SEED = 213
T0, RD, REV = 1.75, 2.95, 1.75
GOOD = (0, 1, 0, 1, 0)


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    TQ = T0 + 5 * RD
    CT = TQ + 1.5
    ch = [(246.9, 311.1, 370.0), (329.6, 415.3, 493.9), (277.2, 329.6, 415.3), (370.0, 466.2, 554.4), (246.9, 311.1, 370.0)]
    groove(sy, m, 0.0, T0, 126, ch, lead=[740, 0, 622.3, 740, 0, 932.3, 0, 740])
    for j in range(4):
        sy.put(m, sy.whoosh(0.22, 0.07), 0.1 + j * 0.4)               # flags flapping
    for k in range(5):
        t = T0 + k * RD
        sy.put(m, sy.whoosh(0.28, 0.10), t - 0.1)
        ding(sy, m, t + 0.16, 0.09, (1174.7, 1568.0))                 # text message
        groove(sy, m, t + 0.2, t + REV - 0.1, 126, [ch[k]], amp=0.6, perc=False)
        for j in range(6):
            sy.put(m, sy.tick(0.07 + 0.012 * j, 1900 if j % 2 else 1500), t + 0.35 + j * 0.235)
        if GOOD[k]:
            ding(sy, m, t + REV + 0.02, 0.14, (1174.7, 1480.0, 1760.0))
        else:
            buzz(sy, m, t + REV + 0.02, 0.15)
        stamp(sy, m, t + REV, 0.22); pop_fx(sy, m, t + REV + 0.12, 560, 0.10)
    for i in range(6):
        pop_fx(sy, m, TQ + 0.05 + i * 0.06, 440 + 70 * i, 0.10)
    groove(sy, m, TQ + 0.1, CT, 126, ch, lead=[740, 0, 932.3, 0, 1108.7, 0, 932.3, 0])
    cta_fx(sy, m, CT)
    groove(sy, m, CT + 0.45, dur - 0.1, 112, ch, lead=[987.8, 0, 932.3, 0, 740, 0, 622.3, 0])
    return sy.master(m, reverb=0.13, fade=0.35, sub=0.4)
