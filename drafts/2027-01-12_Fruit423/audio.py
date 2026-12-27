SEED = 112


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    ch = [(196.0, 246.9, 293.7), (261.6, 329.6, 392.0), (293.7, 370.0, 440.0), (261.6, 329.6, 392.0)]
    groove(sy, m, 0.0, 6.2, 124, ch, lead=[587.3, 0, 493.9, 587.3, 0, 659.3, 0, 493.9])
    for t in (0.1, 0.6, 1.1, 1.6):                                  # alarm on the bag
        sy.put(m, sy.tone(880, 0.10, 0.06, a=0.005, r=0.05, nh=6, tilt=1.0), t)
    for j in range(4):                                               # flies
        sy.put(m, sy.tone(310 + 40 * (j % 2), 0.34, 0.05, a=0.05, r=0.1, nh=18, tilt=0.6, vib=0.04, vib_rate=18, vib_delay=0), 2.6 + j * 0.38)
    sy.put(m, sy.snare(0.2), 4.45); ding(sy, m, 4.5, 0.13, (1568.0, 2093.0))
    sy.put(m, sy.squeak(0.5, 0.06), 5.7)
    pop_fx(sy, m, 5.95, 480, 0.15); pop_fx(sy, m, 6.5, 640, 0.15)
    sy.put(m, sy.slap(0.25), 6.7)
    groove(sy, m, 6.3, 7.9, 124, ch, amp=0.55, perc=False)
    for j in range(15):                                              # crunch
        sy.put(m, sy.snare(0.12 + 0.05 * (j % 3 == 0)), 8.05 + j * 0.12)
        sy.put(m, sy.slap(0.10), 8.09 + j * 0.12)
    groove(sy, m, 8.0, 9.8, 152, ch, amp=0.9, lead=[784, 880, 987.8, 880, 784, 659.3, 784, 987.8])
    stamp(sy, m, 10.16, 0.45); ding(sy, m, 10.25, 0.12)
    cta_fx(sy, m, 11.1)
    groove(sy, m, 11.55, dur - 0.1, 112, ch, lead=[784, 0, 659.3, 0, 587.3, 0, 493.9, 0])
    return sy.master(m, reverb=0.12, fade=0.35, sub=0.4)
