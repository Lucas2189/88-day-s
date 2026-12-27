SEED = 128


def music(sy, dur, vo):
    tail = 1.2                                                     # folded onto the start: no gap in the loop
    m = np.zeros(int((dur + tail) * SR))
    ch = [(220.0, 277.2, 329.6), (185.0, 220.0, 277.2), (146.8, 220.0, 293.7), (164.8, 246.9, 329.6)]
    groove(sy, m, 0.0, dur, 120, ch, lead=[659.3, 0, 554.4, 659.3, 0, 740, 0, 554.4])
    for t in (1.15, 2.3, 3.45, 6.65):                                 # typing, then "sent"
        for j in range(5):
            sy.put(m, sy.tick(0.07, 1500 + 160 * ((j * 3) % 4)), t - 0.45 + j * 0.085)
        sy.put(m, sy.whoosh(0.22, 0.10), t - 0.04); pop_fx(sy, m, t, 760, 0.15)
    for j in range(5):                                                # the boss is typing
        plop(sy, m, 4.4 + j * 0.13, 0.05, 500 + 40 * (j % 2))
    ding(sy, m, 5.05, 0.13, (1108.7, 1318.5, 1661.2))
    sy.put(m, sy.whoosh(0.45, 0.13), 6.15)
    y = sy.master(m, reverb=0.12, fade=0, sub=0.4)
    n = int(dur * SR)
    out = y[:n].copy()
    out[: len(y) - n] += y[n:]
    return out
