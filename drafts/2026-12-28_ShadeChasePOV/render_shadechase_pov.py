"""Eazy88 POV clip (van) — "You parked in the only shade at 7 am."
Time-lapse on a hot day: the sun crosses the sky, the one tree's shade slides away and the van keeps reversing to
stay in it (BEEP BEEP). Punch: "You, all day: chasing the shade." Then 6 pm: "STILL 38°C?!".
CTA: "Send this to the mate who parks under the only tree."

Format: POV humour, no voiceover, ~8.6 s. Drawn in code (van_kit beach), brand tokens, procedural sound.
Everything that matters is written on screen. No product claim. Times and temperatures are fiction.
Usage (from the repository root):
  python3 -I drafts/2026-12-28_ShadeChasePOV/render_shadechase_pov.py <out_dir>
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
                     comp, contact_sheet, faded, finish, jakarta, lerp, make_background, make_cta,
                     make_signature, make_static, match_loudness, probe, smooth, text_block)
from van_kit import VAN_W, Road, col_mix, paste, van_art  # noqa: E402

BASE = "Eazy88_TikTok_ShadeChasePOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: YOU PARKED IN", "*THE ONLY SHADE*", "AT 7 AM."]
PUNCH = ["YOU, ALL DAY:", "*CHASING THE SHADE.*"]
CTA = ["SEND THIS TO THE MATE WHO", "*PARKS UNDER THE ONLY TREE*"]

T_LAPSE = 0.35           # first action: the sun starts racing across the sky
T_LAPSE_END = 3.75       # 7 am -> 3 pm
T_REV, REV_D = 4.0, 0.45
T_PUNCH = 4.35
T_MORE = 5.0             # 6 pm: "STILL 38°C?!"
T_CTA = 5.9
T_SIG = 6.5
DUR = 8.6
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380

OUTL = TOK["n800"]
S_VAN = 1.4
GY = 1262
VW = VAN_W * S_VAN
TREE_X = 540
SHADE_W = 560


def lapse_u(t):
    return smooth(clamp((t - T_LAPSE) / (T_LAPSE_END - T_LAPSE)) * 0.92 + 0.04) if t >= T_LAPSE else 0.0


def sun_x(t):
    return lerp(120, 960, lapse_u(t))


def shade_c(t):
    """Centre of the tree's shade on the road: opposite the sun."""
    return 540 + (540 - sun_x(t)) * 0.57


def van_path():
    """Van centre per frame: it sits still until the shade has slid ~150 px away, then reverses into it."""
    n = int(round(DUR * FPS)) + 1
    xs, moves = np.zeros(n), []
    c, mv = shade_c(0.0), None
    for i in range(n):
        t = i / FPS
        sc = shade_c(t)
        if mv is None and t < T_LAPSE_END + 0.1 and c - sc > 150:
            mv = (t, c, sc - 70)
            moves.append(t)
        if mv is not None:
            e = smooth((t - mv[0]) / 0.4)
            c = lerp(mv[1], mv[2], e)
            if e >= 1:
                mv = None
        xs[i] = c
    return xs, moves


def tree_art():
    """A lone gum tree: pale trunk, a few branches, clumpy canopy."""
    w, h, ss = 560, 600, 2
    im = Image.new("RGBA", (w * ss, h * ss), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    S = lambda *v: tuple(int(round(x * ss)) for x in v)  # noqa: E731
    bark, bark_d = C["neutral"], C["muted"]
    d.polygon([S(w / 2 - 34, h), S(w / 2 - 16, 250), S(w / 2 + 16, 250), S(w / 2 + 34, h)], fill=bark + (255,), outline=OUTL + (255,))
    for (x0, y0, x1, y1, wd) in ((w / 2 - 8, 330, w / 2 - 150, 210, 22), (w / 2 + 8, 300, w / 2 + 160, 190, 20), (w / 2, 260, w / 2 + 20, 120, 18)):
        d.line([S(x0, y0), S(x1, y1)], fill=bark + (255,), width=int(wd * ss))
    for yy in (420, 500, 560):
        d.line([S(w / 2 - 10, yy), S(w / 2 + 8, yy + 14)], fill=bark_d + (255,), width=3 * ss)
    dark, mid, lite = TOK["secondary_dark"], col_mix(TOK["secondary_dark"], C["green"], 0.45), C["green"]
    for (cx, cy, r, col) in ((130, 200, 110, dark), (430, 190, 115, dark), (280, 120, 130, dark), (190, 120, 90, mid),
                             (380, 110, 95, mid), (280, 210, 105, mid), (100, 240, 70, mid), (470, 240, 70, mid),
                             (240, 80, 60, lite), (350, 70, 55, lite), (160, 170, 45, lite), (420, 150, 45, lite)):
        d.ellipse(S(cx - r, cy - r * 0.72, cx + r, cy + r * 0.72), fill=col + (255,))
    return im.resize((w, h), Image.LANCZOS)


def therm_chip(text, size=38):
    f = jakarta(size, "ExtraBold")
    w = int(f.getlength(text) + 80 + 34)
    im = Image.new("RGBA", (w, 80), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 79), 40, fill=TOK["n800"] + (240,))
    d.rounded_rectangle((38, 14, 52, 52), 7, fill=C["cream"] + (255,))
    d.rounded_rectangle((42, 26, 48, 52), 3, fill=C["primary"] + (255,))
    d.ellipse((33, 46, 57, 70), fill=C["primary"] + (255,), outline=C["cream"] + (255,), width=3)
    d.text((80, 17), text, font=f, fill=C["cream"] + (255,))
    return im


