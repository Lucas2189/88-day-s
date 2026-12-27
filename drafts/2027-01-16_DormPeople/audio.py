SEED = 116
T0, D = 1.8, 1.9


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    b = [T0 + i * D for i in range(5)]; CT = b[4] + 2.7
    ch = [(220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7), (164.8, 196.0, 246.9)]
    groove(sy, m, 0.0, b[4], 104, ch, amp=0.85, swing=0.12, lead=[440, 0, 523.3, 0, 493.9, 0, 392, 0])
    for t in b:
        sy.put(m, sy.whoosh(0.35, 0.12), t - 0.08)
    for j in range(20):                                              # plastic bag
        sy.put(m, sy.snare(0.05 + 0.07 * (j % 4 == 0)), b[0] + 0.35 + j * 0.073)
        sy.put(m, sy.tick(0.05, 3200 - 90 * (j % 7)), b[0] + 0.38 + j * 0.073)
    for j in range(2):                                               # snore as a chainsaw
        sy.put(m, sy.tone(150 + 15 * j, 0.62, 0.16, a=0.08, r=0.12, nh=30, tilt=0.45, vib=0.10, vib_rate=26, vib_delay=0), b[1] + 0.35 + j * 0.78)
    for j in range(7):                                               # muffled voice on a call
        sy.put(m, sy.tone(250 + 40 * ((j * 5) % 3), 0.11, 0.10, a=0.01, r=0.05, nh=14, tilt=0.8, wah=(600, 1700)), b[2] + 0.38 + j * 0.13)
    ding(sy, m, b[2] + 1.05, 0.08)
    stamp(sy, m, b[3] + 0.89, 0.45)
    for j in range(24):                                              # calendar ticks
        sy.put(m, sy.tick(0.09, 1500 + 30 * j), b[4] + 0.15 + j * 1.35 / 25)
    groove(sy, m, b[4], CT, 112, [(261.6, 329.6, 392.0), (196.0, 246.9, 293.7)], lead=[523.3, 0, 659.3, 0, 784, 0, 880, 0])
    ding(sy, m, b[4] + 1.78, 0.12, (1046.5, 1318.5, 1568.0))
    cta_fx(sy, m, CT)
    groove(sy, m, CT + 0.45, dur - 0.1, 112, [(261.6, 329.6, 392.0), (196.0, 246.9, 293.7)], lead=[784, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    return sy.master(m, reverb=0.16, fade=0.35, sub=0.4)
