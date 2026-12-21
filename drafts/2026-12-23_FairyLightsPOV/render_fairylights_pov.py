"""Eazy88 POV clip (Christmas, van) — "You decorated the van with Christmas lights."
Sunset at the beach: the lights come on (TA-DA!). Night falls while the clock runs to 5 am and the battery meter
drops; the lights flicker and die (BZZT…). Cut to a bright morning. Punch: "Christmas morning: flat battery."
"CLICK. CLICK. CLICK." CTA: "Send this to the mate who decorated the van."

Format: POV humour, no voiceover, ~8.6 s. Drawn in code (van_kit beach + lights), brand tokens, procedural sound
(an original music-box motif, not a carol). Everything that matters is written on screen. No product claim.
Usage (from the repository root):
  python3 -I drafts/2026-12-23_FairyLightsPOV/render_fairylights_pov.py <out_dir>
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
                     comp, contact_sheet, faded, finish, jakarta, lerp, make_background, make_cta,
                     make_signature, make_static, match_loudness, probe, smooth, text_block)
from van_kit import Road, col_mix, van_art  # noqa: E402

BASE = "Eazy88_TikTok_FairyLightsPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: YOU DECORATED", "THE VAN WITH", "*CHRISTMAS LIGHTS.*"]
PUNCH = ["CHRISTMAS MORNING:", "*FLAT BATTERY.*"]
CTA = ["SEND THIS TO THE MATE WHO", "*DECORATED THE VAN*"]

T_ON = 0.35                       # first action: the lights come on
T_CLOCK0, T_CLOCK1 = 0.8, 3.25    # the clock runs 8 pm -> 5 am, the battery drains
T_FLICK = 2.55                    # battery low: the lights start to flicker
T_DIE = 3.2                       # BZZT… lights out
T_REV, REV_D = 4.0, 0.5
T_PUNCH = 4.35
T_CLICKS = (4.9, 5.15, 5.4)       # the key turns: nothing
T_CTA = 5.9
T_SIG = 6.5
DUR = 8.6
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380

OUTL = TOK["n800"]
BULBS = (C["green"], C["sun"], C["primary"], C["cream"])
SUNSET_TOP = col_mix(TOK["primary_dark"], C["sunset"], 0.45)
NIGHT_TOP, NIGHT_HOR = C["bg"], col_mix(TOK["n800"], TOK["primary_dark"], 0.4)


def clock(t):
    """(progress 0..1, label, battery %) for the night."""
    p = clamp((t - T_CLOCK0) / (T_CLOCK1 - T_CLOCK0))
    hour = 20 + int(9 * p + 1e-6)                     # 8 pm ... 5 am
    h12 = (hour - 1) % 12 + 1
    day = "CHRISTMAS EVE" if hour < 24 else "CHRISTMAS DAY"
    ampm = "PM" if hour < 24 else "AM"
    batt = int(round(100 * (1 - p) ** 1.35))
    return p, f"{day} · {h12} {ampm}", batt


def lights_on(t):
    """Brightness of the string (0..1) and whether this frame flickers."""
    if t < T_ON or t >= T_DIE:
        return 0.0
    if t >= T_FLICK:
        rng = np.random.default_rng(int(t * FPS))
        return 1.0 if rng.random() > 0.45 * (t - T_FLICK) / (T_DIE - T_FLICK) + 0.15 else 0.25
    return 1.0


def battery_chip(t):
    _, label, batt = clock(t)
    f = jakarta(38, "ExtraBold")
    fb = anton(46)
    w = int(110 + fb.getlength("100%") + 26 + f.getlength("CHRISTMAS EVE · 12 AM") + 34)
    im = Image.new("RGBA", (w, 80), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 79), 40, fill=TOK["n800"] + (240,))
    col = C["green"] if batt > 50 else (C["sun"] if batt > 20 else C["primary"])
    d.rounded_rectangle((26, 22, 86, 58), 7, outline=C["cream"] + (255,), width=4)       # battery outline
    d.rounded_rectangle((86, 32, 94, 48), 3, fill=C["cream"] + (255,))
    if batt > 0:
        d.rounded_rectangle((32, 28, 32 + 48 * batt / 100, 52), 3, fill=col + (255,))
    pct = f"{batt}%"
    d.text((110, 8), pct, font=fb, fill=(col if batt <= 20 else C["cream"]) + (255,))
    d.text((110 + fb.getlength("100%") + 26, 17), label, font=f, fill=C["cream"] + (255,))
    return im


def shout(txt, size, col, angle):
    f = anton(int(size))
    tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(f.size * 1.5)), (0, 0, 0, 0))
    td = BlendDraw(tile, "RGBA")
    for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        td.text((20 + ox, 8 + oy), txt, font=f, fill=C["bg"] + (255,))
    td.text((20, 8), txt, font=f, fill=col + (255,))
    return tile.rotate(angle, expand=True, resample=Image.BICUBIC)


def string_points(x0, x1, y, sag, spans):
    """Bulb positions (world units on the van) along a string hanging in `spans` loops."""
    pts = []
    n = 16 * spans
    for i in range(n + 1):
        u = i / n
        x = x0 + (x1 - x0) * u
        k = (u * spans) % 1.0
        pts.append((x, y + sag * 4 * k * (1 - k)))
    return pts


STRINGS = [string_points(14, 326, 44, 9, 4), string_points(16, 324, 100, 6, 4)]


def draw_lights(scene, d, ctx, t, glow_k):
    s, vx, vy, dark = ctx["s"], ctx["vx"], ctx["van_y"], ctx["dark"]
    on = lights_on(t)
    chase = int(t * 5)
    if on > 0 and dark > 0:   # warm glow on the sand under the van
        gy = ctx["gy"]
        a = int(70 * on * dark * glow_k)
        d.ellipse((vx - 60 * s, gy - 18 * s, vx + 400 * s, gy + 30 * s), fill=C["sun"] + (a,))
    for si, pts in enumerate(STRINGS):
        d.line([(vx + x * s, vy + y * s) for x, y in pts], fill=OUTL + (255,), width=max(2, int(2 * s)))
        for k, (x, y) in enumerate(pts[1:-1:2]):
            cx, cy = vx + x * s, vy + (y + 4) * s
            col = BULBS[(k + si) % 4]
            lit = on * (1.0 if (k + chase) % 4 else 0.55)
            r = 5.2 * s
            if lit > 0.3:
                for g, a in ((3.4, 45), (2.2, 80)):
                    rr = r * g
                    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=col + (int(a * lit * (0.35 + 0.65 * dark)),))
                d.ellipse((cx - r, cy - r * 1.2, cx + r, cy + r * 1.2), fill=col_mix(col, C["cream"], 0.35 * lit) + (255,))
            else:   # off: a dull glass bulb
                dull = col_mix(col, C["bg"], 0.55 + 0.25 * dark)
                d.ellipse((cx - r, cy - r * 1.2, cx + r, cy + r * 1.2), fill=dull + (255,))


def make_music():
    sy = Synth(23)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    put(m, sy.tick(0.1, 2400.0), T_ON - 0.02)   # switch
    for j, f in enumerate((783.99, 987.77, 1174.66, 1567.98)):   # TA-DA sparkle
        put(m, sy.bell(f, 0.07, 0.9), T_ON + 0.02 + j * 0.05)
    box = [1174.66, 987.77, 1318.5, 1174.66, 987.77, 880.0, 987.77, 783.99]   # original music-box motif
    t, k = 0.75, 0
    while t < T_DIE:
        slow = clamp((t - 1.8) / (T_DIE - 1.8))   # the box winds down as the battery drains
        f = box[k % 8] * (1 - 0.05 * slow ** 1.5)
        put(m, sy.pluck(f, 0.3, 0.075 * (1 - 0.4 * slow), decay=0.995), t)
        if k % 2 == 0:
            put(m, sy.pluck(f / 2, 0.4, 0.035, decay=0.993), t + 0.01)
        t += 0.2 + 0.2 * slow ** 1.5
        k += 1
    for q in range(3):   # BZZT
        put(m, sy.tone(330.0, 0.07, 0.07, a=0.002, r=0.02, nh=24, tilt=0.6, detune=(0, 23)), T_DIE - 0.05 + q * 0.09)
    put(m, sy.tone(523.25, 0.4, 0.05, a=0.005, r=0.1, nh=4, tilt=1.6, detune=(0,), glide=(261.63, 0.02)), T_DIE + 0.25)
    for j in range(4):   # crickets in the dark
        for q in range(3):
            put(m, sy.tick(0.025, 4800.0), T_DIE + 0.3 + j * 0.16 + q * 0.03)
    put(m, sy.whoosh(0.5, 0.07), T_REV - 0.12)
    for j in range(3):   # morning birds
        put(m, sy.tone(2100.0 + 200 * j, 0.08, 0.04, a=0.004, r=0.04, nh=2, tilt=2.0, detune=(0,), glide=(2900.0, 0.0)),
            T_REV + 0.1 + j * 0.14)
    for i, f in enumerate((392.0, 369.99, 349.23)):   # deflated
        put(m, sy.tone(f, 0.22 if i < 2 else 0.5, 0.1, a=0.02, r=0.12, nh=18, tilt=0.85, detune=(-3, 3), wah=(380, 1300),
                       glide=(f * 0.95, 0.05)), T_PUNCH + 0.05 + i * 0.24)
    for tc in T_CLICKS:   # key turns, starter clicks
        put(m, sy.tick(0.16, 1500.0), tc)
        put(m, sy.tick(0.06, 3200.0), tc + 0.02)
    prog = [(392.0, 493.88, 587.33), (440.0, 523.25, 659.25), (349.23, 440.0, 523.25), (392.0, 493.88, 587.33)]
    t, k = 5.75, 0
    while t < DUR - 0.25:
        for j, f in enumerate(prog[(k // 2) % 4]):
            put(m, sy.pluck(f, 0.3, 0.07, decay=0.99), t + j * 0.01)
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
    sky = [(0.0, SUNSET_TOP, C["sun"], 0.05), (0.8, SUNSET_TOP, C["sunset"], 0.15), (2.2, NIGHT_TOP, NIGHT_HOR, 0.95),
           (3.95, NIGHT_TOP, NIGHT_HOR, 1.0), (4.0, C["orange"], C["sun"], 1.0), (4.45, C["orange"], C["sun"], 0.0),
           (DUR, C["orange"], C["sun"], 0.0)]

    def sun(t, top, hz):
        if t < 1.7:   # sunset, sinking into the sea
            return 900, hz - 150 * (1 - smooth(t / 1.7)) - 10, 58, C["sunset"]
        if t >= T_REV:   # morning sun, rising
            return 260, hz - 60 - 170 * smooth((t - T_REV) / 1.2), 56, C["cream"]
        return None
    road = Road(DUR, lambda t: 0.0, sky, sun=sun, moon=(890, 150, 36), terrain="beach", seed=23)
    van = van_art(surfboard=True)
    s = 1.75
    vx, gy = 540 - 170 * s, 1262

    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        top = lerp(R_TOP_A, R_TOP_B, e)
        van_dy = 0.0
        for tc in T_CLICKS:   # each click: the van gives a tiny shudder
            if tc <= t < tc + 0.12:
                van_dy = 3 * math.sin((t - tc) * 80)

        def front(scene_, d_, ctx):
            draw_lights(scene_, d_, ctx, t, 1.0 if t < T_REV else 0.0)
        scene, ctx = road.draw(t, s, vx, gy, top, van, front_of_van=front, van_dy=van_dy, bounce=0.0, headlights=False)
        ga = 1 - clamp((t - (T_REV - 0.15)) / 0.2)
        if ga > 0:
            comp(scene, faded(battery_chip(t), ga), 80, top + 28)
        if T_ON <= t < T_ON + 1.0:
            q = t - T_ON
            sh = shout("TA-DA!", 96 * (1 + 0.25 * math.exp(-q * 9)), C["sun"], 6)
            comp(scene, faded(sh, 1 - clamp((q - 0.8) / 0.2)), 600, top + 120)
        if T_DIE - 0.05 <= t < T_REV - 0.05:
            q = t - T_DIE + 0.05
            sh = shout("BZZT…", 92 * (1 + 0.25 * math.exp(-q * 9)), C["cream"], -6)
            comp(scene, faded(sh, 1 - clamp((q - 0.6) / 0.15)), 560, top + 130)
        n_clicks = sum(1 for tc in T_CLICKS if t >= tc)
        if n_clicks:
            q = t - T_CLICKS[n_clicks - 1]
            sh = shout(" ".join(["CLICK."] * n_clicks), 78 * (1 + 0.2 * math.exp(-q * 10)), C["cream"], -4)
            comp(scene, sh, 70, top + 26)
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
    times = [0.03, 0.4, 0.7, 1.0, 1.5, 2.0, 2.5, 2.8, 3.1, 3.4, 3.8, 4.2, 4.6, 5.0, 5.5, 6.3, 7.4, 8.5]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"lights_on": T_ON, "clock": [T_CLOCK0, T_CLOCK1], "flicker": T_FLICK, "lights_die": T_DIE,
                       "reveal": [T_REV, T_REV + REV_D], "punch": T_PUNCH, "clicks": list(T_CLICKS), "cta": T_CTA,
                       "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