def clock_label(t):
    if t >= T_MORE:
        return "6 PM · STILL 38°C"
    u = clamp((t - T_LAPSE) / (T_LAPSE_END - T_LAPSE)) if t >= T_LAPSE else 0.0
    hr = 7 + int(u * 8 + 1e-6)
    temp = 24 + round(18 * (hr - 7) / 8)
    h12 = hr if hr <= 12 else hr - 12
    return f"{h12} {'AM' if hr < 12 else 'PM'} · {temp}°C"


def shout(txt, size, col, angle):
    f = anton(int(size))
    tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(f.size * 1.5)), (0, 0, 0, 0))
    td = BlendDraw(tile, "RGBA")
    for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        td.text((20 + ox, 8 + oy), txt, font=f, fill=C["bg"] + (255,))
    td.text((20, 8), txt, font=f, fill=col + (255,))
    return tile.rotate(angle, expand=True, resample=Image.BICUBIC)


def sky_keys():
    day_top, hor = C["orange"], C["sun"]
    return [(0.0, col_mix(day_top, C["sunset"], 0.3), hor, 0.0), (T_LAPSE, col_mix(day_top, C["sunset"], 0.3), hor, 0.0),
            (1.8, col_mix(day_top, C["sun"], 0.35), C["cream"], 0.0), (T_LAPSE_END, day_top, hor, 0.0),
            (T_MORE - 0.05, day_top, hor, 0.0), (T_MORE + 0.3, C["primary"], C["sunset"], 0.08), (DUR, C["primary"], C["sunset"], 0.08)]


def sun(t, top, hz):
    if t >= T_MORE:
        q = smooth((t - T_MORE) / 0.3)
        return lerp(960, 1000, q), lerp(top + 130, hz - 40, q), 52, C["sunset"]
    x = sun_x(t)
    u = (x - 120) / 840
    return x, hz - 70 - 340 * math.sin(math.pi * (0.12 + 0.76 * u)), 54, C["cream"]


