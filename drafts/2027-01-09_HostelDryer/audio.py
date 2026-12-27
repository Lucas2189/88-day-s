SEED = 109


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    for j in range(3):                                             # tumbling
        sy.put(m, sy.timp(190, 0.12, 0.2, 14), j * 0.12)
    for j in range(2):                                             # end-of-cycle ding + door
        ding(sy, m, 0.05 + j * 0.14, 0.09, (1568.0, 2093.0))
    sy.put(m, sy.tick(0.16, 1100), 0.36)
    sy.put(m, sy.tone(300, 0.26, 0.05, a=0.02, r=0.05, nh=12, tilt=0.7, glide=(520, 0.02)), 0.38)
    groove(sy, m, 0.75, 5.1, 92, [(220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (146.8, 174.6, 220.0), (164.8, 207.7, 246.9)], amp=0.8,
           lead=[440, 0, 415.3, 0, 440, 0, 329.6, 0], swing=0.2)
    for t, f in ((0.7, 950), (1.45, 1100), (2.2, 850), (1.1, 1300), (1.85, 1500), (2.55, 1250), (3.4, 1000), (4.6, 1200)):
        plop(sy, m, t, 0.16, f)
    sy.put(m, sy.whoosh(0.3, 0.08), 3.0)
    pop_fx(sy, m, 3.36, 420, 0.10)
    n = int(0.55 * SR); tt = np.arange(n) / SR                      # burp
    f = 95 + 25 * np.sin(2 * np.pi * 3 * tt)
    ph = 2 * np.pi * np.cumsum(f) / SR
    saw = sum(np.sin(k * ph) / k ** 0.6 for k in range(1, 24)) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 31 * tt)))
    sy.put(m, 0.055 * saw * np.minimum(1, tt / 0.03) * np.minimum(1, (0.55 - tt) / 0.12), 3.77)
    t, k = 5.2, 0                                                  # spin cycle: rising whirr + groove
    n = int(2.5 * SR); tt = np.arange(n) / SR
    fr = 180 + 420 * np.clip(tt / 1.6, 0, 1)
    ph = 2 * np.pi * np.cumsum(fr) / SR
    sy.put(m, 0.05 * (np.sin(ph) + 0.4 * np.sin(2 * ph)) * (0.7 + 0.3 * np.sin(2 * np.pi * 17 * tt)) * np.minimum(1, tt / 0.2) * np.minimum(1, (2.5 - tt) / 0.2), t)
    ding(sy, m, 5.25, 0.07)
    groove(sy, m, 5.3, 7.7, 126, [(261.6, 329.6, 392.0), (196.0, 246.9, 392.0)], lead=[523.3, 0, 659.3, 0, 784, 0, 659.3, 0])
    cta_fx(sy, m, 7.8)
    groove(sy, m, 8.25, dur - 0.1, 112, [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6)], lead=[784, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    return sy.master(m, reverb=0.14, fade=0.35, sub=0.4)
