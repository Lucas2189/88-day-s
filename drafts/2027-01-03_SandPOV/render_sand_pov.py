"""Eazy88 POV clip (van) — "You parked at the beach for one swim."
The van at the beach on a bright day. Day 1: one quick swim (SPLASH!). Then the days tick by and the sand keeps
showing up: in the bed (SCRITCH.), in the rice (CRUNCH.), in your ears (…WHAT?), day 9: still sand (SIGH.).
A little pile grows under the side door. Punch: "The beach: now lives in your van." Then the side door slides
open and the sand pours out (SHHHHHH). CTA: "Send this to the mate with sand in their van."

Format: POV humour, no voiceover, ~8.6 s. Drawn in code (van_kit beach), brand tokens, procedural sound.
Everything that matters is written on screen. No product claim.
Usage (from the repository root):
  python3 -I drafts/2027-01-03_SandPOV/render_sand_pov.py <out_dir>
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
from van_kit import Road, col_mix, paste, van_art  # noqa: E402

BASE = "Eazy88_TikTok_SandPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: YOU PARKED", "AT THE BEACH", "*FOR ONE SWIM.*"]
PUNCH = ["THE BEACH:", "*NOW LIVES IN YOUR VAN.*"]
CTA = ["SEND THIS TO THE MATE WITH", "*SAND IN THEIR VAN*"]

T_SPLASH = 0.35                    # first action: the swim
DAY0 = "DAY 1 · ONE QUICK SWIM"
DAYS = [(1.2, "DAY 2 · SAND IN THE BED", "SCRITCH."), (2.0, "DAY 4 · SAND IN THE RICE", "CRUNCH."),
        (2.8, "DAY 6 · SAND IN YOUR EARS", "…WHAT?"), (3.4, "DAY 9 · STILL SAND.", "SIGH.")]
T_REV, REV_D = 4.0, 0.45
T_PUNCH = 4.35
T_DOOR = 5.0                       # the side door slides open: the sand pours out
POUR_D = 1.3
T_CTA = 5.9
T_SIG = 6.5
DUR = 8.6
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380

OUTL = TOK["n800"]
S_VAN = 1.6
GY = 1262
VX = 540 - 170 * S_VAN
SAND = col_mix(C["sun"], C["sunset"], 0.28)
SAND_D = col_mix(C["sun"], C["sunset"], 0.55)
DOOR = (58, 50, 146, 142)          # side-door hole in world units (van_art(door=False), mirrored)


def chip(text, size=38):
    f = jakarta(size, "ExtraBold")
    w = int(f.getlength(text) + 64)
    im = Image.new("RGBA", (w, 80), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 79), 40, fill=TOK["n800"] + (240,))
    d.text((32, 17), text, font=f, fill=C["cream"] + (255,))
    return im


def shout(txt, size, col, angle):
    f = anton(int(size))
    tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(f.size * 1.5)), (0, 0, 0, 0))
    td = BlendDraw(tile, "RGBA")
    for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        td.text((20 + ox, 8 + oy), txt, font=f, fill=C["bg"] + (255,))
    td.text((20, 8), txt, font=f, fill=col + (255,))
    return tile.rotate(angle, expand=True, resample=Image.BICUBIC)


def pile_h(t):
    """Height (screen px) of the sand pile under the side door."""
    h = 0.0
    for k, (td, _, _) in enumerate(DAYS):
        h += 12 * smooth((t - td) / 0.3)
    return h + 80 * smooth((t - T_DOOR - 0.1) / POUR_D)


def make_music():
    sy = Synth(103)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    beat, t, k = 0.25, 0.0, 0   # sunny ukulele-ish plucks
    mel = [659.25, 783.99, 880.0, 783.99, 659.25, 587.33, 523.25, 587.33]
    while t < T_REV - 0.1:
        put(m, sy.pluck(mel[k % 8], 0.22, 0.07, decay=0.99), t)
        if k % 2 == 0:
            for j, f in enumerate((392.0, 523.25, 659.25)):
                put(m, sy.pluck(f, 0.3, 0.04, decay=0.99), t + j * 0.012)
        t += beat
        k += 1
    for j in range(3):   # soft waves
        put(m, sy.whoosh(0.9, 0.03), 0.1 + j * 1.3)
    put(m, sy.whoosh(0.25, 0.08), T_SPLASH)   # splash
    for j, f in enumerate((1318.5, 1567.98, 1975.53)):
        put(m, sy.bell(f, 0.04, 0.4), T_SPLASH + 0.04 + j * 0.03)
    td = [d[0] for d in DAYS]
    for j in range(6):   # scritch
        put(m, sy.tick(0.03, 5200.0 - 400 * (j % 2)), td[0] + j * 0.05)
    for j in range(3):   # crunch
        put(m, sy.snare(0.06), td[1] + j * 0.11)
    put(m, sy.tone(440.0, 0.35, 0.06, a=0.04, r=0.1, nh=4, tilt=1.8, detune=(0,), wah=(250, 600)), td[2])   # muffled ears
    put(m, sy.tone(523.25, 0.5, 0.08, a=0.03, r=0.15, nh=10, tilt=1.0, detune=(-3, 3), glide=(392.0, 0.1)), td[3])   # sigh
    put(m, sy.whoosh(0.45, 0.06), T_REV - 0.1)
    for i, f in enumerate((392.0, 369.99, 349.23, 329.63)):   # deflated
        put(m, sy.tone(f, 0.22 if i < 3 else 0.5, 0.09, a=0.02, r=0.12, nh=18, tilt=0.85, detune=(-3, 3), wah=(380, 1300),
                       glide=(f * 0.95, 0.05)), T_PUNCH + 0.05 + i * 0.22)
    put(m, sy.whoosh(0.3, 0.07), T_DOOR - 0.05)   # door slides
    put(m, sy.tick(0.1, 1800.0), T_DOOR + 0.22)
    for j in range(5):   # sand pouring: shhhhh
        put(m, sy.whoosh(0.5, 0.05), T_DOOR + 0.1 + j * 0.25)
    prog = [(392.0, 493.88, 587.33), (440.0, 523.25, 659.25), (349.23, 440.0, 523.25), (392.0, 493.88, 587.33)]
    t, k = 5.75, 0
    while t < DUR - 0.25:
        for j, f in enumerate(prog[(k // 2) % 4]):
            put(m, sy.pluck(f, 0.3, 0.06, decay=0.99), t + j * 0.01)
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
    day_top, hor = C["orange"], C["sun"]
    sky = [(0.0, col_mix(day_top, C["sun"], 0.3), C["cream"], 0.0), (DUR, col_mix(day_top, C["sun"], 0.3), C["cream"], 0.0)]

    def sun(t, top, hz):
        return 880, top + 120, 54, C["cream"]
    road = Road(DUR, lambda t: 0.0, sky, sun=sun, moon=None, terrain="beach", seed=103)
    van_shut = van_art(surfboard=True)
    van_open = van_art(surfboard=True, door=False)
    chips = {}
    shouts = {lab: shout(sh, 84, C["cream"] if sh != "CRUNCH." else C["sun"], (-5, 6, -4, 5)[i])
              for i, (_, lab, sh) in enumerate(DAYS)}
    splash = shout("SPLASH!", 92, C["cream"], -6)
    shh = shout("SHHHHHH…", 96, C["cream"], -4)
    rng = np.random.default_rng(3)
    grains = rng.uniform(0, 1, (90, 4))

    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        top = lerp(R_TOP_A, R_TOP_B, e)
        door_open = t >= T_DOOR + 0.2
        slide = clamp((t - T_DOOR) / 0.2)

        def behind(scene_, d_, ctx):
            if T_SPLASH <= t < T_SPLASH + 0.9:   # splash in the sea behind the van
                q = t - T_SPLASH
                hz = ctx["hz"]
                for k in range(14):
                    ang = math.pi * (0.15 + 0.7 * k / 13)
                    r = 160 * q
                    x = 880 + r * math.cos(ang) * 1.2
                    y = hz - r * math.sin(ang) * 1.4 + 300 * q * q
                    a = int(255 * (1 - q / 0.9))
                    d_.ellipse((x - 9, y - 9, x + 9, y + 9), fill=C["cream"] + (a,))

        def front(scene_, d_, ctx):
            s, vx, vy = ctx["s"], ctx["vx"], ctx["van_y"]
            x0, y0, x1, y1 = (vx + DOOR[0] * s, vy + DOOR[1] * s, vx + DOOR[2] * s, vy + DOOR[3] * s)
            if slide > 0 and not door_open:   # the door sliding back
                d_.rounded_rectangle((x0, y0, x0 + (x1 - x0) * slide, y1), 8, fill=C["ink_deep"] + (255,))
            if door_open:   # inside: sand up to the windows
                d_.rectangle((x0 + 4, y0 + (y1 - y0) * 0.38, x1 - 4, y1 - 2), fill=SAND + (255,))
                for k in range(6):
                    cx = x0 + (x1 - x0) * (0.1 + 0.16 * k)
                    d_.ellipse((cx - 26, y0 + (y1 - y0) * 0.38 - 12, cx + 26, y0 + (y1 - y0) * 0.38 + 12), fill=SAND + (255,))
            # the pile under the door
            h = pile_h(t)
            if h > 1:
                cx = (x0 + x1) / 2 - 10
                w = 46 + 2.6 * h
                d_.chord((cx - w, GY - h, cx + w, GY + h), 180, 360, fill=SAND + (255,), outline=SAND_D + (255,), width=3)
            # the pour: a stream from the door sill down to the pile, with grains flying
            q = t - T_DOOR - 0.2
            if 0 <= q < POUR_D:
                fl = 1 - clamp((q - POUR_D + 0.35) / 0.35)
                sx0, sx1 = x0 + 10, x1 - 10
                pts = [(sx0, y1 - 4), (sx1, y1 - 4)]
                for j in range(8):
                    u = j / 7
                    pts.append((sx1 + 30 * u + 6 * math.sin(t * 20 + j), lerp(y1, GY - pile_h(t) * 0.5, u)))
                pts += [(sx0 - 30 + 6 * math.sin(t * 17), GY - pile_h(t) * 0.5)]
                d_.polygon(pts, fill=SAND + (int(255 * fl),))
                for g in grains:
                    ph = (q * 1.6 + g[0]) % 1.0
                    gx = lerp(sx0, sx1, g[1]) + (g[2] - 0.5) * 220 * ph
                    gy = y1 + (GY - y1) * ph - 60 * math.sin(math.pi * ph) * g[3]
                    rr = 3 + 3 * g[3]
                    d_.ellipse((gx - rr, gy - rr, gx + rr, gy + rr), fill=SAND_D + (int(230 * fl),))
            # each new day, a puff of sand out of the windows
            for td, _, _ in DAYS:
                pq = t - td
                if 0 <= pq < 0.7:
                    for k in range(18):
                        g = grains[k]
                        gx = vx + (40 + 260 * g[1]) * s + (g[2] - 0.5) * 160 * pq
                        gy = vy + 60 * s - 120 * pq * g[3] + 260 * pq * pq
                        a = int(240 * (1 - pq / 0.7))
                        d_.ellipse((gx - 5, gy - 5, gx + 5, gy + 5), fill=SAND_D + (a,))
        van = van_open if door_open else van_shut
        scene, ctx = road.draw(t, S_VAN, VX, GY, top, van, behind_van=behind, front_of_van=front, bounce=0.0, headlights=False)
        lab = DAY0
        for td, l, _ in DAYS:
            if t >= td:
                lab = l
        if lab not in chips:
            chips[lab] = chip(lab)
            assert chips[lab].width <= 860, lab
        ga = 1 - clamp((t - (T_REV - 0.2)) / 0.2)
        if ga > 0:
            comp(scene, faded(chips[lab], ga), 80, top + 28)
        if T_SPLASH <= t < T_SPLASH + 0.75:
            q = t - T_SPLASH
            sh = splash.resize((int(splash.width * (1 + 0.25 * math.exp(-q * 9))), int(splash.height * (1 + 0.25 * math.exp(-q * 9)))), Image.BICUBIC)
            comp(scene, faded(sh, 1 - clamp((q - 0.55) / 0.2)), 940 - sh.width, top + 130)
        for td, l, _ in DAYS:
            q = t - td
            if 0 <= q < 0.62 and t < T_REV:
                sh0 = shouts[l]
                k = 1 + 0.25 * math.exp(-q * 9)
                sh = sh0.resize((int(sh0.width * k), int(sh0.height * k)), Image.BICUBIC)
                comp(scene, faded(sh, 1 - clamp((q - 0.45) / 0.15)), 940 - sh.width, top + 130)
        if T_DOOR + 0.2 <= t < T_DOOR + 1.6:
            q = t - T_DOOR - 0.2
            k = 1 + 0.2 * math.exp(-q * 9)
            sh = shh.resize((int(shh.width * k), int(shh.height * k)), Image.BICUBIC)
            comp(scene, faded(sh, clamp(q / 0.08) * (1 - clamp((q - 1.2) / 0.2))), 940 - sh.width, top + 40)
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
    times = [0.03, 0.4, 0.7, 1.0, 1.3, 1.7, 2.1, 2.5, 2.9, 3.3, 3.6, 4.1, 4.5, 5.1, 5.4, 6.0, 7.2, 8.5]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"splash": T_SPLASH, "days": [d[0] for d in DAYS], "reveal": [T_REV, T_REV + REV_D],
                       "punch": T_PUNCH, "door": T_DOOR, "cta": T_CTA, "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
