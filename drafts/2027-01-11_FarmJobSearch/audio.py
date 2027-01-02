SEED = 311
BED = 0.42


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    a = lambda k: vo[k][0]  # noqa: E731
    ch = [(196.0, 246.9, 293.7), (261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (146.8, 220.0, 293.7)]
    ch = [tuple(f * 1.5 for f in c) for c in ch]
    keys = lambda t0, n, st: [pop_fx(sy, m, t0 + j * st, 900 + 60 * (j % 3), 0.06) for j in range(n)]  # noqa: E731
    groove(sy, m, 0.0, a("p02") - 0.15, 116, ch, lead=[587.3, 0, 740, 0, 880, 740, 587.3, 0])
    for k in (0.15, 0.55, 0.95):                                      # wobbling planks
        sy.put(m, sy.squeak(0.16, 0.05, 1500, 1900), k)
    stamp(sy, m, 2.05, 0.22); ding(sy, m, 2.1, 0.12)
    sy.put(m, sy.whoosh(0.3, 0.10), a("p02") - 0.25)
    groove(sy, m, a("p02") - 0.1, a("p05") - 0.2, 116, ch, lead=[587.3, 0, 0, 740, 0, 0, 659.3, 0])
    keys(a("p02") + 0.05, 12, 0.07); pop_fx(sy, m, a("p02") + 0.95, 620, 0.12); pop_fx(sy, m, a("p02") + 1.15, 760, 0.12)
    sy.put(m, sy.whoosh(0.25, 0.08), a("p03") - 0.25); keys(a("p03") + 0.55, 7, 0.09)
    sy.put(m, sy.whoosh(0.25, 0.08), a("p04") - 0.25); keys(a("p04") + 0.7, 3, 0.1)
    pop_fx(sy, m, a("p04") + 1.15, 560, 0.10); ding(sy, m, a("p04") + 2.1, 0.12)
    groove(sy, m, a("p05") - 0.15, a("p06") - 0.15, 116, ch, lead=[740, 0, 880, 0, 987.8, 0, 880, 0])
    pop_fx(sy, m, a("p05") + 0.2, 480, 0.15); pop_fx(sy, m, a("p05") + 0.55, 640, 0.11); pop_fx(sy, m, a("p05") + 0.77, 760, 0.11)
    sy.put(m, sy.whoosh(0.3, 0.10), a("p06") - 0.25)
    groove(sy, m, a("p06") - 0.1, a("p08") - 0.15, 116, [ch[2], ch[3]], amp=0.8)
    stamp(sy, m, a("p06") + 2.05, 0.25)
    for d, f in ((0.25, 620), (0.95, 740), (1.5, 880)):
        pop_fx(sy, m, a("p07") + d, f, 0.12)
    cta_fx(sy, m, a("p08") - 0.1)
    groove(sy, m, a("p08") + 0.4, dur - 0.1, 112, ch[:2], lead=[880, 0, 740, 0, 587.3, 0, 493.9, 0])
    return sy.master(m, reverb=0.12, fade=0.4, sub=0.4)
