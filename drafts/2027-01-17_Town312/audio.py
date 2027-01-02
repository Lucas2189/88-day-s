SEED = 217


def voice(sy, m, t, fs, amp=0.14, step=0.12, nh=16):                  # cartoon mumble
    for j, f in enumerate(fs):
        sy.put(m, sy.tone(f, step * 0.85, amp, a=0.01, r=0.04, nh=nh, tilt=0.7, wah=(450 + 80 * (j % 3), 1500)), t + j * step)


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    SHOP, HOW, PUB, SIGN, N313, CT = 2.3, 4.0, 5.5, 8.3, 9.35, 11.2
    ch = [(196.0, 246.9, 293.7), (220.0, 261.6, 329.6), (261.6, 329.6, 392.0), (146.8, 185.0, 220.0)]
    ch = [tuple(f * 1.5 for f in c) for c in ch]
    groove(sy, m, 0.0, SHOP - 0.1, 112, ch, lead=[587.3, 0, 740, 587.3, 0, 880, 0, 740])
    sy.put(m, sy.whoosh(1.3, 0.14), 0.0)                              # the van pulls in
    for f in (349.2, 440.0):
        sy.put(m, sy.tone(f, 0.16, 0.09, a=0.01, r=0.05, nh=14, tilt=0.8), 1.5); sy.put(m, sy.tone(f, 0.16, 0.09, a=0.01, r=0.05, nh=14, tilt=0.8), 1.72)
    ding(sy, m, SHOP - 0.02, 0.14, (1568.0, 1174.7))                  # shop bell
    groove(sy, m, SHOP + 0.1, HOW - 0.1, 112, ch, amp=0.75, perc=False)
    voice(sy, m, SHOP + 0.3, (300, 330, 280, 300, 340, 360, 320, 380, 300), 0.14)
    sy.put(m, sy.whoosh(0.2, 0.1), HOW - 0.05); voice(sy, m, HOW + 0.12, (210, 320), 0.15, 0.16)
    for j in range(4):                                                # awkward silence
        sy.put(m, sy.squeak(0.05, 0.03, 3300, 3500), HOW + 0.6 + j * 0.12)
    sy.put(m, sy.whoosh(0.3, 0.12), PUB - 0.12)
    groove(sy, m, PUB, SIGN - 0.1, 112, [ch[1], ch[3]], amp=0.8, lead=[659.3, 0, 587.3, 0, 493.9, 0, 440, 0])
    voice(sy, m, PUB + 0.25, (150, 165, 150, 175, 190, 160), 0.17, 0.14)
    voice(sy, m, PUB + 1.5, (230, 260, 0.01, 290), 0.15, 0.14); buzz(sy, m, PUB + 2.05, 0.09)
    sy.put(m, sy.whoosh(0.3, 0.12), SIGN - 0.12)
    for j in range(4):                                                # brush strokes
        sy.put(m, sy.whoosh(0.16, 0.12), SIGN + 0.35 + j * 0.17)
    ding(sy, m, N313, 0.17, (1174.7, 1480.0, 1760.0)); stamp(sy, m, N313, 0.25)
    groove(sy, m, SIGN + 0.1, N313 - 0.1, 112, [ch[0]], amp=0.5, perc=False)
    groove(sy, m, N313 + 0.1, CT, 122, ch, lead=[587.3, 740, 880, 0, 1174.7, 0, 880, 0])
    cta_fx(sy, m, CT)
    groove(sy, m, CT + 0.45, dur - 0.1, 112, ch, lead=[880, 0, 740, 0, 587.3, 0, 493.9, 0])
    return sy.master(m, reverb=0.13, fade=0.35, sub=0.4)
