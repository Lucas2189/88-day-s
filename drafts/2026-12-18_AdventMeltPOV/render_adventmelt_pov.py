"""Eazy88 POV clip (Christmas, van) — "Your advent calendar, in a van, in Australia."
Close-up on the calendar propped on the van's dashboard, beach outside, heat rising. You open door 18: it pours.
Then every door starts dripping. Zoom out to the van on the beach in a Santa hat. Punch: "Day 18: chocolate soup."
"HO HO… HOT." CTA: "Send this to the mate spending Christmas in a van."

Format: POV humour, no voiceover, ~8.4 s. Drawn in code (calendar + dashboard close-up, van_kit beach), brand
tokens, procedural sound (an original bell tune, not a carol). Everything that matters is written on screen.
Usage (from the repository root):
  python3 -I drafts/2026-12-18_AdventMeltPOV/render_adventmelt_pov.py <out_dir>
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
from van_kit import Road, col_mix, van_art  # noqa: E402

BASE = "Eazy88_TikTok_AdventMeltPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: YOUR *ADVENT CALENDAR*", "IN A VAN,", "IN AUSTRALIA."]
PUNCH = ["DAY 18:", "*CHOCOLATE SOUP.*"]
CTA = ["SEND THIS TO THE MATE SPENDING", "*CHRISTMAS IN A VAN*"]

T_HAND0, T_HAND1 = 0.3, 0.85      # your finger reaches door 18
T_OPEN = 0.9
T_POUR = 1.15                     # it pours out of door 18
T_ALL = 2.2                       # ...then every closed door starts dripping
T_SAG = 3.1
T_REV, REV_D = 4.0, 0.6
T_PUNCH = 4.35
T_HOHO = 5.2
T_CTA = 5.9
T_SIG = 6.5
DUR = 8.4
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380

OUTL = TOK["n800"]
CHOC = col_mix(TOK["primary_dark"], TOK["n800"], 0.45)
CHOC_HI = col_mix(TOK["primary_dark"], C["sunset"], 0.25)
CAL = (250, 760, 830, 1250)       # calendar box on screen
COLS, ROWS = 6, 4
TODAY = 18


def door_box(n):
    i = n - 1
    c, r = i % COLS, i // COLS
    x0, y0, x1, y1 = CAL
    gx, gy = 16, 16
    top = y0 + 96
    cw = (x1 - x0 - gx * (COLS + 1)) / COLS
    ch = (y1 - top - gy * (ROWS + 1)) / ROWS
    bx = x0 + gx + c * (cw + gx)
    by = top + gy + r * (ch + gy)
    return bx, by, bx + cw, by + ch


def dashboard_bg():
    """Inside the van: windscreen view of the beach (bright), dashboard at the bottom."""
    im = Image.new("RGB", (W, H), C["bg"])
    d = ImageDraw.Draw(im, "RGBA")
    for y in range(600, 1000, 4):   # sky
        e = clamp((y - 600) / 400)
        d.rectangle((0, y, W, y + 4), fill=col_mix(C["orange"], C["sun"], e ** 1.2) + (255,))
    d.ellipse((780, 640, 940, 800), fill=C["cream"] + (255,))
    for g, a in ((1.6, 60), (2.3, 30)):
        d.ellipse((860 - 80 * g, 720 - 80 * g, 860 + 80 * g, 720 + 80 * g), fill=C["cream"] + (a,))
    d.rectangle((0, 1000, W, 1060), fill=TOK["n800"] + (255,))          # sea
    d.rectangle((0, 1060, W, 1300), fill=C["sun"] + (255,))             # sand
    d.rectangle((0, 1060, W, 1074), fill=C["muted"] + (255,))
    d.rectangle((0, 1240, W, 1400), fill=TOK["n800"] + (255,))          # dashboard
    d.rectangle((0, 1240, W, 1252), fill=TOK["n600"] + (255,))
    d.rectangle((0, 600, 60, 1400), fill=C["orange"] + (255,))          # windscreen pillars
    d.rectangle((1020, 600, W, 1400), fill=C["orange"] + (255,))
    return im


def draw_calendar(scene, t, sag):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = BlendDraw(lay, "RGBA")
    x0, y0, x1, y1 = CAL
    d.rounded_rectangle((x0 + 10, y0 + 14, x1 + 10, y1 + 14), 22, fill=(0, 0, 0, 70))
    d.rounded_rectangle(CAL, 22, fill=C["cream"] + (255,), outline=OUTL + (255,), width=5)
    f = anton(64)
    lab = "ADVENT"
    d.text(((x0 + x1) / 2 - f.getlength(lab) / 2, y0 + 12), lab, font=f, fill=C["primary"] + (255,))
    for k, sx in enumerate((x0 + 40, x1 - 80)):   # holly
        for j in range(2):
            d.ellipse((sx + j * 18, y0 + 34 + (j % 2) * 8, sx + j * 18 + 26, y0 + 54 + (j % 2) * 8), fill=C["green"] + (255,))
        d.ellipse((sx + 14, y0 + 28, sx + 28, y0 + 42), fill=C["primary"] + (255,))
    fn = jakarta(34, "ExtraBold")
    for n in range(1, 25):
        bx0, by0, bx1, by1 = door_box(n)
        if n < TODAY:   # already opened (and eaten): empty slot, flap folded back
            d.rounded_rectangle((bx0, by0, bx1, by1), 10, fill=col_mix(C["cream"], C["muted"], 0.55) + (255,),
                                outline=col_mix(C["cream"], C["muted"], 0.8) + (255,), width=3)
            d.ellipse((bx0 + 18, by0 + 22, bx1 - 18, by1 - 22), fill=col_mix(C["cream"], C["muted"], 0.75) + (255,))
            d.rounded_rectangle((bx0 - 10, by0, bx0 + 4, by1), 5, fill=(C["green"], C["primary"], C["orange"])[n % 3] + (255,))
            continue
        col = (C["green"], C["primary"], C["orange"])[n % 3]
        if n == TODAY and t >= T_OPEN:
            e = smooth((t - T_OPEN) / 0.2)
            d.rounded_rectangle((bx0, by0, bx1, by1), 10, fill=CHOC + (255,))
            d.ellipse((bx0 + 14, by0 + 12, bx0 + 40, by0 + 26), fill=CHOC_HI + (200,))
            fw = (bx1 - bx0) * (1 - 0.85 * e)   # door flap swings open to the left
            d.rounded_rectangle((bx0 - (bx1 - bx0) * 0.25 * e, by0, bx0 - (bx1 - bx0) * 0.25 * e + fw, by1), 10,
                                fill=col + (255,), outline=OUTL + (255,), width=4)
            continue
        d.rounded_rectangle((bx0, by0, bx1, by1), 10, fill=col + (255,), outline=OUTL + (255,), width=4)
        num = str(n)
        d.text(((bx0 + bx1) / 2 - fn.getlength(num) / 2, (by0 + by1) / 2 - 24), num, font=fn, fill=C["cream"] + (255,))
        if n == TODAY and t < T_OPEN:   # today's door pulses
            p = 0.5 + 0.5 * math.sin(t * 12)
            d.rounded_rectangle((bx0 - 7, by0 - 7, bx1 + 7, by1 + 7), 14, outline=C["sun"] + (int(140 + 115 * p),), width=7)
    # drips: door 18 first, then every closed door
    for n in range(TODAY, 25):
        t0 = T_POUR if n == TODAY else T_ALL + 0.12 * (n - TODAY)
        if t < t0:
            continue
        bx0, by0, bx1, by1 = door_box(n)
        q = t - t0
        rng = np.random.default_rng(n)
        k = 3 if n == TODAY else 2
        for j in range(k):
            dx = bx0 + (bx1 - bx0) * (0.25 + 0.5 * j / max(1, k - 1)) + rng.uniform(-8, 8)
            ln = min(1248 - by1, (260 if n == TODAY else 160) * q * rng.uniform(0.8, 1.2) * (1 + q))
            w = (30 if n == TODAY else 20) * rng.uniform(0.8, 1.2)
            top = by1 - 18 if n != TODAY else by0 + (by1 - by0) * 0.6
            d.rounded_rectangle((dx - w / 2, top, dx + w / 2, by1 + ln), w / 2, fill=CHOC + (255,))
            d.ellipse((dx - w * 0.75, by1 + ln - w * 0.6, dx + w * 0.75, by1 + ln + w * 0.9), fill=CHOC + (255,))
        if n != TODAY:   # door bulges and goes glossy
            d.rounded_rectangle((bx0 + 6, by1 - 16, bx1 - 6, by1 + 2), 8, fill=CHOC + (255,))
    pool = clamp((t - T_POUR - 0.4) / 2.6)
    if pool > 0:   # chocolate pooling on the dashboard
        cx = (CAL[0] + CAL[2]) / 2 + 120
        rw = 80 + 300 * pool
        d.ellipse((cx - rw, 1236 - 10 - 14 * pool, cx + rw, 1252 + 14 * pool), fill=CHOC + (255,))
        d.ellipse((cx - rw * 0.5, 1236 - 4 - 10 * pool, cx - rw * 0.1, 1240), fill=CHOC_HI + (160,))
    if sag > 0:   # the whole thing droops in the heat
        lay = lay.transform(lay.size, Image.AFFINE, (1, 0.06 * sag, -0.06 * sag * 760, 0, 1 - 0.05 * sag, 0.05 * sag * 760),
                            resample=Image.BICUBIC)
    scene.alpha_composite(lay)


def finger(scene, t):
    """Your finger comes in from the right and taps door 18."""
    if t < T_HAND0 or t > T_POUR + 0.3:
        return
    e = smooth((t - T_HAND0) / (T_HAND1 - T_HAND0))
    back = smooth((t - T_OPEN) / 0.35)
    bx0, by0, bx1, by1 = door_box(TODAY)
    tx = lerp(1150, bx1 - 10, e) + 300 * back
    ty = lerp(1180, (by0 + by1) / 2, e) + 60 * back
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay, "RGBA")
    d.line([(tx, ty), (tx + 260, ty + 150)], fill=OUTL + (255,), width=58)
    d.line([(tx, ty), (tx + 260, ty + 150)], fill=C["cream"] + (255,), width=48)
    d.ellipse((tx - 26, ty - 26, tx + 26, ty + 26), fill=C["cream"] + (255,), outline=OUTL + (255,), width=5)
    d.line([(tx + 120, ty + 70), (tx + 320, ty + 190)], fill=OUTL + (255,), width=96)
    d.line([(tx + 120, ty + 70), (tx + 320, ty + 190)], fill=C["green"] + (255,), width=86)   # sleeve
    scene.alpha_composite(lay)


def heat_lines(scene, t, a):
    if a <= 0:
        return
    d = ImageDraw.Draw(scene, "RGBA")
    for k in range(7):
        x = 120 + k * 140
        ph = (t * 0.7 + k * 0.37) % 1.0
        y = 1240 - ph * 520
        pts = [(x + 14 * math.sin((y + j * 10) / 30 + t * 5), y + j * 10) for j in range(12)]
        d.line(pts, fill=C["cream"] + (int(140 * a * (1 - ph)),), width=5)


def thermo_chip(t):
    f = jakarta(36, "ExtraBold")
    lab = "INSIDE THE VAN"
    lvl = clamp((t - 0.2) / 3.0)
    w = int(f.getlength(lab) + 140)
    im = Image.new("RGBA", (w, 80), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 79), 40, fill=TOK["n800"] + (240,))
    d.rounded_rectangle((26, 12, 44, 58), 9, fill=C["cream"] + (255,))
    d.ellipse((18, 48, 52, 74), fill=C["primary"] + (255,))
    d.rounded_rectangle((31, 58 - 42 * lvl, 39, 64), 4, fill=C["primary"] + (255,))
    d.text((70, 19), lab, font=f, fill=C["cream"] + (255,))
    for i in range(int(lvl * 3.2)):
        d.text((70 + f.getlength(lab) + 10 + i * 18, 14), "!", font=anton(44), fill=C["sun"] + (255,))
    return im


def shout(txt, size, col, angle):
    f = anton(int(size))
    tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(f.size * 1.5)), (0, 0, 0, 0))
    td = BlendDraw(tile, "RGBA")
    for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        td.text((20 + ox, 8 + oy), txt, font=f, fill=C["bg"] + (255,))
    td.text((20, 8), txt, font=f, fill=col + (255,))
    return tile.rotate(angle, expand=True, resample=Image.BICUBIC)


def santa_hat(d, vx, van_y, s):
    """Santa hat on the van's roof (front end), plus a line of tinsel."""
    S = lambda x, y: (vx + x * s, van_y + y * s)  # noqa: E731
    d.polygon([S(206, 40), S(318, 40), S(300, -40), S(250, -70)], fill=C["primary"] + (255,))
    d.ellipse((*S(232, -92), *S(266, -58)), fill=C["cream"] + (255,))
    d.rounded_rectangle((*S(196, 30), *S(328, 50)), int(10 * s), fill=C["cream"] + (255,))
    for k in range(9):   # tinsel
        x = 20 + k * 36
        d.ellipse((*S(x, 98), *S(x + 16, 114)), fill=(C["green"] if k % 2 else C["sun"]) + (255,))


