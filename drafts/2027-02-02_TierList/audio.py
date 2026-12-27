SEED = 133
T0, SD, HOLD = 1.5, 1.85, 1.15


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    CT = 11.7
    ch = [(220.0, 277.2, 329.6), (185.0, 220.0, 277.2), (146.8, 185.0, 220.0), (164.8, 207.7, 246.9)]
    groove(sy, m, 0.0, T0 + 4 * SD + HOLD, 122, ch, amp=0.85, lead=[659.3, 0, 554.4, 0, 440, 0, 554.4, 0])
    for k in range(5):
        t = T0 + k * SD
        sy.put(m, sy.whoosh(0.25, 0.10), t - 0.08); pop_fx(sy, m, t + 0.05, 520 + 50 * k, 0.14)
        sy.put(m, sy.whoosh(0.22, 0.13), t + HOLD - 0.02)
        stamp(sy, m, t + HOLD + 0.2, 0.40)
        if k < 2:
            buzz(sy, m, t + HOLD + 0.28, 0.09)
        elif k == 2:                                                  # Kevin cries
            for j, f in enumerate((415.3, 392.0, 370.0)):
                sy.put(m, sy.tone(f, 0.22, 0.09, a=0.02, r=0.1, nh=10, vib=0.04, vib_rate=8, vib_delay=0), t + HOLD + 0.3 + j * 0.2)
            for j in range(5):
                plop(sy, m, t + HOLD + 0.35 + j * 0.2, 0.08, 800 + 80 * (j % 3))
        elif k == 3:
            ding(sy, m, t + HOLD + 0.28, 0.07, (659.3, 587.3))
    W = T0 + 4 * SD + HOLD + 0.2
    ding(sy, m, W + 0.05, 0.14, (1108.7, 1318.5, 1661.2, 2217.5))
    for j in range(12):
        sy.put(m, sy.tick(0.07, 2200 + 250 * (j % 4)), W + 0.1 + j * 0.09)
    groove(sy, m, W, CT, 126, ch, lead=[880, 1108.7, 1318.5, 0, 1108.7, 880, 1108.7, 0])
    cta_fx(sy, m, CT)
    groove(sy, m, CT + 0.45, dur - 0.1, 112, ch, lead=[880, 0, 740, 0, 659.3, 0, 554.4, 0])
    return sy.master(m, reverb=0.14, fade=0.35, sub=0.4)
