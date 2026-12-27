SEED = 126


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    CD, B, RIP, C, TIP, CT = 2.6, 5.6, 6.9, 9.1, 11.4, 14.6
    ch = [(293.7, 370.0, 440.0), (246.9, 293.7, 370.0), (196.0, 246.9, 293.7), (220.0, 277.2, 329.6)]
    groove(sy, m, 0.0, CD - 0.05, 118, ch, lead=[880, 0, 740, 0, 587.3, 0, 740, 0])
    for t in (0.2, 2.1, 4.0, 9.2, 11.5, 13.2):                         # surf
        sy.put(m, sy.whoosh(1.6, 0.075, 0.55), t)
    for i in range(3):
        pop_fx(sy, m, 0.5 + i * 0.45, 520 + 90 * i, 0.13)
        ding(sy, m, CD + i, 0.10, (880.0 + 60 * i,))
        for j in range(4):
            sy.put(m, sy.tick(0.10, 1900 if j % 2 else 1500), CD + i + j * 0.25)
    pop_fx(sy, m, B + 0.03, 660, 0.14); ding(sy, m, B + 0.1, 0.09)
    groove(sy, m, B + 0.1, RIP - 0.1, 118, [ch[2]], amp=0.7, perc=False)
    stamp(sy, m, RIP, 0.36); sy.put(m, sy.whoosh(1.7, 0.19, 0.3), RIP + 0.05)
    for j, f in enumerate((440.0, 415.3, 392.0, 370.0, 349.2, 329.6)):
        sy.put(m, sy.tone(f, 0.26, 0.10, a=0.01, r=0.14, nh=12, tilt=0.9, vib=0.03, vib_rate=8, vib_delay=0), RIP + 0.15 + j * 0.27)
    ding(sy, m, C + 0.02, 0.12, (1174.7, 1480.0, 1760.0)); pop_fx(sy, m, C + 0.3, 700, 0.13)
    groove(sy, m, C + 0.2, CT, 118, ch, lead=[880, 0, 740, 0, 587.3, 0, 740, 0])
    sy.put(m, sy.whoosh(0.35, 0.13), TIP - 0.15)
    for i in range(3):
        pop_fx(sy, m, TIP + 0.3 + i * 0.62, 480 + 110 * i, 0.15); sy.put(m, sy.slap(0.12), TIP + 0.3 + i * 0.62)
    cta_fx(sy, m, CT)
    groove(sy, m, CT + 0.45, dur - 0.1, 112, ch, lead=[880, 0, 740, 0, 659.3, 0, 587.3, 0])
    return sy.master(m, reverb=0.14, fade=0.35, sub=0.4)
