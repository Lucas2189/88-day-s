SEED = 105
C1, D1, E1, F1, G1, A1 = 261.6, 293.7, 329.6, 349.2, 392.0, 440.0


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    # cheeky minor walk while Kevin is introduced
    groove(sy, m, 0.0, 3.75, 126, [(220.0, 261.6, 329.6), (196.0, 246.9, 293.7)], lead=[440, 0, 523.3, 0, 493.9, 0, 440, 415.3])
    for j in range(4):
        pop_fx(sy, m, 0.3 + j * 0.24, 700 + 60 * (j % 2), 0.05)      # waving leg
    for t, f in ((2.0, 330), (2.4, 392)):
        pop_fx(sy, m, t, f, 0.16)
    for j in range(16):                                                # tiny feet
        sy.put(m, sy.tick(0.05, 2400 + 500 * (j % 3)), 2.88 + j * 0.052)
    sy.put(m, sy.whoosh(0.8, 0.10), 2.9)
    sy.put(m, sy.scratch(0.10), 3.72)
    for f, d in ((880, 0.0), (1174, 0.1)):                            # both scream
        sy.put(m, sy.tone(f, 0.55, 0.10, a=0.02, r=0.1, nh=8, tilt=1.0, vib=0.03, vib_rate=11, vib_delay=0, glide=(f * 0.8, 0.3)), 3.86 + d)
    for j in range(18):
        sy.put(m, sy.tick(0.05, 2400 + 500 * (j % 3)), 4.35 + j * 0.045)
    sy.put(m, sy.whoosh(0.7, 0.12), 4.35)
    for j in range(2):                                                 # lullaby
        for i, f in enumerate((523.3, 659.3, 784.0)):
            sy.put(m, sy.bell(f, 0.06, 0.9), 5.5 + j * 0.72 + i * 0.18)
    ding(sy, m, 6.06, 0.06)
    cta_fx(sy, m, 7.0)
    groove(sy, m, 7.45, dur - 0.1, 112, [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6)], lead=[784, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    return sy.master(m, reverb=0.16, fade=0.35, sub=0.4)
