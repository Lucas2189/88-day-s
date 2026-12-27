SEED = 119
BED = 0.42


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    a = lambda k: vo[k][0]  # noqa: E731
    ch = [(220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (146.8, 174.6, 220.0), (164.8, 207.7, 246.9)]
    for j in range(5):                                                # engine coughs
        sy.put(m, sy.slap(0.26 - 0.04 * j), 0.02 + j * 0.13)
        sy.put(m, sy.tone(150 - 9 * j, 0.10, 0.13, a=0.005, r=0.04, nh=16, tilt=0.6), 0.02 + j * 0.13)
    sy.put(m, sy.whoosh(1.4, 0.16, 0.2), 0.5)                         # steam
    groove(sy, m, 0.8, a("n3") - 0.1, 104, ch, amp=0.7, lead=[440, 0, 0, 523.3, 0, 493.9, 0, 0])
    pop_fx(sy, m, a("v01") + 1.62, 480, 0.13); pop_fx(sy, m, a("v01") + 1.78, 620, 0.13)
    for i, k in enumerate(("n3", "n2", "n1")):
        ding(sy, m, a(k) - 0.05, 0.10, (880.0 + 60 * i,))
        for j in range(3):
            sy.put(m, sy.tick(0.12, 1700), a(k) + j * 0.24)
    ding(sy, m, a("v03"), 0.15, (1046.5, 1318.5, 1568.0)); stamp(sy, m, a("v03") + 0.08, 0.25)
    groove(sy, m, a("v04") - 0.1, a("v07") - 0.15, 116, ch, amp=0.9, lead=[440, 0, 523.3, 0, 587.3, 0, 523.3, 0])
    sy.put(m, sy.whoosh(1.9, 0.20, 0.5), a("v04") + 1.6)              # search plane
    for d in (0.15, 0.75):
        pop_fx(sy, m, a("v04") + 1.72 + d, 560 + 200 * d, 0.13)
    pop_fx(sy, m, a("v05") + 0.1, 480, 0.13); ding(sy, m, a("v05") + 1.35, 0.10)
    pop_fx(sy, m, a("v05") + 1.8, 480, 0.13); ding(sy, m, a("v05") + 2.52, 0.10)
    for i in range(6):
        plop(sy, m, a("v06") + 0.1 + i * 0.11, 0.13, 700 + 50 * i)
    sy.put(m, sy.whoosh(0.3, 0.14), a("v06") + 1.85)
    for i in range(4):
        plop(sy, m, a("v06") + 1.95 + i * 0.09, 0.14, 1000 + 60 * i)
    cta_fx(sy, m, a("v07") - 0.12)
    groove(sy, m, a("v07") + 0.3, dur - 0.1, 112, [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6)], lead=[784, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    return sy.master(m, reverb=0.12, fade=0.4, sub=0.4)
