SEED = 214


def music(sy, dur, vo):
    tail = 1.2                                                        # folded onto the start: no gap in the loop
    m = np.zeros(int((dur + tail) * SR))
    ch = [(261.6, 329.6, 392.0), (220.0, 277.2, 329.6), (293.7, 349.2, 440.0), (196.0, 246.9, 293.7)]
    groove(sy, m, 0.0, dur, 120, ch, lead=[784, 659.3, 0, 784, 1046.5, 0, 880, 0])
    for j in range(int(dur * 7.5)):                                   # reels
        sy.put(m, sy.tick(0.045, 1300 + 140 * (j % 4)), j / 7.5)
    for k in range(4):                                                # lever, then a little jackpot
        t = k * 2.0
        sy.put(m, sy.whoosh(0.26, 0.13), t); stamp(sy, m, t + 0.24, 0.2)
        for i, f in enumerate((1046.5, 1318.5, 1568.0, 2093.0)):
            sy.put(m, sy.bell(f, 0.06, 0.35), t + 0.75 + i * 0.09)
    y = sy.master(m, reverb=0.10, fade=0, sub=0.4)
    n = int(dur * SR)
    out = y[:n].copy()
    out[: len(y) - n] += y[n:]
    return out
