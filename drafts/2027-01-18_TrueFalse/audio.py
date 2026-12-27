SEED = 118
T0, RD, REV = 1.7, 3.5, 2.0


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    TQ = T0 + 4 * RD
    CT = TQ + 1.8
    ch = [(220.0, 277.2, 329.6), (185.0, 220.0, 277.2), (246.9, 293.7, 370.0), (207.7, 246.9, 329.6)]
    groove(sy, m, 0.0, T0, 124, ch, lead=[880, 0, 659.3, 0, 740, 0, 659.3, 554.4])
    for k in range(4):
        t = T0 + k * RD
        sy.put(m, sy.whoosh(0.3, 0.10), t - 0.12)
        pop_fx(sy, m, t + 0.14, 520 + 50 * k, 0.13)
        groove(sy, m, t + 0.2, t + REV - 0.1, 124, [ch[k]], amp=0.6, perc=False)
        for j in range(7):
            sy.put(m, sy.tick(0.06 + 0.010 * j, 1900 if j % 2 else 1500), t + 0.35 + j * 0.235)
        stamp(sy, m, t + REV + 0.14, 0.42)
        sy.put(m, sy.slap(0.16), t + REV + 0.02)
        ding(sy, m, t + REV + (0.55 if k == 3 else 0.27), 0.09, (1108.7, 1318.5, 1661.2))
    for j, f in enumerate((587.3, 554.4, 523.3)):                     # or are they?
        sy.put(m, sy.tone(f / 2, 0.24, 0.10, a=0.01, r=0.12, nh=12, vib=0.03, vib_rate=8, vib_delay=0), T0 + 3 * RD + REV + 0.6 + j * 0.24)
    sy.put(m, sy.tone(1500, 0.42, 0.07, a=0.01, r=0.04, nh=4, glide=(420, 0.4)), TQ)          # drop bear falls
    sy.put(m, sy.slap(0.34), TQ + 0.42); sy.put(m, sy.timp(150, 0.22, 0.3, 12), TQ + 0.42)
    pop_fx(sy, m, TQ + 0.62, 620, 0.13)
    groove(sy, m, TQ + 0.5, CT, 124, ch, lead=[880, 0, 1108.7, 0, 1318.5, 0, 1108.7, 0])
    cta_fx(sy, m, CT)
    groove(sy, m, CT + 0.45, dur - 0.1, 112, ch, lead=[880, 0, 740, 0, 659.3, 0, 554.4, 0])
    return sy.master(m, reverb=0.14, fade=0.35, sub=0.4)
