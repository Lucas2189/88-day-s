SEED = 127
BED = 0.40


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    a = lambda k: vo[k][0]  # noqa: E731
    ch = [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7)]
    mi = [(220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (146.8, 174.6, 220.0), (164.8, 207.7, 246.9)]
    ding(sy, m, 0.02, 0.10, (1318.5, 1568.0))
    groove(sy, m, 0.05, a("v03") - 0.2, 116, ch, lead=[659.3, 0, 784, 0, 659.3, 587.3, 523.3, 0])
    for t in (0.55, 2.35):                                            # $2, $5,000
        ding(sy, m, a("v01") + t, 0.09, (1760.0, 2217.5))
    pop_fx(sy, m, a("v02") + 0.15, 480, 0.14); sy.put(m, sy.scratch(0.12), a("v02") + 1.9)
    pop_fx(sy, m, a("v02") + 2.35, 700, 0.13); buzz(sy, m, a("v02") + 2.7, 0.07)
    groove(sy, m, a("v03") - 0.1, a("v05") - 0.2, 104, mi, amp=0.8, lead=[440, 0, 0, 523.3, 0, 493.9, 0, 0])
    for i in range(12):                                               # chain
        sy.put(m, sy.tick(0.10, 2300 + 200 * (i % 3)), a("v03") - 0.1 + i * 0.042)
    stamp(sy, m, a("v03") + 0.42, 0.28)
    sy.put(m, sy.tone(116, 2.6, 0.10, a=0.2, r=0.4, nh=20, tilt=0.6, vib=0.02, vib_rate=11, vib_delay=0), a("v04") + 1.0)   # tow truck
    for i in range(3):
        sy.put(m, sy.tone(880, 0.16, 0.05, a=0.01, r=0.05, nh=4), a("v04") + 1.05 + i * 0.42)
    pop_fx(sy, m, a("v4b"), 620, 0.12); stamp(sy, m, a("v4b") + 0.45, 0.32)
    groove(sy, m, a("v05") - 0.1, a("v06") - 0.15, 116, ch, lead=[784, 0, 880, 0, 784, 659.3, 0, 0])
    for d in (0.3, 1.35):
        pop_fx(sy, m, a("v05") + d, 480 + 120 * d, 0.13); ding(sy, m, a("v05") + d + 0.5, 0.10)
    cta_fx(sy, m, a("v06") - 0.12)
    groove(sy, m, a("v06") + 0.3, dur - 0.1, 112, ch, lead=[784, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    return sy.master(m, reverb=0.12, fade=0.4, sub=0.4)
