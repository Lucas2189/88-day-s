SEED = 215


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    BAN, OK, ASK, CT = 2.5, 5.9, 8.7, 11.5
    ch = [(293.7, 370.0, 440.0), (246.9, 293.7, 370.0), (392.0, 493.9, 587.3), (220.0, 277.2, 329.6)]
    groove(sy, m, 0.0, BAN - 0.1, 122, ch, lead=[587.3, 0, 740, 0, 659.3, 0, 587.3, 0])
    sy.put(m, sy.tone(988, 0.12, 0.12, a=0.004, r=0.03, nh=4, tilt=1.6, detune=(0,)), 0.12)      # terminal beep
    buzz(sy, m, 0.38, 0.14); pop_fx(sy, m, 0.72, 620, 0.12)
    sy.put(m, sy.whoosh(0.3, 0.12), BAN - 0.1); stamp(sy, m, BAN, 0.3)
    sy.put(m, sy.squeak(0.3, 0.07), BAN + 0.15); ding(sy, m, BAN + 0.62, 0.15, (1318.5, 1661.2, 2093.0))
    for i in range(3):
        pop_fx(sy, m, BAN + 0.78 + i * 0.32, 520 + 90 * i, 0.13); ding(sy, m, BAN + 0.86 + i * 0.32, 0.06)
    groove(sy, m, BAN + 0.2, OK - 0.1, 122, ch, lead=[740, 0, 880, 0, 1174.7, 0, 880, 0])
    sy.put(m, sy.whoosh(0.3, 0.12), OK - 0.1)
    for i in range(3):
        pop_fx(sy, m, OK + (0.12, 0.32, 0.82)[i], 460 + 80 * i, 0.13)
    groove(sy, m, OK, ASK - 0.1, 122, [ch[1], ch[3]], amp=0.85, lead=[587.3, 0, 0, 740, 0, 0, 659.3, 0])
    sy.put(m, sy.whoosh(0.3, 0.12), ASK - 0.1)
    for j, f in enumerate((240, 262, 250, 270, 290, 330)):                                       # cartoon mumble
        sy.put(m, sy.tone(f, 0.095, 0.13, a=0.01, r=0.04, nh=16, tilt=0.7, wah=(450 + 80 * (j % 3), 1500)), ASK + 0.2 + j * 0.13)
    groove(sy, m, ASK + 0.1, CT, 122, ch, amp=0.85)
    ding(sy, m, ASK + 1.36, 0.14, (1174.7, 1480.0, 1760.0))
    cta_fx(sy, m, CT)
    groove(sy, m, CT + 0.45, dur - 0.1, 112, ch, lead=[880, 0, 740, 0, 587.3, 0, 440, 0])
    return sy.master(m, reverb=0.13, fade=0.35, sub=0.4)
