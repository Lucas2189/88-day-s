SEED = 121


def music(sy, dur, vo):
    tail = 1.2                                                     # rendered past the end, then folded onto the start: no gap in the loop
    m = np.zeros(int((dur + tail) * SR))
    ch = [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7)]
    groove(sy, m, 0.0, dur, 120 * 14 / 14, ch, lead=[523.3, 0, 659.3, 784, 0, 659.3, 0, 587.3])
    for j in range(56):                                               # sizzle
        sy.put(m, sy.tick(0.018 + 0.012 * ((j * 7) % 4), 2600 + 300 * ((j * 5) % 6)), j * 0.125 + 0.03 * ((j * 3) % 4))
    for i in range(5):
        pop_fx(sy, m, i * 1.4 + 0.01, 520 + 60 * i, 0.12)
    for t, a in ((2.55, 0.05), (2.95, 0.06), (3.42, 0.07), (3.72, 0.05)):   # gull
        sy.put(m, sy.squeak(0.22, a, 1350, 2050), t)
    sy.put(m, sy.whoosh(0.5, 0.16), 2.95); sy.put(m, sy.slap(0.26), 3.3); sy.put(m, sy.whoosh(0.5, 0.12), 3.45)
    sy.put(m, sy.tone(330, 0.26, 0.13, a=0.01, r=0.1, nh=16, tilt=0.7, wah=(500, 1500)), 3.58)  # oi!
    sy.put(m, sy.whoosh(0.4, 0.10), 5.4); sy.put(m, sy.slap(0.16), 5.88)
    y = sy.master(m, reverb=0.12, fade=0, sub=0.4)
    n = int(dur * SR)
    out = y[:n].copy()
    out[: len(y) - n] += y[n:]
    return out
