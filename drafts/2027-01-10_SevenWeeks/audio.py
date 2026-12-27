SEED = 110
BED = 0.40


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    a = lambda k: vo[k][0]  # noqa: E731
    ch = [(220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (261.6, 329.6, 392.0), (196.0, 246.9, 293.7)]
    groove(sy, m, 0.0, a("b09") - 0.15, 108, ch, lead=[440, 0, 0, 523.3, 0, 493.9, 0, 0])
    for j in range(7):
        pop_fx(sy, m, a("b02") + 0.1 + j * 0.16, 420 + 55 * j, 0.16)
    for t in (a("b03") + 0.25, a("b03") + 1.5):
        ding(sy, m, t, 0.12)
    sy.put(m, sy.squeak(0.4, 0.05), a("b04") + 0.15)
    stamp(sy, m, a("b04") + 1.85, 0.45)
    sy.put(m, sy.whoosh(0.35, 0.16), a("b05") - 0.15)
    for j in range(10):
        sy.put(m, sy.tick(0.10, 1300 + 90 * j), a("b05") + 1.2 + j * 0.075)
    pop_fx(sy, m, a("b06") + 0.1, 520, 0.2)
    sy.put(m, sy.whoosh(0.35, 0.16), a("b07") - 0.15)
    ding(sy, m, a("b07") + 0.75, 0.14)
    sy.put(m, sy.whoosh(0.35, 0.16), a("b08") - 0.15)
    stamp(sy, m, a("b08") + 1.2, 0.45)
    cta_fx(sy, m, a("b09") - 0.12)
    groove(sy, m, a("b09") + 0.3, dur - 0.1, 112, [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6)], lead=[784, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    return sy.master(m, reverb=0.12, fade=0.4, sub=0.4)
