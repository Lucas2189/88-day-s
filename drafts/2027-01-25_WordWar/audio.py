SEED = 125


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    SW, PO, ME, CT = 2.4, 7.0, 11.6, 14.2
    ch = [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7)]
    groove(sy, m, 0.0, SW - 0.1, 132, ch, amp=0.8, lead=[784, 659.3, 784, 0, 880, 784, 659.3, 0])
    for i in range(9):                                                # the states argue
        sy.put(m, sy.tone((240, 310, 270, 350)[i % 4], 0.13, 0.10, a=0.01, r=0.05, nh=18, tilt=0.7, wah=(500, 1700)), 0.05 + i * 0.245)
    for a, st in ((SW, (0.9, 1.8, 2.05, 2.7)), (PO, (0.9, 2.0, 2.9))):
        sy.put(m, sy.whoosh(0.35, 0.13), a - 0.15); pop_fx(sy, m, a + 0.08, 480, 0.13)
        for j, d in enumerate(st):
            pop_fx(sy, m, a + d, 560 + 110 * j, 0.15); sy.put(m, sy.slap(0.12), a + d)
    groove(sy, m, SW + 0.1, PO - 0.1, 120, ch, lead=[659.3, 0, 784, 0, 880, 0, 784, 659.3])
    groove(sy, m, PO + 0.1, ME - 0.1, 120, ch, lead=[523.3, 0, 659.3, 0, 784, 0, 659.3, 587.3])
    sy.put(m, sy.whoosh(0.35, 0.13), ME - 0.15); ding(sy, m, ME + 0.05, 0.08, (1318.5, 1046.5))
    groove(sy, m, ME + 0.15, ME + 0.8, 120, [ch[0]], amp=0.6, perc=False)
    stamp(sy, m, ME + 1.02, 0.34)
    for j, f in enumerate((392.0, 370.0, 349.2, 329.6)):
        sy.put(m, sy.tone(f, 0.17 if j < 3 else 0.55, 0.11, a=0.01, r=0.12, nh=14, tilt=0.8, vib=0.03, vib_rate=7, vib_delay=0.08), ME + 1.12 + j * 0.2)
    cta_fx(sy, m, CT)
    groove(sy, m, CT + 0.45, dur - 0.1, 112, ch, lead=[784, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    return sy.master(m, reverb=0.13, fade=0.35, sub=0.4)
