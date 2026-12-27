SEED = 130


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    TR, EYE, CT = (1.6, 3.4, 5.2, 7.0), 9.0, 10.6
    ch = [(220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7), (164.8, 207.7, 246.9)]
    for t in (0.04, 0.42):                                            # reception bell
        sy.put(m, sy.bell(2093.0, 0.13, 0.9), t)
    groove(sy, m, 0.0, EYE - 0.1, 124, ch, amp=0.85, lead=[440, 0, 523.3, 0, 659.3, 0, 523.3, 493.9])
    for i, t in enumerate(TR):
        sy.put(m, sy.whoosh(0.32, 0.13), t - 0.14); stamp(sy, m, t + 0.03, 0.24); pop_fx(sy, m, t + 0.1, 500 + 80 * i, 0.10)
    for j in range(7):                                                # slurp
        sy.put(m, sy.squeak(0.16, 0.05, 700 + 60 * (j % 2), 1300), TR[0] + 0.25 + j * 0.2)
    for i in range(9):                                                # nine alarms
        for j in range(3):
            sy.put(m, sy.tone(1180 + 70 * i, 0.055, 0.05, a=0.003, r=0.02, nh=5, detune=(0,)), TR[1] + 0.1 + i * 0.09 + j * 0.36)
    for j in range(12):                                               # neighbour's speaker, then peace
        sy.put(m, sy.clap(0.10), TR[2] + 0.1 + j * 0.15)
        sy.put(m, sy.tone((330, 392, 440, 392)[j % 4], 0.10, 0.09, a=0.004, r=0.04, nh=22, tilt=0.5), TR[2] + 0.1 + j * 0.15)
    sy.put(m, sy.scratch(0.20), TR[3] + 0.62); ding(sy, m, TR[3] + 0.8, 0.13, (1046.5, 1318.5, 1568.0))
    for j in range(26):                                               # campfire
        sy.put(m, sy.tick(0.05 + 0.04 * ((j * 5) % 3), 900 + 260 * ((j * 7) % 5)), EYE + 0.05 + j * 0.06 + 0.02 * ((j * 3) % 4))
    for f, t in ((220.0, 0.0), (261.6, 0.0), (207.7, 0.62), (246.9, 0.62)):
        sy.put(m, sy.tone(f * 1.5, 0.7, 0.06, a=0.08, r=0.3, nh=8, vib=0.02, vib_rate=5, vib_delay=0.1), EYE + t)
    cta_fx(sy, m, CT)
    groove(sy, m, CT + 0.45, dur - 0.1, 112, [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6)], lead=[784, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    return sy.master(m, reverb=0.14, fade=0.35, sub=0.4)
