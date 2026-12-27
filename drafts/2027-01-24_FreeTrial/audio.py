SEED = 124
BED = 0.42


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    a = lambda k: vo[k][0]  # noqa: E731
    ch = [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7)]
    sy.put(m, sy.bell(1568, 0.10, 0.9), 0.02)                         # shop door
    groove(sy, m, 0.0, a("t02") - 0.1, 108, ch, amp=0.8, swing=0.12, lead=[523.3, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    stamp(sy, m, a("t01") + 1.76, 0.42)
    pop_fx(sy, m, a("t02") - 0.04, 420, 0.16); ding(sy, m, a("t02") + 0.1, 0.10, (880.0, 1108.7))
    groove(sy, m, a("t03") - 0.1, a("t06") - 0.15, 112, ch, amp=0.85, lead=[523.3, 0, 0, 587.3, 0, 659.3, 0, 0])
    for k in ("t03", "t04", "t05"):
        ding(sy, m, a(k) + 0.12, 0.12)
    for j in range(10):
        sy.put(m, sy.tick(0.10, 1900 if j % 2 else 1500), a("t05") + 0.5 + j * 0.24)
    groove(sy, m, a("t06") - 0.1, a("t07") - 0.15, 118, [ch[2], ch[3]], lead=[698.5, 0, 784, 0, 880, 0, 987.8, 0])
    for j in range(8):                                                # the paid part fills up
        ding(sy, m, a("t06") + 0.45 + j * 0.13, 0.06, (1318.5 + 90 * j,))
    ding(sy, m, a("t06") + 1.55, 0.15, (1568.0, 2093.0, 2637.0))
    groove(sy, m, a("t07") - 0.1, a("t09") - 0.15, 112, ch, amp=0.8, lead=[523.3, 0, 659.3, 0, 0, 587.3, 0, 0])
    pop_fx(sy, m, a("t07") + 1.35, 620, 0.16)
    cta_fx(sy, m, a("t09") - 0.12)
    groove(sy, m, a("t09") + 0.3, dur - 0.1, 112, ch, lead=[784, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    return sy.master(m, reverb=0.12, fade=0.4, sub=0.4)
