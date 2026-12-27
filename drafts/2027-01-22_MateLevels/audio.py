SEED = 122
LV = [1.6, 3.5, 5.4, 7.3, 9.2]


def say(sy, m, t, f, d, amp=0.15, glide=None):
    sy.put(m, sy.tone(f, d, amp, a=0.02, r=0.08, nh=18, tilt=0.7, wah=(420, 1500), glide=glide), t)


def moo(sy, m, t, f=176, d=0.8, amp=0.15):
    sy.put(m, sy.tone(f, d, amp, a=0.10, r=0.2, nh=18, tilt=0.75, wah=(320, 900), glide=(f * 0.8, d)), t)


def music(sy, dur, vo):
    m = np.zeros(int(dur * SR))
    ch = [(196.0, 246.9, 293.7), (174.6, 220.0, 261.6), (164.8, 196.0, 246.9), (146.8, 185.0, 220.0)]
    groove(sy, m, 0.0, 1.6, 120, ch, lead=[587.3, 0, 493.9, 0, 587.3, 0, 784, 0])
    says = [(196, 0.22, (262, 0.2)), (175, 0.75, (220, 0.7)), (175, 0.3, (294, 0.28)), (220, 0.55, (147, 0.5)), (131, 0.5, (117, 0.45))]
    for k, t in enumerate(LV):
        sy.put(m, sy.whoosh(0.3, 0.10 + 0.01 * k), t - 0.12)
        pop_fx(sy, m, t + 0.04, 700 - 70 * k, 0.13)
        say(sy, m, t + 0.08, *says[k][:2], amp=0.13 + 0.012 * k, glide=says[k][2])
        if k < 4:
            groove(sy, m, t + 0.1, LV[k + 1] - 0.1, 120, [ch[k]], amp=0.75 - 0.1 * k)
            pop_fx(sy, m, t + 0.57, 420, 0.13)
    buzz(sy, m, LV[3] + 0.62, 0.07)
    stamp(sy, m, LV[4] + 0.04, 0.45); sy.put(m, sy.timp(110, 0.18, 0.7, 6), LV[4] + 0.04)
    stamp(sy, m, 10.44, 0.3)
    for i, (t, f) in enumerate(((10.6, 176), (11.1, 208), (11.55, 165), (12.05, 196))):
        moo(sy, m, t, f, 0.75, 0.15 - 0.01 * i)
    for j in range(16):                                               # hooves
        sy.put(m, sy.slap(0.05 + 0.02 * (j % 2)), 10.5 + j * 0.145)
        if j % 4 == 0:
            sy.put(m, sy.bell(1180, 0.05, 0.4), 10.55 + j * 0.145)
    cta_fx(sy, m, 12.9)
    groove(sy, m, 13.35, dur - 0.1, 112, ch, lead=[784, 0, 659.3, 0, 587.3, 0, 493.9, 0])
    return sy.master(m, reverb=0.14, fade=0.35, sub=0.4)
