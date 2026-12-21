"""Eazy88 POV clip (van) — "The week between Christmas and New Year, in a van."
Time-lapse at the beach: the sun races over and over, the day chip guesses (MONDAY? FRIDAY? TUESDAY?…), every meal
is ham and the leftover ham shrinks. Punch: "What day is it? Leftover ham day." Then "MORE HAM?" and a fresh one.
CTA: "Send this to the mate who lost track of the days."

Format: POV humour, no voiceover, ~8.6 s. Drawn in code (van_kit beach), brand tokens, procedural sound.
Everything that matters is written on screen. No product claim.
Usage (from the repository root):
  python3 -I drafts/2026-12-27_WhatDayPOV/render_whatday_pov.py <out_dir>
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "templates", "tools"))
from pov_kit import (C, FPS, H, SR, TOK, W, BlendDraw, Encoder, Synth, anton, audio_report, band_mask, clamp,  # noqa: E402
                     comp, contact_sheet, ease_out_back, faded, finish, jakarta, lerp, make_background, make_cta,
                     make_signature, make_static, match_loudness, probe, smooth, text_block)
from van_kit import Road, col_mix, paste, van_art  # noqa: E402

BASE = "Eazy88_TikTok_WhatDayPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: THE WEEK BETWEEN", "*CHRISTMAS AND NEW YEAR*", "IN A VAN."]
PUNCH = ["WHAT DAY IS IT?", "*LEFTOVER HAM DAY.*"]
CTA = ["SEND THIS TO THE MATE WHO", "*LOST TRACK OF THE DAYS*"]

T_LAPSE = 0.35           # first action: the time-lapse starts (the sun races off)
PERIOD, DAYPART = 0.8, 0.58
T_LAPSE_END = T_LAPSE + 4 * PERIOD       # four days fly by
DAYS = ["MONDAY?", "FRIDAY?", "TUESDAY??", "SUNDAY?!", "…WHAT DAY IS IT?"]
T_REV, REV_D = 4.0, 0.45
T_PUNCH = 4.35
T_MORE = 5.0             # "MORE HAM?" and a fresh ham lands on the table
T_CTA = 5.9
T_SIG = 6.5
DUR = 8.6
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380

OUTL = TOK["n800"]
DAY_TOP, DAY_HOR = C["orange"], C["sun"]
NIGHT_TOP, NIGHT_HOR = C["bg"], col_mix(TOK["n800"], TOK["primary_dark"], 0.4)
S_VAN = 1.4
VX, GY = 70, 1262
TABLE_X = 720            # camp table centre


def phase(t):
    """(day index since the lapse began, phase 0..1 inside that day)."""
    if t < T_LAPSE:
        return -1, 0.0
    q = min(t, T_LAPSE_END) - T_LAPSE
    k = int(q / PERIOD + 1e-9)
    return k, (q - k * PERIOD) / PERIOD


def meal(t):
    k, p = phase(t)
    if k < 0 or t >= T_LAPSE_END:
        return "BREAKFAST"
    return "BREAKFAST" if p < 0.2 else ("LUNCH" if p < 0.42 else "DINNER")


def sky_keys():
    keys = [(0.0, DAY_TOP, DAY_HOR, 0.0), (T_LAPSE, DAY_TOP, DAY_HOR, 0.0)]
    for k in range(4):
        t0 = T_LAPSE + k * PERIOD
        keys += [(t0 + DAYPART * PERIOD - 0.08, DAY_TOP, C["sunset"], 0.15), (t0 + DAYPART * PERIOD + 0.08, NIGHT_TOP, NIGHT_HOR, 0.9),
                 (t0 + PERIOD - 0.08, NIGHT_TOP, NIGHT_HOR, 0.9), (t0 + PERIOD, DAY_TOP, DAY_HOR, 0.0)]
    keys.append((DUR, DAY_TOP, DAY_HOR, 0.0))
    return keys


def sun(t, top, hz):
    if t < T_LAPSE or t >= T_LAPSE_END:
        return 820, top + 150, 52, C["cream"]
    k, p = phase(t)
    if p >= DAYPART:
        return None
    u = p / DAYPART
    return lerp(80, 1000, u), hz - 40 - 300 * math.sin(math.pi * u), 50, C["cream"] if 0.2 < u < 0.8 else C["sunset"]


def ham_art(w=150, h=110):
    ss = 2
    im = Image.new("RGBA", (w * ss, h * ss), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    S = lambda *v: tuple(int(round(x * ss)) for x in v)  # noqa: E731
    d.ellipse(S(6, 10, w - 30, h - 6), fill=C["sunset"] + (255,), outline=OUTL + (255,), width=4 * ss)    # glazed ham
    for k in range(4):   # scored glaze
        x = 26 + k * 24
        d.line([S(x, 18), S(x + 30, h - 16)], fill=TOK["primary_dark"] + (200,), width=3 * ss)
    d.ellipse(S(12, 18, 42, h - 18), fill=col_mix(C["sunset"], C["cream"], 0.5) + (255,), outline=OUTL + (255,), width=3 * ss)  # cut face
    d.rounded_rectangle(S(w - 44, h / 2 - 9, w - 6, h / 2 + 9), 8 * ss, fill=C["cream"] + (255,), outline=OUTL + (255,), width=3 * ss)  # bone
    d.ellipse(S(w - 20, h / 2 - 16, w - 2, h / 2 + 2), fill=C["cream"] + (255,), outline=OUTL + (255,), width=3 * ss)
    d.ellipse(S(w - 20, h / 2 - 2, w - 2, h / 2 + 16), fill=C["cream"] + (255,), outline=OUTL + (255,), width=3 * ss)
    return im.resize((w, h), Image.LANCZOS)


def draw_table(d, dark):
    """Camp table on the sand, plate on top."""
    tc = col_mix(TOK["n600"], C["bg"], 0.5 * dark)
    top = col_mix(C["cream"], C["bg"], 0.55 * dark)
    d.line([(TABLE_X - 110, GY - 92), (TABLE_X - 130, GY + 4)], fill=tc + (255,), width=8)
    d.line([(TABLE_X + 110, GY - 92), (TABLE_X + 130, GY + 4)], fill=tc + (255,), width=8)
    d.rounded_rectangle((TABLE_X - 150, GY - 106, TABLE_X + 150, GY - 88), 8, fill=top + (255,), outline=OUTL + (255,), width=4)
    d.ellipse((TABLE_X - 110, GY - 124, TABLE_X + 110, GY - 100), fill=col_mix(C["muted"], C["bg"], 0.5 * dark) + (255,),
              outline=OUTL + (255,), width=3)


def chip(text, icon, size=38):
    f = jakarta(size, "ExtraBold")
    w = int(f.getlength(text) + 56 + 52)
    im = Image.new("RGBA", (w, 80), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 79), 40, fill=TOK["n800"] + (240,))
    if icon == "cal":
        d.rounded_rectangle((26, 22, 62, 58), 6, fill=C["cream"] + (255,))
        d.rectangle((26, 22, 62, 32), fill=C["primary"] + (255,))
        d.text((36, 30), "?", font=anton(26), fill=OUTL + (255,))
    else:   # fork
        d.rounded_rectangle((40, 38, 48, 62), 3, fill=C["cream"] + (255,))
        for k in range(3):
            d.rectangle((34 + k * 7, 18, 37 + k * 7, 38), fill=C["cream"] + (255,))
        d.rectangle((34, 34, 51, 40), fill=C["cream"] + (255,))
    d.text((80, 17), text, font=f, fill=C["cream"] + (255,))
    return im


def meal_chip(m):
    f = jakarta(38, "ExtraBold")
    fh = anton(46)
    lab = f"{m}: "
    w = int(80 + f.getlength(lab) + fh.getlength("HAM") + 30)
    im = chip_base(w)
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((40, 38, 48, 62), 3, fill=C["cream"] + (255,))
    for k in range(3):
        d.rectangle((34 + k * 7, 18, 37 + k * 7, 38), fill=C["cream"] + (255,))
    d.rectangle((34, 34, 51, 40), fill=C["cream"] + (255,))
    d.text((80, 17), lab, font=f, fill=C["cream"] + (255,))
    d.text((80 + f.getlength(lab), 9), "HAM", font=fh, fill=C["orange"] + (255,))
    return im


def chip_base(w):
    im = Image.new("RGBA", (w, 80), (0, 0, 0, 0))
    BlendDraw(im, "RGBA").rounded_rectangle((0, 0, w - 1, 79), 40, fill=TOK["n800"] + (240,))
    return im


def shout(txt, size, col, angle):
    f = anton(int(size))
    tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(f.size * 1.5)), (0, 0, 0, 0))
    td = BlendDraw(tile, "RGBA")
    for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        td.text((20 + ox, 8 + oy), txt, font=f, fill=C["bg"] + (255,))
    td.text((20, 8), txt, font=f, fill=col + (255,))
    return tile.rotate(angle, expand=True, resample=Image.BICUBIC)


def make_music():
    sy = Synth(27)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    put(m, sy.pluck(659.25, 0.3, 0.07), 0.0)
    put(m, sy.whoosh(0.4, 0.06), T_LAPSE - 0.05)
    t, k = T_LAPSE, 0
    while t < T_LAPSE_END:   # clock ticking faster and faster
        put(m, sy.tick(0.05 + 0.03 * (k % 2), 3000.0 if k % 2 else 2200.0), t)
        t += max(0.06, 0.16 - 0.006 * k)
        k += 1
    for d_ in range(4):   # each sunrise: a little chime; each sunset: a lower one
        t0 = T_LAPSE + d_ * PERIOD
        put(m, sy.bell(1174.66, 0.06, 0.4), t0 + 0.02)
        put(m, sy.bell(587.33, 0.05, 0.4), t0 + DAYPART * PERIOD)
        for j, f in enumerate((392.0, 493.88, 587.33)):
            put(m, sy.pluck(f * (1 + 0.06 * d_), 0.25, 0.045, decay=0.99), t0 + 0.1 + j * 0.02)
    put(m, sy.whoosh(0.45, 0.07), T_REV - 0.1)
    for i, f in enumerate((392.0, 369.99, 349.23, 329.63)):   # deflated
        put(m, sy.tone(f, 0.22 if i < 3 else 0.55, 0.11, a=0.02, r=0.12, nh=18, tilt=0.85, detune=(-3, 3), wah=(380, 1300),
                       glide=(f * 0.95, 0.05)), T_PUNCH + 0.05 + i * 0.25)
    put(m, sy.tone(440.0, 0.25, 0.09, a=0.005, r=0.08, nh=8, tilt=1.2, detune=(0,), glide=(880.0, 0.02)), T_MORE)   # boing
    put(m, sy.slap(0.12), T_MORE + 0.22)
    prog = [(392.0, 493.88, 587.33), (440.0, 523.25, 659.25), (349.23, 440.0, 523.25), (392.0, 493.88, 587.33)]
    t, k = 5.75, 0
    while t < DUR - 0.25:
        for j, f in enumerate(prog[(k // 2) % 4]):
            put(m, sy.pluck(f, 0.3, 0.07, decay=0.99), t + j * 0.01)
        t += 0.5
        k += 1
    for f in (783.99, 987.77, 1174.66):
        put(m, sy.bell(f, 0.06), DUR - 0.85)
    return sy.master(m, reverb=0.2, fade=0.3, sub=0.4)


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
    road = Road(DUR, lambda t: 0.0, sky_keys(), sun=sun, moon=(880, 160, 36), terrain="beach", seed=27)
    van = van_art(surfboard=True)
    ham = ham_art()
    day_chips = {lab: chip(lab, "cal") for lab in DAYS}
    meal_chips = {m: meal_chip(m) for m in ("BREAKFAST", "LUNCH", "DINNER")}
    for im in list(day_chips.values()) + list(meal_chips.values()):
        assert im.width <= 860, im.width

    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        top = lerp(R_TOP_A, R_TOP_B, e)
        k, p = phase(t)
        eaten = clamp((t - T_LAPSE) / (T_LAPSE_END - T_LAPSE))
        hk = 1 - 0.72 * eaten          # the ham shrinks day after day

        def front(scene_, d_, ctx):
            draw_table(d_, ctx["dark"])
            if t < T_MORE + 0.2:
                hs = ham.resize((max(1, int(ham.width * hk)), max(1, int(ham.height * hk))), Image.BICUBIC)
                dk = ctx["dark"]
                if dk > 0:
                    rgb = Image.blend(hs.convert("RGB"), Image.new("RGB", hs.size, C["bg"]), 0.55 * dk)
                    rgb.putalpha(hs.getchannel("A"))
                    hs = rgb
                paste(scene_, hs, TABLE_X - hs.width / 2, GY - 112 - hs.height)
            if t >= T_MORE + 0.2:   # a fresh one lands
                q = t - T_MORE - 0.2
                y = GY - 112 - ham.height - 260 * (1 - min(1.0, q / 0.2)) ** 2
                kk = 1 + 0.12 * math.exp(-q * 10) * (q > 0.2)
                hs = ham.resize((int(ham.width * kk), int(ham.height / kk)), Image.BICUBIC)
                paste(scene_, hs, TABLE_X - hs.width / 2, y + (ham.height - hs.height))
        scene, ctx = road.draw(t, S_VAN, VX, GY, top, van, front_of_van=front, bounce=0.0, headlights=False)
        ga = 1 - clamp((t - (T_REV - 0.2)) / 0.2)
        if ga > 0:
            lab = DAYS[0] if t < T_LAPSE else (DAYS[-1] if t >= T_LAPSE_END else DAYS[min(k, 3)])
            dc = day_chips[lab]
            flip = 0.0
            ts = T_LAPSE + k * PERIOD if t >= T_LAPSE else -1
            if t < T_LAPSE_END and k >= 1 and 0 <= t - ts < 0.12:   # the label flips when it changes
                flip = 1 - (t - ts) / 0.12
            if t >= T_LAPSE_END and t - T_LAPSE_END < 0.12:
                flip = 1 - (t - T_LAPSE_END) / 0.12
            sy = max(0.05, 1 - flip)
            dcs = dc.resize((dc.width, max(1, int(dc.height * sy))), Image.BICUBIC)
            comp(scene, faded(dcs, ga), 80, top + 28 + (dc.height - dcs.height) / 2)
            mc = meal_chips[meal(t)]
            comp(scene, faded(mc, ga), 940 - mc.width, top + 124)
        if t >= T_MORE:
            q = t - T_MORE
            sh = shout("MORE HAM?", 84 * (1 + 0.25 * math.exp(-q * 9)), C["sun"], 5)
            comp(scene, faded(sh, clamp(q / 0.1)), 940 - sh.width, top + 20)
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
    mp4 = finish(OUT, BASE, os.path.join(tmp, "video.mp4"), make_music(), tmp)
    loud_fix_db = match_loudness(mp4, tmp)
    times = [0.03, 0.4, 0.6, 0.85, 1.1, 1.4, 1.8, 2.2, 2.6, 3.0, 3.4, 3.8, 4.2, 4.6, 5.3, 6.3, 7.4, 8.5]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"lapse": [T_LAPSE, T_LAPSE_END], "day_period": PERIOD, "reveal": [T_REV, T_REV + REV_D],
                       "punch": T_PUNCH, "more_ham": T_MORE, "cta": T_CTA, "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
