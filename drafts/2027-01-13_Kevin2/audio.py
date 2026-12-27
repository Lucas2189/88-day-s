SEED = 113


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    ch = [(220.0, 261.6, 329.6), (196.0, 246.9, 293.7)]
    groove(sy, m, 0.0, 1.72, 126, ch, lead=[440, 0, 523.3, 0, 493.9, 0, 440, 415.3])
    sy.put(m, sy.squeak(0.4, 0.04), 1.2)
    sy.put(m, sy.slap(0.3), 1.78); sy.put(m, sy.whoosh(0.25, 0.12), 1.65)
    for i, f in enumerate((392.0, 523.3)):                       # g'day
        sy.put(m, sy.tone(f / 2, 0.2, 0.12, a=0.01, r=0.08, nh=14, tilt=0.8, wah=(400, 1400)), 2.12 + i * 0.2)
    sy.put(m, sy.tone(880, 0.7, 0.10, a=0.02, r=0.12, nh=8, tilt=1.0, vib=0.03, vib_rate=11, vib_delay=0, glide=(700, 0.3)), 2.5)
    sy.put(m, sy.squeak(0.5, 0.05), 2.0)
    groove(sy, m, 3.7, 9.0, 126, ch, amp=0.8, lead=[440, 0, 0, 392, 440, 0, 523.3, 0])
    for t in (3.72, 4.42):
        buzz(sy, m, t, 0.08)
    for j in range(11):                                          # indicator tick-tock
        sy.put(m, sy.tick(0.14, 2100 if j % 2 else 1500), 5.4 + j * 0.192)
    for t in (5.32, 6.02, 6.72):
        pop_fx(sy, m, t, 520, 0.13)
    ding(sy, m, 7.45, 0.08)
    cta_fx(sy, m, 9.0)
    groove(sy, m, 9.45, dur - 0.1, 112, [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6)], lead=[784, 0, 659.3, 0, 587.3, 0, 523.3, 0])
    return sy.master(m, reverb=0.14, fade=0.35, sub=0.4)
