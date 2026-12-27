SEED = 129


def voice(sy, m, t, fs, amp=0.13, step=0.11, nh=16):                  # cartoon mumble: one wah tone per syllable
    for j, f in enumerate(fs):
        sy.put(m, sy.tone(f, step * 0.85, amp, a=0.01, r=0.04, nh=nh, tilt=0.7, wah=(450 + 80 * (j % 3), 1500)), t + j * step)


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    YOU, FAR, SH, ANS, CT = 1.45, 3.9, 5.4, 7.2, 9.7
    ch = [(196.0, 246.9, 293.7), (164.8, 196.0, 246.9), (130.8, 164.8, 196.0), (146.8, 185.0, 220.0)]
    ch = [tuple(f * 1.5 for f in c) for c in ch]
    groove(sy, m, 0.0, FAR - 0.1, 116, ch, amp=0.8, lead=[587.3, 0, 740, 0, 880, 0, 740, 0])
    voice(sy, m, 0.12, (150, 165, 190, 240), 0.17, 0.13)              # how ya going?
    voice(sy, m, YOU + 0.25, (260, 280, 250, 270, 240, 230), 0.12)    # the long story
    voice(sy, m, YOU + 1.0, (280, 300, 260, 240), 0.12)
    voice(sy, m, YOU + 1.5, (270, 290, 300, 260, 250, 230, 240), 0.12)
    sy.put(m, sy.whoosh(0.9, 0.10), YOU + 0.1)
    for j in range(6):                                                # wind and crickets: nobody is listening
        sy.put(m, sy.squeak(0.05, 0.035, 3300, 3500), FAR + 0.1 + j * 0.09 + (0.35 if j > 2 else 0))
    sy.put(m, sy.whoosh(1.4, 0.12, 0.5), FAR); pop_fx(sy, m, FAR + 0.25, 640, 0.13)
    voice(sy, m, FAR + 0.55, (250, 260, 240, 230), 0.10)
    groove(sy, m, FAR + 0.1, SH - 0.1, 90, [ch[1]], amp=0.5, perc=False)
    sy.put(m, sy.tone(330, 0.75, 0.16, a=0.03, r=0.15, nh=20, tilt=0.6, vib=0.05, vib_rate=13, vib_delay=0, wah=(700, 1300)), SH + 0.55)
    groove(sy, m, SH, ANS - 0.1, 100, [ch[1], ch[2]], amp=0.6, perc=False, lead=[493.9, 0, 0, 587.3, 0, 0, 493.9, 0])
    sy.put(m, sy.whoosh(0.35, 0.13), ANS - 0.15); ding(sy, m, ANS + 0.05, 0.12, (1174.7, 1480.0, 1760.0))
    groove(sy, m, ANS + 0.1, CT, 126, ch, lead=[587.3, 740, 880, 0, 740, 587.3, 740, 0])
    voice(sy, m, ANS + 0.3, (290, 330, 0.01, 390), 0.12, 0.13)
    stamp(sy, m, ANS + 1.1, 0.38)
    for j in range(8):
        sy.put(m, sy.tick(0.05, 700), ANS + 0.1 + j * 0.285)
    cta_fx(sy, m, CT)
    groove(sy, m, CT + 0.45, dur - 0.1, 112, ch, lead=[880, 0, 740, 0, 587.3, 0, 493.9, 0])
    return sy.master(m, reverb=0.13, fade=0.35, sub=0.4)
