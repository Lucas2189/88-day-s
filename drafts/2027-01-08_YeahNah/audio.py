SEED = 108


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    ch = [(196.0, 246.9, 293.7), (261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (293.7, 370.0, 440.0)]
    groove(sy, m, 0.0, 10.9, 104, ch, amp=0.8, lead=[392, 0, 0, 440, 0, 493.9, 0, 0], swing=0.25)

    def talk(t, base, notes, amp=0.14):
        for j, (f, d) in enumerate(notes):
            sy.put(m, sy.tone(base * f, d, amp, a=0.015, r=0.05, nh=18, tilt=0.75, wah=(420, 1250), glide=(base * f * 0.9, 0.03)), t)
            t += d + 0.05
    talk(0.35, 118, [(1.2, .2), (.9, .28)]); talk(1.05, 118, [(.9, .2), (1.25, .28)])
    for k, t in enumerate((2.1, 5.0, 7.9)):
        pop_fx(sy, m, t + 0.04, 520, 0.12)
        talk(t + 0.12, 205, [(1, .08), (1.1, .08), (1, .09), (1.12, .08), (1.35, .14)], 0.08)
        pop_fx(sy, m, t + 0.92, 360, 0.12)
        if k == 0:
            talk(t + 0.98, 118, [(1.2, .18), (.85, .3)])
        elif k == 1:
            talk(t + 0.98, 118, [(.9, .18), (1.3, .3)])
        else:
            talk(t + 0.98, 118, [(1.15, .24), (.85, .28), (1.3, .34)])
        ts = t + (2.25 if k == 2 else 1.75) + 0.1
        stamp(sy, m, ts, 0.34)
        (buzz if k == 0 else ding)(sy, m, ts + 0.12)
        if k == 2:
            for i, f in enumerate((392.0, 370.0, 349.2, 311.1)):
                sy.put(m, sy.tone(f, 0.13 if i < 3 else 0.35, 0.08, a=0.02, r=0.08, nh=14, tilt=0.9, vib=0.02 * (i == 3), wah=(380, 1200)), ts + 0.12 + i * 0.15)
    cta_fx(sy, m, 11.0)
    groove(sy, m, 11.45, dur - 0.1, 112, [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6)], lead=[784, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    return sy.master(m, reverb=0.14, fade=0.35, sub=0.4)
