SEED = 211
BED = 0.42


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    a = lambda k: vo[k][0]  # noqa: E731
    ch = [(196.0, 246.9, 293.7), (261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (146.8, 220.0, 293.7)]
    ch = [tuple(f * 1.5 for f in c) for c in ch]
    groove(sy, m, 0.0, a("p02") - 0.1, 118, ch, lead=[587.3, 0, 740, 0, 880, 740, 587.3, 0])
    for k in (0.05, 1.9):                                             # old bell phone
        for j in range(12):
            sy.put(m, sy.bell(1480 if j % 2 else 1760, 0.07, 0.16), k + j * 0.055)
    pop_fx(sy, m, 2.95, 660, 0.14)
    sy.put(m, sy.whoosh(0.3, 0.10), a("p02") - 0.2); stamp(sy, m, a("p02") - 0.02, 0.22)
    groove(sy, m, a("p02") - 0.1, a("p05") - 0.1, 118, ch, lead=[587.3, 0, 0, 740, 0, 0, 659.3, 0])
    keys = (941, 697, 852, 770, 697, 852, 941, 770, 697, 852, 697, 697)
    for j, f in enumerate(keys):                                      # dial tones
        sy.put(m, sy.tone(f, 0.12, 0.09, a=0.004, r=0.03, nh=2, tilt=2, detune=(0,)), a("p03") + 0.25 + j * 0.2)
    ding(sy, m, a("p04"), 0.10); pop_fx(sy, m, a("p04") + 0.5, 560, 0.12)
    groove(sy, m, a("p05") - 0.1, a("p06") - 0.1, 118, ch, lead=[740, 0, 880, 0, 987.8, 0, 880, 0])
    pop_fx(sy, m, a("p05") + 0.1, 520, 0.12); pop_fx(sy, m, a("p05") + 0.2, 640, 0.10); pop_fx(sy, m, a("p05") + 1.25, 760, 0.12)
    sy.put(m, sy.whoosh(1.1, 0.16), a("p06") - 0.1)                   # the bus pulls in
    for f in (311.1, 392.0):
        sy.put(m, sy.tone(f, 0.28, 0.10, a=0.01, r=0.08, nh=14, tilt=0.8), a("p06") + 1.05)
    groove(sy, m, a("p06") + 0.3, a("p07") - 0.15, 118, ch, amp=0.8)
    cta_fx(sy, m, a("p07") - 0.1)
    groove(sy, m, a("p07") + 0.4, dur - 0.1, 112, ch[:2], lead=[880, 0, 740, 0, 587.3, 0, 493.9, 0])
    return sy.master(m, reverb=0.12, fade=0.4, sub=0.4)
