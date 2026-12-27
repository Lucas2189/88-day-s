SEED = 107


def music(sy, dur, vo):
    tail = 1.2                                                     # rendered past the end, then folded onto the start: no gap in the loop
    m = np.zeros(int((dur + tail) * SR))
    ch = [(196.0, 246.9, 293.7), (261.6, 329.6, 392.0), (293.7, 370.0, 440.0), (196.0, 246.9, 293.7)]
    groove(sy, m, 0.0, dur, 120, ch, lead=[392, 0, 493.9, 587.3, 0, 493.9, 0, 440])
    for k in range(5):
        t = (k * 1.4 - 0.28) % dur
        sy.put(m, sy.whoosh(0.2, 0.08), t)
        pop_fx(sy, m, t + 0.1, 440 + 50 * k, 0.15)
        ding(sy, m, t + 0.2, 0.05, (1046.5 + 90 * k, 1568.0))
        sy.put(m, sy.timp(170, 0.12, 0.2, 14), t + 1.36)
    y = sy.master(m, reverb=0.12, fade=0, sub=0.4)
    n = int(dur * SR)
    out = y[:n].copy()
    out[: len(y) - n] += y[n:]
    return out
