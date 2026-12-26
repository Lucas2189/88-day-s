"""Eazy88 POV clip (hostel) — "You book a hostel bed for New Year's Eve."
A dorm bunk with a price tag: DEC 29 $32 -> DEC 30 $58 -> DEC 31 $189 (KA-CHING!), then the stickers slap on:
MIN. 3 NIGHTS, NON-REFUNDABLE, PAY NOW. Punch: "Same bunk. Six times the price." Then "TOWEL +$5".
CTA: "Send this to the mate who hasn't booked NYE yet."

Format: POV humour, no voiceover, ~8.6 s. Drawn in code, brand tokens, procedural sound.
Everything that matters is written on screen. Prices are made up for the joke (said in the caption); the conditions
(minimum stay, pay at booking, no refund) echo what budget guides warn about for Christmas / NYE.
Usage (from the repository root):
  python3 -I drafts/2026-12-29_NYEBunkPOV/render_nyebunk_pov.py <out_dir>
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
from van_kit import col_mix  # noqa: E402

BASE = "Eazy88_TikTok_NYEBunkPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: YOU BOOK A", "HOSTEL BED FOR", "*NEW YEAR'S EVE.*"]
PUNCH = ["SAME BUNK.", "*SIX TIMES THE PRICE.*"]
CTA = ["SEND THIS TO THE MATE WHO", "*HASN'T BOOKED NYE YET*"]

SS = 2
OUTL = TOK["n800"]
PRICES = [(0.0, "DEC 29", 32), (0.35, "DEC 30", 58), (1.3, "DEC 31 · NYE", 189)]
ROLL = 0.4
STICKERS = [   # (time it slaps on, text, colour, x, y, angle)
    (2.2, "MIN. 3 NIGHTS", C["sun"], 90, 880, 6),
    (2.8, "NON-REFUNDABLE", C["orange"], 100, 1000, -5),
    (3.4, "PAY NOW", C["green_l"], 130, 1125, 4),
]
T_REV, REV_D = 4.0, 0.45
T_PUNCH = 4.35
T_TOWEL = 5.0
T_CTA = 5.9
T_SIG = 6.5
DUR = 8.6
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380
FLOOR = 1300
TAG_CX, TAG_CY = 650, 1010


def canvas(w, h):
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    return im, BlendDraw(im, "RGBA"), (lambda *v: tuple(int(round(x * SS)) for x in v))


def down(im):
    return im.resize((im.width // SS, im.height // SS), Image.LANCZOS)


def room_bg():
    """Dorm wall, NYE streamers, a bunk bed with a ladder, the floor."""
    im = Image.new("RGBA", (W, H), C["bg"] + (255,))
    d = BlendDraw(im, "RGBA")
    d.rectangle((0, 600, W, 1400), fill=col_mix(TOK["n800"], TOK["primary_dark"], 0.25) + (255,))
    for k in range(14):   # streamers along the top of the wall
        x = k * 80 - 20
        d.line([(x, 690), (x + 40, 730), (x + 80, 690)], fill=(C["sun"] if k % 2 else C["orange"]) + (255,), width=7)
    d.rectangle((0, FLOOR, W, 1400), fill=TOK["primary_dark"] + (255,))
    d.rectangle((0, FLOOR, W, FLOOR + 10), fill=C["sunset"] + (200,))
    wood, wood_d = col_mix(TOK["primary_dark"], C["sunset"], 0.35), TOK["primary_dark"]
    x0, x1 = 170, 910
    for px in (x0, x1 - 34):   # posts
        d.rounded_rectangle((px, 770, px + 34, FLOOR + 6), 6, fill=wood + (255,), outline=OUTL + (255,), width=4)
    for (yb, lab) in ((900, "top"), (1180, "bottom")):
        d.rounded_rectangle((x0 + 20, yb - 70, x1 - 20, yb), 18, fill=C["cream"] + (255,), outline=OUTL + (255,), width=4)   # mattress
        d.rounded_rectangle((x0 + 20, yb - 40, x1 - 20, yb), 14, fill=col_mix(C["muted"], TOK["n600"], 0.3) + (255,))      # sheet
        d.rounded_rectangle((x0 + 50, yb - 110, x0 + 220, yb - 56), 22, fill=C["neutral"] + (255,), outline=OUTL + (255,), width=4)  # pillow
        d.rounded_rectangle((x0, yb, x1, yb + 26), 6, fill=wood + (255,), outline=OUTL + (255,), width=4)   # rail
    d.rounded_rectangle((x0, 800, x1, 822), 6, fill=wood + (255,), outline=OUTL + (255,), width=4)   # guard rail
    lx = x1 - 120   # ladder
    for px in (lx, lx + 70):
        d.rectangle((px, 926, px + 12, 1180), fill=wood_d + (255,))
    for ry in range(960, 1180, 52):
        d.rectangle((lx, ry, lx + 82, ry + 10), fill=wood_d + (255,))
    return im


def tag_art(date, price, k=1.0):
    """Price tag on a string: date line + big price + /NIGHT."""
    w, h = int(440 * k), int(230 * k)
    im, d, S = canvas(w + 20, h + 20)
    d.polygon([S(10, 70 * k), S(70 * k, 10), S(w + 10, 10), S(w + 10, h + 10), S(70 * k, h + 10), S(10, h - 50 * k)],
              fill=C["cream"] + (255,), outline=OUTL + (255,))
    d.line([S(10, 70 * k), S(70 * k, 10), S(w + 10, 10), S(w + 10, h + 10), S(70 * k, h + 10), S(10, h - 50 * k), S(10, 70 * k)],
           fill=OUTL + (255,), width=int(5 * SS))
    d.ellipse(S(40 * k, h / 2 - 4 * k, 64 * k, h / 2 + 20 * k), fill=TOK["n600"] + (255,))
    fd = jakarta(int(30 * k * SS), "ExtraBold")
    d.text(S(100 * k, 26 * k), date, font=fd, fill=TOK["n600"] + (255,))
    fp = anton(int(112 * k * SS))
    d.text(S(96 * k, 58 * k), f"${price}", font=fp, fill=C["primary"] + (255,))
    fn = jakarta(int(28 * k * SS), "ExtraBold")
    pw = fp.getlength(f"${price}") / SS
    d.text(S(104 * k + pw, 150 * k), "/NIGHT", font=fn, fill=OUTL + (255,))
    return down(im)


def sticker_art(txt, col, angle):
    f = anton(46)
    w = int(f.getlength(txt) + 48)
    im = Image.new("RGBA", (w, 84), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 83), 14, fill=col + (255,), outline=OUTL + (255,), width=5)
    d.text((24, 8), txt, font=f, fill=C["ink_deep"] + (255,))
    return im.rotate(angle, expand=True, resample=Image.BICUBIC)


def shout(txt, size, col, angle):
    f = anton(int(size))
    tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(f.size * 1.5)), (0, 0, 0, 0))
    td = BlendDraw(tile, "RGBA")
    for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        td.text((20 + ox, 8 + oy), txt, font=f, fill=C["bg"] + (255,))
    td.text((20, 8), txt, font=f, fill=col + (255,))
    return tile.rotate(angle, expand=True, resample=Image.BICUBIC)


def price_at(t):
    """(date label, displayed price, seconds since the last change)."""
    cur = PRICES[0]
    prev = PRICES[0]
    for p in PRICES:
        if t >= p[0]:
            prev, cur = cur, p
    q = t - cur[0]
    if cur is PRICES[0]:
        return cur[1], cur[2], 9.0
    e = smooth(clamp(q / ROLL))
    return cur[1], int(round(lerp(prev[2], cur[2], e))), q


def make_music():
    sy = Synth(29)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    bed = [(523.25, 659.25, 783.99), (587.33, 698.46, 880.0), (523.25, 659.25, 783.99), (493.88, 587.33, 783.99)]
    t, k = 0.0, 0
    while t < T_REV - 0.2:   # light party plucks
        for j, f in enumerate(bed[(k // 2) % 4]):
            put(m, sy.pluck(f, 0.22, 0.045, decay=0.99), t + j * 0.012)
        put(m, sy.tick(0.03, 6800.0), t + 0.125)
        t += 0.25
        k += 1
    for tp, _, _ in PRICES[1:]:   # the price rolls up
        for j in range(8):
            put(m, sy.tick(0.05, 2400.0 + 260 * j), tp + j * ROLL / 8)
    tk = PRICES[2][0] + ROLL   # KA-CHING
    put(m, sy.slap(0.14), tk)
    for j, f in enumerate((1318.5, 1567.98, 2093.0)):
        put(m, sy.bell(f, 0.08, 0.9), tk + 0.03 + j * 0.03)
    for ts, *_ in STICKERS:
        put(m, sy.slap(0.13), ts + 0.12)
        put(m, sy.tone(311.13, 0.14, 0.06, a=0.005, r=0.08, nh=10, tilt=1.0, detune=(-3, 3)), ts + 0.14)
    put(m, sy.whoosh(0.45, 0.07), T_REV - 0.1)
    for i, f in enumerate((392.0, 369.99, 349.23, 329.63)):   # deflated
        put(m, sy.tone(f, 0.22 if i < 3 else 0.55, 0.11, a=0.02, r=0.12, nh=18, tilt=0.85, detune=(-3, 3), wah=(380, 1300),
                       glide=(f * 0.95, 0.05)), T_PUNCH + 0.05 + i * 0.25)
    put(m, sy.slap(0.13), T_TOWEL + 0.12)
    put(m, sy.tone(440.0, 0.25, 0.08, a=0.005, r=0.08, nh=8, tilt=1.2, detune=(0,), glide=(880.0, 0.02)), T_TOWEL + 0.14)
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
    room = room_bg()
    stickers = [(ts, sticker_art(txt, col, ang), x, y) for ts, txt, col, x, y, ang in STICKERS]
    towel = sticker_art("TOWEL: +$5", C["cream"], -7)
    kaching = shout("KA-CHING!", 88, C["sun"], -6)
    tags = {}

    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        top = lerp(R_TOP_A, R_TOP_B, e)
        scene = room.copy()
        date, price, q = price_at(t)
        grow = 1.0 + 0.12 * (price - 32) / (189 - 32)
        key = (date, price, round(grow, 3))
        if key not in tags:
            tags[key] = tag_art(date, price, grow)
        tg = tags[key]
        sway = 4 * math.sin(t * 3.0)
        if q < 0.6:   # shake when the price changes
            sway += 9 * math.sin(q * 55) * math.exp(-q * 6)
        tr = tg.rotate(sway, expand=True, resample=Image.BICUBIC)
        sx, sy_ = TAG_CX, TAG_CY
        d = BlendDraw(scene, "RGBA")
        d.line([(sx - tg.width / 2 + 40, sy_ - 6), (640, 826)], fill=C["cream"] + (255,), width=4)   # string to the rail
        comp(scene, tr, sx - tr.width / 2, sy_ - tr.height / 2)
        for ts, im, x, y in stickers + [(T_TOWEL, towel, 600, 1180)]:
            if t < ts:
                continue
            qs = t - ts
            k = 1.6 - 0.6 * ease_out_back(clamp(qs / 0.16), 2.0)   # slaps down from bigger
            st = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.BICUBIC)
            comp(scene, faded(st, clamp(qs / 0.06)), x + im.width / 2 - st.width / 2, y + im.height / 2 - st.height / 2)
        tk = PRICES[2][0] + ROLL
        if t >= tk:
            qk = t - tk
            ka = clamp(qk / 0.08) * (1 - clamp((qk - 0.9) / 0.25))
            if ka > 0:
                kk = kaching.resize((int(kaching.width * (1 + 0.3 * math.exp(-qk * 9))), int(kaching.height * (1 + 0.3 * math.exp(-qk * 9)))), Image.BICUBIC)
                comp(scene, faded(kk, ka), 940 - kk.width, 770)
        scene.putalpha(Image.fromarray(np.minimum(np.asarray(scene.getchannel("A")), np.asarray(band_mask(top, R_BOT)))))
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
    times = [0.03, 0.4, 0.6, 0.9, 1.4, 1.8, 2.1, 2.4, 2.9, 3.3, 3.6, 3.9, 4.2, 4.6, 5.2, 6.3, 7.4, 8.5]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"prices": [[p[0], p[1], p[2]] for p in PRICES], "stickers": [s[0] for s in STICKERS],
                       "reveal": [T_REV, T_REV + REV_D], "punch": T_PUNCH, "towel": T_TOWEL, "cta": T_CTA,
                       "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
