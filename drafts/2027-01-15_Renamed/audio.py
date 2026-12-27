SEED = 115
T0, D = 2.0, 1.3


def squeaky(sy, m, t, n=3, d=0.07):                                  # marker strokes
    for j in range(n):
        sy.put(m, sy.squeak(d, 0.06), t + j * d)


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    TY = T0 + 4 * D; TR = TY + 2.0; CT = TR + 2.3
    ch = [(196.0, 246.9, 293.7), (261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (293.7, 370.0, 440.0)]
    groove(sy, m, 0.0, TY, 132, ch, lead=[587.3, 0, 587.3, 659.3, 0, 493.9, 0, 440])
    squeaky(sy, m, 0.38, 8)
    for k in range(5):
        t = T0 + k * D; s = 0.75 if k == 4 else 0.38; w = 1.1 if k == 4 else 0.62
        sy.put(m, sy.whoosh(0.25, 0.10), t - 0.1)
        sy.put(m, sy.slap(0.12), t + 0.16)
        squeaky(sy, m, t + s, 3); squeaky(sy, m, t + w, 4)
        ding(sy, m, t + w + 0.06, 0.09, (1046.5, 1318.5) if k < 4 else (784.0, 1046.5, 1318.5))
    stamp(sy, m, TY + 1.59, 0.45)
    groove(sy, m, TY + 1.7, CT, 132, ch, lead=[784, 0, 659.3, 0, 587.3, 0, 659.3, 0])
    for i in range(3):
        pop_fx(sy, m, TR + 0.47 + i * 0.35, 480 + 120 * i, 0.15)
    pop_fx(sy, m, TR + 1.52, 900, 0.12)
    cta_fx(sy, m, CT)
    groove(sy, m, CT + 0.45, dur - 0.1, 112, ch, lead=[784, 0, 659.3, 0, 587.3, 0, 493.9, 0])
    return sy.master(m, reverb=0.12, fade=0.35, sub=0.4)