def make_music():
    sy = Synth(18)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    tune = [783.99, 783.99, 880.0, 783.99, 659.25, 698.46, 783.99, 587.33]   # original bell motif
    t = 0.0
    for f in tune:
        put(m, sy.bell(f, 0.09, 0.8), t)
        put(m, sy.tick(0.03, 7000.0), t)   # sleigh-ish shaker
        t += 0.14
    put(m, sy.tick(0.12, 2200.0), T_HAND1)   # tap
    put(m, sy.tone(523.25, 0.5, 0.08, a=0.01, r=0.1, nh=6, tilt=1.4, detune=(0,), glide=(261.63, 0.05)), T_OPEN)   # melting "bwoop"
    for k in range(5):   # drips
        put(m, sy.tone(1100.0 - 60 * k, 0.06, 0.09, a=0.002, r=0.04, nh=3, tilt=1.8, detune=(0,), glide=(1600.0, 0.0)),
            T_POUR + 0.2 + k * 0.38)
    t = T_ALL
    while t < T_REV:   # the bell tune again, detuning and sinking as everything melts
        for i, f in enumerate(tune[:4]):
            sink = 1 - 0.06 * clamp((t - T_ALL) / 1.6) - 0.01 * i
            put(m, sy.tone(f * sink, 0.12, 0.06, a=0.005, r=0.1, nh=5, tilt=1.5, detune=(-8, 8), vib=0.03, vib_rate=4.0,
                           vib_delay=0.0), t + i * 0.16)
        t += 0.7
    put(m, sy.whoosh(0.6, 0.1), T_REV - 0.1)
    for i, f in enumerate((392.0, 369.99, 349.23, 329.63)):   # deflated
        put(m, sy.tone(f, 0.24 if i < 3 else 0.6, 0.11, a=0.02, r=0.12, nh=18, tilt=0.85, detune=(-3, 3), wah=(380, 1300),
                       glide=(f * 0.95, 0.05)), T_PUNCH + 0.05 + i * 0.26)
    prog = [(392.0, 493.88, 587.33), (440.0, 523.25, 659.25), (349.23, 440.0, 523.25), (392.0, 493.88, 587.33)]
    t, k = 5.6, 0
    while t < DUR - 0.25:
        for j, f in enumerate(prog[(k // 2) % 4]):
            put(m, sy.pluck(f, 0.3, 0.07, decay=0.99), t + 0.25 + j * 0.01)
        t += 0.5
        k += 1
    for f in (783.99, 987.77, 1174.66):
        put(m, sy.bell(f, 0.06), DUR - 0.85)
    return sy.master(m, reverb=0.22, fade=0.3, sub=0.4)


def main():
    os.makedirs(OUT, exist_ok=True)
    tmp = os.path.join(OUT, "_tmp")
    os.makedirs(tmp, exist_ok=True)
    bg = make_background().convert("RGBA")
    static = make_static(HEADER, LABEL)
    title_im, title_bottom, title_size = text_block(TITLE, 110, 860, 80, 318)
    punch_im, punch_bottom, punch_size = text_block(PUNCH, 120, 860, 80, 318)
    cta_im, cta_bottom = make_cta(CTA, punch_bottom + 46)
    sig_im, _ = make_signature(1296)
    assert title_bottom <= R_TOP_A and cta_bottom <= R_TOP_B, (title_bottom, cta_bottom)
    dash = dashboard_bg().convert("RGBA")
    sky = [(0.0, C["orange"], C["sun"], 0.0), (DUR, C["orange"], C["sun"], 0.0)]
    road = Road(DUR, lambda t: 0.0, sky, sun=lambda t, top, hz: (860, top + 110, 64, C["cream"]), terrain="beach", seed=18)
    van = van_art(surfboard=True)

    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        top = lerp(R_TOP_A, R_TOP_B, e)
        if t < T_REV + REV_D:
            close = dash.copy()
            draw_calendar(close, t, smooth((t - T_SAG) / 0.8) if t >= T_SAG else 0.0)
            finger(close, t)
            heat_lines(close, t, clamp((t - 0.6) / 1.0))
            ga = 1 - clamp((t - T_REV) / 0.25)
            if ga > 0:
                comp(close, faded(thermo_chip(t), ga), 80, top + 30)
                if T_POUR <= t < T_POUR + 0.9:
                    q = t - T_POUR
                    sh = shout("DRIP…", 84 * (1 + 0.25 * math.exp(-q * 9)), C["cream"], -6)
                    comp(close, faded(sh, ga * (1 - clamp((q - 0.7) / 0.2))), 640, 1110)
        if e > 0:
            s = 1.6
            vx = 540 - 170 * s
            gy = 1250
            wide, ctx = road.draw(t, s, vx, gy, top, van, bounce=0.0, headlights=False)

            def hat(scene_):
                santa_hat(ImageDraw.Draw(scene_, "RGBA"), ctx["vx"], ctx["van_y"], s)
            hat(wide)
            if t >= T_HOHO:
                q = t - T_HOHO
                sh = shout("HO HO… HOT.", 80 * (1 + 0.25 * math.exp(-q * 9)), C["cream"], -5)
                comp(wide, faded(sh, clamp(q / 0.12)), 90, top + 10)
            scene = wide if t >= T_REV + REV_D else Image.blend(close, wide, e)
        else:
            scene = close
        scene = scene.copy()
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
    times = [0.03, 0.4, 0.8, 1.0, 1.4, 1.9, 2.4, 2.9, 3.4, 3.9, 4.2, 4.6, 5.0, 5.4, 6.2, 7.0, 7.8, 8.3]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"finger": [T_HAND0, T_HAND1], "door_opens": T_OPEN, "pour": T_POUR, "all_drip": T_ALL,
                       "sag": T_SAG, "reveal": [T_REV, T_REV + REV_D], "punch": T_PUNCH, "hoho": T_HOHO,
                       "cta": T_CTA, "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