def make_music(moves):
    sy = Synth(28)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    put(m, sy.pluck(659.25, 0.3, 0.07), 0.0)
    put(m, sy.whoosh(0.4, 0.06), T_LAPSE - 0.05)
    t, k = T_LAPSE, 0
    while t < T_LAPSE_END:   # the day ticking by
        put(m, sy.tick(0.05 + 0.03 * (k % 2), 3000.0 if k % 2 else 2200.0), t)
        t += max(0.07, 0.17 - 0.006 * k)
        k += 1
    for j, f in enumerate((392.0, 493.88, 587.33, 783.99)):
        put(m, sy.pluck(f, 0.3, 0.05, decay=0.99), T_LAPSE + 0.1 + j * 0.8)
    for tm in moves:   # reversing beeper
        for b in range(3):
            put(m, sy.tone(1046.5, 0.09, 0.07, a=0.004, r=0.03, nh=3, tilt=1.6, detune=(0,)), tm + 0.02 + b * 0.15)
    put(m, sy.whoosh(0.45, 0.07), T_REV - 0.1)
    for i, f in enumerate((392.0, 369.99, 349.23, 329.63)):   # deflated
        put(m, sy.tone(f, 0.22 if i < 3 else 0.55, 0.11, a=0.02, r=0.12, nh=18, tilt=0.85, detune=(-3, 3), wah=(380, 1300),
                       glide=(f * 0.95, 0.05)), T_PUNCH + 0.05 + i * 0.25)
    put(m, sy.tone(523.25, 0.3, 0.09, a=0.005, r=0.1, nh=8, tilt=1.2, detune=(0,), glide=(880.0, 0.03)), T_MORE)
    put(m, sy.slap(0.1), T_MORE + 0.05)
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
    title_im, title_bottom, title_size = text_block(TITLE, 104, 860, 80, 318)
    punch_im, punch_bottom, punch_size = text_block(PUNCH, 120, 860, 80, 318)
    cta_im, cta_bottom = make_cta(CTA, punch_bottom + 46)
    sig_im, _ = make_signature(1296)
    assert title_bottom <= R_TOP_A and cta_bottom <= R_TOP_B, (title_bottom, cta_bottom)
    road = Road(DUR, lambda t: 0.0, sky_keys(), sun=sun, moon=None, terrain="beach", seed=28)
    van = van_art(surfboard=True)
    tree = tree_art()
    tree = tree.resize((int(tree.width * 0.86), int(tree.height * 0.86)), Image.LANCZOS)
    xs, moves = van_path()
    chips = {}
    beep = shout("BEEP BEEP", 64, C["sun"], 4)

    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        top = lerp(R_TOP_A, R_TOP_B, e)
        vc = xs[fi]
        vx = vc - VW / 2
        sc = shade_c(min(t, T_LAPSE_END))
        expo = clamp((abs(sc - vc) - (SHADE_W - VW) / 2) / VW * 1.6)   # share of the van out in the sun

        def behind(scene_, d_, ctx):
            paste(scene_, tree, TREE_X - tree.width / 2, GY - 44 - tree.height)

        def front(scene_, d_, ctx):
            y_road = GY - 4
            d_.ellipse((sc - SHADE_W / 2, y_road - 48, sc + SHADE_W / 2, y_road + 48), fill=TOK["n800"] + (150,))
            x0, x1 = max(sc - SHADE_W / 2 + 30, vx), min(sc + SHADE_W / 2 - 30, vx + VW)
            if x1 > x0:   # the shaded part of the van
                d_.rectangle((x0, ctx["van_y"] + 4, x1, GY - 2), fill=C["ink_deep"] + (105,))
            if expo > 0.15:   # heat shimmer over the sunny part
                for k in range(4):
                    xk = vx + VW * (0.15 + 0.23 * k)
                    pts = [(xk + 10 * math.sin(t * 14 + k + j * 0.9), ctx["van_y"] - 20 - j * 16) for j in range(7)]
                    d_.line(pts, fill=C["sunset"] + (int(200 * expo),), width=5)

        scene, ctx = road.draw(t, S_VAN, vx, GY, top, van, behind_van=behind, front_of_van=front, bounce=0.0, headlights=False)
        ga = 1 - clamp((t - (T_REV - 0.2)) / 0.2) if t < T_MORE else 1.0
        lab = clock_label(t)
        if lab not in chips:
            chips[lab] = therm_chip(lab)
            assert chips[lab].width <= 860
        if ga > 0:
            comp(scene, faded(chips[lab], ga if t < T_MORE else clamp((t - T_MORE) / 0.12)), 80, top + 28)
        for tm in moves:
            q = t - tm
            if 0 <= q < 0.75:
                comp(scene, faded(beep, min(1.0, q / 0.08) * (1 - clamp((q - 0.55) / 0.2))), clamp(vc - beep.width / 2, 60, 1020 - beep.width), top + 130)
        if t >= T_MORE:
            q = t - T_MORE
            sh = shout("STILL 38°C?!", 84 * (1 + 0.25 * math.exp(-q * 9)), C["sun"], 5)
            comp(scene, faded(sh, clamp(q / 0.1)), 940 - sh.width, top + 120)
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
    mp4 = finish(OUT, BASE, os.path.join(tmp, "video.mp4"), make_music(moves), tmp)
    loud_fix_db = match_loudness(mp4, tmp)
    times = [0.03, 0.4, 0.8, 1.2, 1.5, 1.9, 2.3, 2.7, 3.1, 3.5, 3.8, 4.2, 4.6, 5.1, 5.5, 6.3, 7.4, 8.5]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"lapse": [T_LAPSE, T_LAPSE_END], "van_moves": [round(x, 2) for x in moves], "reveal": [T_REV, T_REV + REV_D],
                       "punch": T_PUNCH, "still_hot": T_MORE, "cta": T_CTA, "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
