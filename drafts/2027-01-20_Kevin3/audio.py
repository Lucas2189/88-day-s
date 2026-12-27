SEED = 120


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    ch = [(220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7), (164.8, 207.7, 246.9)]
    groove(sy, m, 0.0, 3.95, 126, ch, amp=0.8, lead=[440, 0, 523.3, 0, 659.3, 0, 523.3, 493.9])
    for j in range(17):                                               # four markers at work
        sy.put(m, sy.scratch(0.10 + 0.03 * (j % 3)), 0.05 + j * 0.122)
    for i in range(3):                                                # day 85, 86, 87
        t = 2.15 + i * 0.58
        pop_fx(sy, m, t, 440 + 110 * i, 0.15); sy.put(m, sy.scratch(0.16), t + 0.1)
    for r in range(3):                                                # sponge, one squeak per row
        t = 4.03 + r * 0.42
        sy.put(m, sy.squeak(0.19, 0.075, 1500 + 200 * r, 2300), t); sy.put(m, sy.squeak(0.17, 0.065, 2200, 1500 + 150 * r), t + 0.2)
        sy.put(m, sy.whoosh(0.36, 0.09), t)
    for j, f in enumerate((392.0, 370.0, 349.2, 311.1)):              # back to day 1
        sy.put(m, sy.tone(f, 0.26 if j < 3 else 0.7, 0.11, a=0.01, r=0.14, nh=12, tilt=0.9, vib=0.025, vib_rate=7, vib_delay=0.1), 5.47 + j * 0.27)
    stamp(sy, m, 5.6, 0.25)
    sy.put(m, sy.whoosh(0.3, 0.14), 6.65)
    for j in range(8):                                                # tears
        plop(sy, m, 7.0 + j * 0.16, 0.10, 760 + 90 * ((j * 3) % 5))
    for j, f in enumerate((329.6, 311.1, 293.7)):
        sy.put(m, sy.tone(f, 0.5, 0.07, a=0.05, r=0.2, nh=10, vib=0.03, vib_rate=6, vib_delay=0), 6.85 + j * 0.45)
    cta_fx(sy, m, 8.35)
    groove(sy, m, 8.8, dur - 0.1, 112, [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6)], lead=[784, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    return sy.master(m, reverb=0.14, fade=0.35, sub=0.4)
