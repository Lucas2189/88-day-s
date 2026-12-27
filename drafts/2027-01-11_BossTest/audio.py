SEED = 111
T0, RD, REV = 1.9, 3.95, 2.45


def mumble(sy, m, t, n=6, f=132):
    for j in range(n):
        sy.put(m, sy.tone(f + 16 * ((j * 7) % 3), 0.10, 0.10, a=0.01, r=0.05, nh=14, tilt=0.8, wah=(480, 1200)), t + j * 0.17)


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    TQ, CT = T0 + 4 * RD, T0 + 4 * RD + 1.6
    ch = [(196.0, 246.9, 293.7), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 349.2)]
    groove(sy, m, 0.0, T0, 120, ch, lead=[392, 0, 493.9, 0, 587.3, 493.9, 440, 0])
    mumble(sy, m, 0.1, 9)
    for k in range(4):
        t = T0 + k * RD
        sy.put(m, sy.whoosh(0.3, 0.10), t - 0.12)
        mumble(sy, m, t + 0.12)
        groove(sy, m, t + 0.2, t + REV - 0.1, 120, [ch[k]], amp=0.6, perc=False)
        for i in (0, 1):
            pop_fx(sy, m, t + 0.32 + 0.14 * i, 480 + 140 * i, 0.13)
        for j in range(8):
            sy.put(m, sy.tick(0.06 + 0.008 * j, 1900 if j % 2 else 1500), t + 0.5 + j * 0.244)
        ding(sy, m, t + REV + 0.03, 0.10, (1046.5, 1318.5, 1568.0))
        sy.put(m, sy.clap(0.10), t + REV + 0.1)
    for j in range(6):
        sy.put(m, sy.clap(0.07), TQ + 0.05 + j * 0.12)
    groove(sy, m, TQ, CT, 120, ch, lead=[784, 0, 987.8, 0, 1174.7, 0, 987.8, 0])
    cta_fx(sy, m, CT)
    groove(sy, m, CT + 0.45, dur - 0.1, 112, ch, lead=[784, 0, 659.3, 0, 587.3, 0, 493.9, 0])
    return sy.master(m, reverb=0.14, fade=0.35, sub=0.4)
