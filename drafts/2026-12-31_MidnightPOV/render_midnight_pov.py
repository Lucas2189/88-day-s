"""Eazy88 POV clip (van) — New Year's Eve after a farm shift: "I'm staying up till midnight!"
The van at the beach, sunset to night. The clock runs 9:00 pm -> 11:58 pm, YAWN…, ZZZ rises from the van; at
12:00 the fireworks go off (BOOM!) and you sleep right through them. Punch: "Missed midnight by two minutes."
Then, from the van: "…is it midnight yet?". CTA: "Send this to the mate who won't make it to midnight."

Format: POV humour, no voiceover, ~8.6 s. Drawn in code (van_kit beach), brand tokens, procedural sound.
Everything that matters is written on screen. No product claim. Times are fiction.
Usage (from the repository root):
  python3 -I drafts/2026-12-31_MidnightPOV/render_midnight_pov.py <out_dir>
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "templates", "tools"))
from pov_kit import (C, FPS, H, SR, TOK, W, BlendDraw, Encoder, Synth, anton, audio_report, band_mask, clamp,  # noqa: E402
                     comp, contact_sheet, ease_out_back, faded, finish, jakarta, lerp, make_background, make_cta,
                     make_signature, make_static, match_loudness, probe, smooth, text_block)
from van_kit import VAN_H, VAN_W, Road, col_mix, paste, van_art  # noqa: E402

BASE = "Eazy88_TikTok_MidnightPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: NYE AFTER", "A FARM SHIFT:", "*“I'M STAYING UP!”*"]
PUNCH = ["MISSED MIDNIGHT", "*BY TWO MINUTES.*"]
CTA = ["SEND THIS TO THE MATE WHO", "*WON'T MAKE IT TO MIDNIGHT*"]

T_SAY = 0.35                     # first action: you announce it
CLOCK = [(0.0, "NYE · 9:00 PM"), (0.8, "NYE · 9:45 PM"), (1.3, "NYE · 10:30 PM"), (1.8, "NYE · 11:15 PM"),
         (2.3, "NYE · 11:45 PM"), (2.8, "NYE · 11:58 PM"), (3.4, "12:00 AM · HAPPY NEW YEAR!")]
T_YAWN = 1.85
T_ZZZ = 2.6
T_MID = 3.4                      # fireworks
T_REV, REV_D = 4.0, 0.45
T_PUNCH = 4.35
T_ASK = 5.0
T_CTA = 5.9
T_SIG = 6.5
DUR = 8.6
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380

OUTL = TOK["n800"]
S_VAN = 1.35
GY = 1262
VX = 130
SPARKS = (C["sun"], C["orange"], C["green_l"], C["cream"], C["primary"])
SUNSET_TOP = col_mix(TOK["primary_dark"], C["sunset"], 0.45)
NIGHT_TOP, NIGHT_HOR = C["bg"], col_mix(TOK["n800"], TOK["primary_dark"], 0.4)


def clock_label(t):
    lab = CLOCK[0][1]
    for t0, l in CLOCK:
        if t >= t0:
            lab = l
    return lab


def clock_chip(text, size=38):
    f = jakarta(size, "ExtraBold")
    w = int(f.getlength(text) + 80 + 34)
    im = Image.new("RGBA", (w, 80), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 79), 40, fill=TOK["n800"] + (240,))
    d.ellipse((24, 20, 64, 60), outline=C["cream"] + (255,), width=4)
    d.line([(44, 40), (44, 27)], fill=C["cream"] + (255,), width=4)
    d.line([(44, 40), (54, 44)], fill=C["cream"] + (255,), width=4)
    d.text((80, 17), text, font=f, fill=(C["sun"] if "NEW YEAR" in text else C["cream"]) + (255,))
    return im


def say_bubble(lines, size=50, tail="left"):
    f = anton(size)
    pad, lh = 26, int(size * 1.12)
    tw = max(f.getlength(ln) for ln in lines)
    w, h = int(tw + 2 * pad), int(len(lines) * lh + 2 * pad - 6)
    im = Image.new("RGBA", (w, h + 34), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((2, 2, w - 2, h), 26, fill=C["cream"] + (255,), outline=OUTL + (255,), width=4)
    tx = 60 if tail == "left" else w - 60
    d.polygon([(tx - 18, h - 3), (tx + 18, h - 3), (tx - 30 if tail == "left" else tx + 30, h + 32)], fill=C["cream"] + (255,))
    d.line([(tx - 18, h - 1), (tx - 30 if tail == "left" else tx + 30, h + 32), (tx + 18, h - 1)], fill=OUTL + (255,), width=4)
    y = pad - 8
    for ln in lines:
        d.text((pad, y), ln, font=f, fill=OUTL + (255,))
        y += lh
    return im


def shout(txt, size, col, angle):
    f = anton(int(size))
    tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(f.size * 1.5)), (0, 0, 0, 0))
    td = BlendDraw(tile, "RGBA")
    for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        td.text((20 + ox, 8 + oy), txt, font=f, fill=C["bg"] + (255,))
    td.text((20, 8), txt, font=f, fill=col + (255,))
    return tile.rotate(angle, expand=True, resample=Image.BICUBIC)


def bursts():
    rng = np.random.default_rng(31)
    out, t = [], T_MID
    while t < DUR:
        out.append((t, rng.uniform(560, 960), rng.uniform(0.1, 0.9), SPARKS[len(out) % len(SPARKS)],
                    int(rng.integers(16, 22)), rng.uniform(120, 175)))
        t += rng.uniform(0.18, 0.42) if t < T_MID + 1.0 else rng.uniform(0.35, 0.6)
    return out


def draw_fireworks(d, t, top, hz, bl):
    for t0, x, fy, col, nr, R in bl:
        a = t - t0
        if a < 0 or a > 1.3:
            continue
        y = top + 130 + fy * (hz - top - 210)
        if a < 0.05:   # flash
            d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=C["cream"] + (220,))
        r = R * (1 - (1 - min(1.0, a / 0.6)) ** 2)
        al = int(255 * (1 - a / 1.3) ** 1.4)
        drop = 40 * a * a
        for k in range(nr):
            ang = 2 * math.pi * k / nr
            x1, y1 = x + r * math.cos(ang), y + r * math.sin(ang) + drop
            x0, y0 = x + 0.62 * r * math.cos(ang), y + 0.62 * r * math.sin(ang) + drop * 0.6
            d.line([(x0, y0), (x1, y1)], fill=col + (int(al * 0.85),), width=8)
            d.ellipse((x1 - 8, y1 - 8, x1 + 8, y1 + 8), fill=col_mix(col, C["cream"], 0.4) + (al,))


def make_music(bl):
    sy = Synth(31)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    put(m, sy.tone(587.33, 0.35, 0.09, a=0.01, r=0.1, nh=10, tilt=0.9, detune=(-4, 4), glide=(659.25, 0.1)), T_SAY)   # party horn
    put(m, sy.tone(659.25, 0.2, 0.07, a=0.01, r=0.08, nh=10, tilt=0.9, detune=(-4, 4)), T_SAY + 0.38)
    box = [783.99, 659.25, 698.46, 587.33, 659.25, 523.25, 587.33, 493.88]   # winding down
    t, k = 0.7, 0
    while t < T_MID - 0.1:
        slow = clamp((t - 1.2) / (T_MID - 1.2))
        put(m, sy.pluck(box[k % 8] * (1 - 0.04 * slow), 0.3, 0.07 * (1 - 0.5 * slow), decay=0.995), t)
        t += 0.22 + 0.22 * slow ** 1.4
        k += 1
    for t0, _ in CLOCK[1:-1]:
        put(m, sy.tick(0.06, 2600.0), t0)
    put(m, sy.tone(523.25, 0.6, 0.07, a=0.05, r=0.25, nh=8, tilt=1.3, detune=(-3, 3), glide=(349.23, 0.35)), T_YAWN)   # yawn
    for j in range(3):   # soft snores
        put(m, sy.tone(311.13, 0.4, 0.04, a=0.12, r=0.2, nh=12, tilt=0.8, detune=(-5, 5), wah=(300, 700)), T_ZZZ + j * 0.95)
    for t0, *_ in bl:   # fireworks: whoosh up, crack, sparkle
        put(m, sy.whoosh(0.18, 0.035, peak=0.9), max(0.0, t0 - 0.18))
        put(m, sy.slap(0.1), t0)
        put(m, sy.snare(0.04), t0 + 0.02)
        put(m, sy.bell(1567.98 if (int(t0 * 10) % 2) else 1318.5, 0.03, 0.5), t0 + 0.05)
    put(m, sy.whoosh(0.45, 0.06), T_REV - 0.1)
    for i, f in enumerate((392.0, 369.99, 349.23, 329.63)):   # deflated
        put(m, sy.tone(f, 0.22 if i < 3 else 0.55, 0.1, a=0.02, r=0.12, nh=18, tilt=0.85, detune=(-3, 3), wah=(380, 1300),
                       glide=(f * 0.95, 0.05)), T_PUNCH + 0.05 + i * 0.25)
    prog = [(392.0, 493.88, 587.33), (440.0, 523.25, 659.25), (349.23, 440.0, 523.25), (392.0, 493.88, 587.33)]
    t, k = 5.75, 0
    while t < DUR - 0.25:
        for j, f in enumerate(prog[(k // 2) % 4]):
            put(m, sy.pluck(f, 0.3, 0.06, decay=0.99), t + j * 0.01)
        t += 0.5
        k += 1
    for f in (783.99, 987.77, 1174.66):
        put(m, sy.bell(f, 0.06), DUR - 0.85)
    return sy.master(m, reverb=0.25, fade=0.3, sub=0.4)


def main():
    os.makedirs(OUT, exist_ok=True)
    tmp = os.path.join(OUT, "_tmp")
    os.makedirs(tmp, exist_ok=True)
    bg = make_background().convert("RGBA")
    static = make_static(HEADER, LABEL)
    title_im, title_bottom, title_size = text_block(TITLE, 100, 860, 80, 318)
    punch_im, punch_bottom, punch_size = text_block(PUNCH, 120, 860, 80, 318)
    cta_im, cta_bottom = make_cta(CTA, punch_bottom + 46)
    sig_im, _ = make_signature(1296)
    assert title_bottom <= R_TOP_A and cta_bottom <= R_TOP_B, (title_bottom, cta_bottom)
    sky = [(0.0, SUNSET_TOP, C["sun"], 0.05), (0.8, SUNSET_TOP, C["sunset"], 0.2), (2.0, NIGHT_TOP, NIGHT_HOR, 0.95),
           (DUR, NIGHT_TOP, NIGHT_HOR, 1.0)]

    def sun(t, top, hz):
        if t < 1.6:
            return 900, hz - 120 * (1 - smooth(t / 1.6)) - 10, 54, C["sunset"]
        return None
    road = Road(DUR, lambda t: 0.0, sky, sun=sun, moon=None, terrain="beach", seed=31)
    van = van_art(surfboard=True)
    bl = bursts()
    vw, vh = VAN_W * S_VAN, VAN_H * S_VAN
    say = say_bubble(["STAYING UP", "TILL MIDNIGHT!"])
    ask = say_bubble(["…IS IT", "MIDNIGHT YET?"], size=46)
    yawn = shout("YAWN…", 80, C["cream"], 5)
    boom = shout("BOOM!", 110, C["sun"], -6)
    ztiles = [shout("Z", 64 + 10 * k, C["cream"], 8) for k in range(12)]
    chips = {}

    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        top = lerp(R_TOP_A, R_TOP_B, e)

        def behind(scene_, d_, ctx):
            if t >= T_MID:
                draw_fireworks(d_, t, ctx["top"], ctx["hz"], bl)

        def front(scene_, d_, ctx):
            if t >= T_ZZZ:   # ZZZ rising out of the van, forever
                for k in range(6):
                    q = (t - T_ZZZ - k * 0.45)
                    if q < 0:
                        continue
                    q = q % 2.7
                    if q > 1.6:
                        continue
                    a = clamp(q / 0.15) * (1 - clamp((q - 1.2) / 0.4))
                    zx = VX + vw * 0.74 + 60 * q + 12 * math.sin(q * 5 + k)
                    zy = ctx["van_y"] + 10 - 170 * q
                    zt = ztiles[min(11, int(q * 7))]
                    paste(scene_, faded(zt, a), int(zx), int(zy - zt.height / 2))
        scene, ctx = road.draw(t, S_VAN, VX, GY, top, van, behind_van=behind, front_of_van=front, bounce=0.0, headlights=False)
        lab = clock_label(t)
        if lab not in chips:
            chips[lab] = clock_chip(lab)
            assert chips[lab].width <= 860, lab
        ga = 1 - clamp((t - (T_REV - 0.2)) / 0.2)
        if ga > 0:
            comp(scene, faded(chips[lab], ga), 80, top + 28)
        if T_SAY <= t < 1.75:
            q = t - T_SAY
            k = 0.5 + 0.5 * ease_out_back(clamp(q / 0.25), 2.0)
            b = say.resize((int(say.width * k), int(say.height * k)), Image.BICUBIC)
            comp(scene, faded(b, 1 - clamp((q - 1.2) / 0.2)), VX + 60, ctx["van_y"] - b.height - 4)
        if T_YAWN <= t < T_YAWN + 0.8:
            q = t - T_YAWN
            comp(scene, faded(yawn, clamp(q / 0.1) * (1 - clamp((q - 0.6) / 0.2))), VX + vw * 0.45, ctx["van_y"] - 120 - 30 * q)
        if T_MID <= t < T_MID + 0.9:
            q = t - T_MID
            bb = boom.resize((int(boom.width * (1 + 0.3 * math.exp(-q * 9))), int(boom.height * (1 + 0.3 * math.exp(-q * 9)))), Image.BICUBIC)
            comp(scene, faded(bb, clamp(q / 0.06) * (1 - clamp((q - 0.7) / 0.2))), 940 - bb.width, top + 120)
        if t >= T_ASK:
            q = t - T_ASK
            k = 0.5 + 0.5 * ease_out_back(clamp(q / 0.25), 2.0)
            b = ask.resize((int(ask.width * k), int(ask.height * k)), Image.BICUBIC)
            comp(scene, b, 84, ctx["van_y"] - b.height - 4)
        scene.putalpha(Image.fromarray(np.asarray(band_mask(top, R_BOT))))
        frame = bg.copy()
        frame.alpha_composite(scene)
        frame.alpha_composite(static)
        ta = 1 - clamp((t - T_REV) / 0.25)
        if ta > 0:
            frame.alpha_composite(faded(title_im, ta))
        pa = clamp((t - T_PUNCH) / 0.3)
        if pa > 0:
            comp(frame, faded(punch_im, pa), -24 * (1 - smooth(pa)), 0)
        ca = clamp((t - T_CTA) / 0.3)
        if ca > 0:
            comp(frame, faded(cta_im, ca), 0, 16 * (1 - smooth(ca)))
        sa = clamp((t - T_SIG) / 0.3)
        if sa > 0:
            frame.alpha_composite(faded(sig_im, sa))
        enc.write(frame)
        if fi == 0:
            frame.convert("RGB").save(os.path.join(OUT, f"{BASE}_Cover.png"))
    enc.close()
    mp4 = finish(OUT, BASE, os.path.join(tmp, "video.mp4"), make_music(bl), tmp)
    loud_fix_db = match_loudness(mp4, tmp)
    times = [0.03, 0.4, 0.7, 1.0, 1.4, 1.9, 2.3, 2.7, 3.0, 3.45, 3.7, 4.0, 4.4, 4.8, 5.3, 6.3, 7.4, 8.5]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"say": T_SAY, "clock": [c[0] for c in CLOCK], "yawn": T_YAWN, "zzz": T_ZZZ, "midnight": T_MID,
                       "reveal": [T_REV, T_REV + REV_D], "punch": T_PUNCH, "ask": T_ASK, "cta": T_CTA,
                       "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
