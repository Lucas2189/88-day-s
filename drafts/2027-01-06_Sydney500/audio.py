SEED = 106
BED = 0.42


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    a = lambda k: vo[k][0]  # noqa: E731
    ch = [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7)]
    groove(sy, m, 0.0, a("a05") - 0.1, 116, ch, lead=[523.3, 0, 0, 587.3, 659.3, 0, 0, 0])
    sy.put(m, sy.whoosh(1.4, 0.14), 0.1)
    sy.put(m, sy.whoosh(0.7, 0.16), a("a02") - 0.15)
    for j in range(9):
        sy.put(m, sy.timp(200, 0.09, 0.12, 18), a("a02") + 0.8 + j * 0.2)
    for k, d in (("a02", 1.45), ("a03", 1.35), ("a04", 0.7)):         # cash register
        t = a(k) + d
        sy.put(m, sy.snare(0.22), t); ding(sy, m, t + 0.06, 0.16, (1568.0, 2093.0))
        for j in range(5):
            sy.put(m, sy.tick(0.10, 2300 - 160 * j), t + 0.18 + j * 0.07)
    for i, f in enumerate((392.0, 370.0, 349.2, 329.6)):              # broke
        sy.put(m, sy.tone(f, 0.2 if i < 3 else 0.6, 0.16, a=0.02, r=0.1, nh=16, tilt=0.85, vib=0.02 * (i == 3), wah=(380, 1300)), a("a05") + 0.2 + i * 0.24)
    groove(sy, m, a("a06") - 0.1, a("a09") - 0.1, 116, ch, lead=[784, 0, 659.3, 0, 880, 0, 784, 0])
    stamp(sy, m, a("a06") + 2.45, 0.5)
    ding(sy, m, a("a06") + 2.6, 0.14)
    for j in range(8):
        sy.put(m, sy.tick(0.09, 1700), a("a07") + 0.3 + j * 0.16)
    cta_fx(sy, m, a("a09") - 0.12)
    groove(sy, m, a("a09") + 0.3, dur - 0.1, 112, ch[:2], lead=[784, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    return sy.master(m, reverb=0.12, fade=0.4, sub=0.4)
