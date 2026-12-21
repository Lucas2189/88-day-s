"""Eazy88 POV clip (Christmas, hostel) — "Hostel Secret Santa. $10 limit."
Four wrapped presents open one by one: one thong (left foot only), a spork, half a pack of noodles, almost-empty
sunscreen. Then the big one, for you. Punch: "Your gift: your own leftovers." (a tub labelled "MINE!! DO NOT TOUCH",
from the hostel fridge). CTA: "Send this to your hostel crew."

Format: POV humour, no voiceover, ~8.6 s. Everything drawn in code (generic items, no brands, no alcohol), brand
tokens, procedural sound (an original bell jingle, not a carol). Everything that matters is written on screen.
Usage (from the repository root):
  python3 -I drafts/2026-12-24_SecretSantaPOV/render_secretsanta_pov.py <out_dir>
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

BASE = "Eazy88_TikTok_SecretSantaPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: HOSTEL", "SECRET SANTA.", "*$10 LIMIT.*"]
PUNCH = ["YOUR GIFT:", "*YOUR OWN LEFTOVERS.*"]
CTA = ["SEND THIS TO", "YOUR *HOSTEL CREW*"]

SS = 2
OUTL = TOK["n800"]
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380
GIFTS = [   # (time it opens, item, label line 1, line 2, box colour, ribbon colour)
    (0.35, "thong", "ONE THONG", "(LEFT FOOT ONLY)", C["primary"], C["sun"]),
    (1.15, "spork", "A SPORK", "(PRE-LOVED)", C["green"], C["cream"]),
    (1.95, "noodles", "NOODLES", "(HALF A PACK)", C["sunset"], C["green"]),
    (2.75, "sunscreen", "SUNSCREEN", "(ALMOST EMPTY)", TOK["primary_dark"], C["sun"]),
]
CARD_W, ITEM_H = 400, 186
CARD_XY = [(80, 716), (540, 716), (80, 1014), (540, 1014)]
T_OUT = 3.45          # the four presents slide away
T_BIG = 3.6           # your present drops in
T_REV, REV_D = 4.0, 0.45
T_OPEN = 4.25         # ...and opens
T_PUNCH = 4.35
T_THANKS = 5.1
T_CTA = 5.9
T_SIG = 6.5
DUR = 8.6


def canvas(w, h):
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    return im, BlendDraw(im, "RGBA"), (lambda *v: tuple(int(round(x * SS)) for x in v))


def down(im):
    return im.resize((im.width // SS, im.height // SS), Image.LANCZOS)


def box_art(w, h, col, rib):
    """A wrapped present: body + separate lid (so the lid can fly off)."""
    body, d, S = canvas(w, h)
    d.rounded_rectangle(S(4, 4, w - 4, h - 4), 14 * SS, fill=col + (255,), outline=OUTL + (255,), width=5 * SS)
    d.rectangle(S(w / 2 - 14, 4, w / 2 + 14, h - 4), fill=rib + (255,))
    for k in range(4):   # dotted wrapping paper
        for j in range(3):
            x, y = 26 + k * (w - 52) / 3, 30 + j * (h - 60) / 2
            if abs(x - w / 2) > 30:
                d.ellipse(S(x - 6, y - 6, x + 6, y + 6), fill=col_mix(col, C["cream"], 0.45) + (255,))
    lw, lh = w + 24, int(h * 0.26)
    lid, d2, S2 = canvas(lw, lh + 46)
    d2.rounded_rectangle(S2(4, 46, lw - 4, lh + 42), 12 * SS, fill=col_mix(col, OUTL, 0.15) + (255,), outline=OUTL + (255,), width=5 * SS)
    d2.rectangle(S2(lw / 2 - 14, 46, lw / 2 + 14, lh + 42), fill=rib + (255,))
    for sx in (-1, 1):   # bow
        d2.ellipse(S2(lw / 2 + sx * 8 - 34 + sx * 22, 6, lw / 2 + sx * 8 + 34 + sx * 22, 52), fill=rib + (255,), outline=OUTL + (255,), width=4 * SS)
    d2.ellipse(S2(lw / 2 - 14, 22, lw / 2 + 14, 50), fill=col_mix(rib, OUTL, 0.2) + (255,), outline=OUTL + (255,), width=3 * SS)
    return down(body), down(lid)


def item_art(kind, w=CARD_W, h=ITEM_H):
    im, d, S = canvas(w, h)
    cx, cy = w / 2, h / 2
    ow = 5 * SS
    if kind == "thong":   # a single flip-flop, top view: wide toe end, narrow waist, round heel, Y strap
        sole = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ds = BlendDraw(sole, "RGBA")
        k = 0.8
        S = lambda *v: tuple(int(round(((x - cx) * k + cx if i % 2 == 0 else (x - cy) * k + cy) * SS))  # noqa: E731
                             for i, x in enumerate(v))
        for pad, col in ((5, OUTL), (0, C["green"])):
            ds.ellipse(S(cx - 54 - pad, cy - 94 - pad, cx + 54 + pad, cy + 6 + pad), fill=col + (255,))
            ds.ellipse(S(cx - 44 - pad, cy - 4 - pad, cx + 44 + pad, cy + 92 + pad), fill=col + (255,))
            ds.rectangle(S(cx - 42 - pad, cy - 40, cx + 42 + pad, cy + 40), fill=col + (255,))
        ds.ellipse(S(cx - 38, cy - 80, cx + 38, cy - 6), fill=TOK["secondary_dark"] + (255,))   # worn footprint
        ds.ellipse(S(cx - 30, cy + 14, cx + 30, cy + 78), fill=TOK["secondary_dark"] + (255,))
        for sx in (-1, 1):
            ds.line([S(cx, cy - 66), S(cx + sx * 46, cy + 2)], fill=OUTL + (255,), width=20 * SS)
            ds.line([S(cx, cy - 66), S(cx + sx * 46, cy + 2)], fill=C["primary"] + (255,), width=13 * SS)
        ds.ellipse(S(cx - 10, cy - 76, cx + 10, cy - 56), fill=C["sun"] + (255,), outline=OUTL + (255,), width=3 * SS)
        im.alpha_composite(sole.rotate(-22, resample=Image.BICUBIC))
    elif kind == "spork":
        sp = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ds = BlendDraw(sp, "RGBA")
        ds.rounded_rectangle(S(cx - 13, cy - 10, cx + 13, cy + 90), 12 * SS, fill=C["orange"] + (255,), outline=OUTL + (255,), width=ow)
        ds.ellipse(S(cx - 42, cy - 88, cx + 42, cy + 4), fill=C["orange"] + (255,), outline=OUTL + (255,), width=ow)
        for k in (-1, 0, 1):   # tines
            ds.rounded_rectangle(S(cx + k * 22 - 7, cy - 98, cx + k * 22 + 7, cy - 62), 6 * SS, fill=C["orange"] + (255,), outline=OUTL + (255,), width=4 * SS)
        ds.ellipse(S(cx - 30, cy - 70, cx + 30, cy - 6), fill=col_mix(C["orange"], C["sun"], 0.5) + (255,))
        im.alpha_composite(sp.rotate(-35, resample=Image.BICUBIC))
    elif kind == "noodles":   # half a packet, torn open, a few noodles spilling
        d.polygon([S(cx - 110, cy - 50), S(cx - 60, cy - 66), S(cx - 20, cy - 52), S(cx + 30, cy - 70), S(cx + 70, cy - 54),
                   S(cx + 110, cy - 64), S(cx + 110, cy + 74), S(cx - 110, cy + 74)], fill=C["sun"] + (255,), outline=OUTL + (255,))
        d.line([S(cx - 110, cy - 50), S(cx - 60, cy - 66), S(cx - 20, cy - 52), S(cx + 30, cy - 70), S(cx + 70, cy - 54),
                S(cx + 110, cy - 64)], fill=OUTL + (255,), width=ow)
        d.rectangle(S(cx - 110, cy + 40, cx + 110, cy + 74), fill=C["primary"] + (255,))
        d.rectangle(S(cx - 108, cy - 50, cx + 108, cy + 72), outline=OUTL + (255,), width=ow)
        f = anton(34 * SS)
        d.text(S(cx - f.getlength("NOODLES") / SS / 2, cy - 30), "NOODLES", font=f, fill=TOK["primary_dark"] + (255,))
        for k in range(5):
            x0 = cx - 70 + k * 34
            pts = [S(x0 + 10 * math.sin(j * 1.3 + k), cy - 60 - j * 6) for j in range(6)]
            d.line(pts, fill=C["cream"] + (255,), width=5 * SS)
    elif kind == "sunscreen":   # a squeezed, almost empty tube
        d.polygon([S(cx - 100, cy - 20), S(cx + 60, cy - 44), S(cx + 62, cy + 44), S(cx - 100, cy + 18)],
                  fill=C["cream"] + (255,), outline=OUTL + (255,))
        d.line([S(cx - 100, cy - 20), S(cx + 60, cy - 44), S(cx + 62, cy + 44), S(cx - 100, cy + 18), S(cx - 100, cy - 20)],
               fill=OUTL + (255,), width=ow)
        for k in range(4):   # crumples
            x = cx - 80 + k * 26
            d.line([S(x, cy - 14 + k), S(x + 10, cy + 12 - k)], fill=C["muted"] + (255,), width=4 * SS)
        d.rounded_rectangle(S(cx + 58, cy - 30, cx + 104, cy + 30), 10 * SS, fill=C["sunset"] + (255,), outline=OUTL + (255,), width=ow)
        f = jakarta(24 * SS, "ExtraBold")
        d.text(S(cx - 4, cy - 16), "SPF", font=f, fill=TOK["primary_dark"] + (255,))
        d.ellipse(S(cx + 112, cy - 4, cx + 124, cy + 8), fill=C["cream"] + (255,), outline=OUTL + (255,), width=3 * SS)   # last drop
    return down(im)


def label_chip(l1, l2, w=CARD_W):
    f1, f2 = anton(44), jakarta(27, "ExtraBold")
    h = 98
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, h - 1), 22, fill=TOK["n800"] + (240,))
    d.text((w / 2 - f1.getlength(l1) / 2, 2), l1, font=f1, fill=C["cream"] + (255,))
    d.text((w / 2 - f2.getlength(l2) / 2, 60), l2, font=f2, fill=C["orange"] + (255,))
    return im


def tub_art(w=470, h=300):
    """Your own leftovers: a plastic tub with a masking-tape label."""
    im, d, S = canvas(w, h)
    d.rounded_rectangle(S(30, 70, w - 30, h - 10), 30 * SS, fill=col_mix(C["cream"], C["muted"], 0.25) + (255,), outline=OUTL + (255,), width=6 * SS)
    d.rounded_rectangle(S(46, 110, w - 46, h - 26), 22 * SS, fill=C["sun"] + (255,))                 # the food inside
    rng = np.random.default_rng(24)
    for _ in range(40):
        x, y = rng.uniform(60, w - 60), rng.uniform(120, h - 36)
        d.ellipse(S(x - 5, y - 3, x + 5, y + 3), fill=(C["cream"], C["orange"], C["green"])[int(rng.integers(3))] + (255,))
    d.rounded_rectangle(S(14, 40, w - 14, 90), 16 * SS, fill=C["green"] + (255,), outline=OUTL + (255,), width=6 * SS)  # lid
    tape = Image.new("RGBA", im.size, (0, 0, 0, 0))
    dt = BlendDraw(tape, "RGBA")
    tw0, ty0 = 70, 130
    dt.rectangle(S(tw0, ty0, w - 70, ty0 + 110), fill=C["cream"] + (255,), outline=col_mix(C["cream"], C["muted"], 0.6) + (255,), width=3 * SS)
    f1, f2 = anton(64 * SS), jakarta(30 * SS, "ExtraBold")
    dt.text(S(w / 2 - f1.getlength("MINE!!") / SS / 2, ty0 - 4), "MINE!!", font=f1, fill=C["primary"] + (255,))
    dt.text(S(w / 2 - f2.getlength("DO NOT TOUCH") / SS / 2, ty0 + 70), "DO NOT TOUCH", font=f2, fill=OUTL + (255,))
    im.alpha_composite(tape.rotate(-4, resample=Image.BICUBIC, center=(w * SS / 2, (ty0 + 55) * SS)))
    return down(im)


def from_chip():
    f = jakarta(32, "ExtraBold")
    lab = "FROM THE HOSTEL FRIDGE"
    w = int(f.getlength(lab) + 56)
    im = Image.new("RGBA", (w, 66), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 65), 33, fill=TOK["n800"] + (240,))
    d.text((28, 13), lab, font=f, fill=C["cream"] + (255,))
    return im


def shout(txt, size, col, angle):
    f = anton(int(size))
    tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(f.size * 1.5)), (0, 0, 0, 0))
    td = BlendDraw(tile, "RGBA")
    for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        td.text((20 + ox, 8 + oy), txt, font=f, fill=C["bg"] + (255,))
    td.text((20, 8), txt, font=f, fill=col + (255,))
    return tile.rotate(angle, expand=True, resample=Image.BICUBIC)


def room_bg():
    """Hostel common room: warm wall, a strand of tinsel, a table edge."""
    im = Image.new("RGBA", (W, H), C["bg"] + (255,))
    d = BlendDraw(im, "RGBA")
    d.rectangle((0, 600, W, 1400), fill=col_mix(TOK["n800"], TOK["primary_dark"], 0.25) + (255,))
    for k in range(13):   # tinsel garland along the top of the wall
        x = k * 90 - 10
        d.arc((x, 640, x + 90, 720), 0, 180, fill=(C["green"] if k % 2 else C["sun"]) + (255,), width=8)
    d.rectangle((0, 1300, W, 1400), fill=TOK["primary_dark"] + (255,))                  # table
    d.rectangle((0, 1300, W, 1312), fill=C["sunset"] + (200,))
    return im


def make_music():
    sy = Synth(24)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    jingle = [987.77, 1174.66, 1318.5, 1174.66, 987.77, 880.0, 987.77, 1174.66]   # original motif
    t, k = 0.0, 0
    while t < T_OUT:
        put(m, sy.bell(jingle[k % 8], 0.05, 0.6), t)
        put(m, sy.tick(0.025, 7200.0), t + 0.11)
        t += 0.2
        k += 1
    for tg, *_ in GIFTS:   # rip of the paper, a hopeful "ta", then a "womp"
        put(m, sy.scratch(0.08), tg - 0.03)
        put(m, sy.pluck(783.99, 0.2, 0.08), tg + 0.05)
        for q, f in enumerate((440.0, 415.3)):
            put(m, sy.tone(f, 0.16, 0.07, a=0.01, r=0.08, nh=14, tilt=0.9, detune=(-3, 3), wah=(500, 1200)), tg + 0.3 + q * 0.18)
    put(m, sy.whoosh(0.45, 0.07), T_OUT)
    tt = T_BIG
    while tt < T_OPEN - 0.02:   # drum roll for the big one
        put(m, sy.snare(0.05 + 0.08 * (tt - T_BIG) / (T_OPEN - T_BIG)), tt)
        tt += 0.045
    put(m, sy.scratch(0.12), T_OPEN)
    for j, f in enumerate((783.99, 987.77, 1174.66)):
        put(m, sy.bell(f, 0.07, 0.7), T_OPEN + 0.02 + j * 0.04)
    for i, f in enumerate((392.0, 369.99, 349.23, 329.63)):   # deflated
        put(m, sy.tone(f, 0.22 if i < 3 else 0.6, 0.11, a=0.02, r=0.12, nh=18, tilt=0.85, detune=(-3, 3), wah=(380, 1300),
                       glide=(f * 0.95, 0.05)), T_PUNCH + 0.25 + i * 0.25)
    prog = [(392.0, 493.88, 587.33), (440.0, 523.25, 659.25), (349.23, 440.0, 523.25), (392.0, 493.88, 587.33)]
    t, k = 5.8, 0
    while t < DUR - 0.25:
        for j, f in enumerate(prog[(k // 2) % 4]):
            put(m, sy.pluck(f, 0.3, 0.07, decay=0.99), t + j * 0.01)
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
    title_im, title_bottom, title_size = text_block(TITLE, 100, 860, 80, 318)
    punch_im, punch_bottom, punch_size = text_block(PUNCH, 120, 860, 80, 318)
    cta_im, cta_bottom = make_cta(CTA, punch_bottom + 46)
    sig_im, _ = make_signature(1296)
    assert title_bottom <= R_TOP_A and cta_bottom <= R_TOP_B, (title_bottom, cta_bottom)
    room = room_bg()
    gifts = []
    for (tg, kind, l1, l2, col, rib), (x, y) in zip(GIFTS, CARD_XY):
        body, lid = box_art(230, 160, col, rib)
        gifts.append(dict(t=tg, item=item_art(kind), chip=label_chip(l1, l2), body=body, lid=lid, x=x, y=y))
    big_body, big_lid = box_art(420, 280, C["primary"], C["green"])
    tub = tub_art()
    fchip = from_chip()

    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        top = lerp(R_TOP_A, R_TOP_B, e)
        scene = room.copy()
        out = smooth((t - T_OUT) / 0.35) if t >= T_OUT else 0.0
        for gi, g in enumerate(gifts):
            if out >= 1:
                break
            sx = (-1 if g["x"] < 500 else 1) * 700 * out      # slide off to the sides
            cx, base = g["x"] + CARD_W / 2 + sx, g["y"] + ITEM_H
            q = t - g["t"]
            if q < 0:   # still wrapped: a little wiggle while it waits its turn
                wig = 3 * math.sin(t * 14 + gi) if q > -0.5 else 0.0
                comp(scene, g["body"], cx - g["body"].width / 2 + wig, base - g["body"].height)
                comp(scene, g["lid"], cx - g["lid"].width / 2 + wig, base - g["body"].height - g["lid"].height + 50)
                continue
            if q < 0.6:   # lid flies off, box body drops away
                lid = g["lid"].rotate(-140 * q, expand=True, resample=Image.BICUBIC)
                comp(scene, faded(lid, 1 - clamp(q / 0.5)), cx - lid.width / 2 + 260 * q, base - 260 - 700 * q + 1400 * q * q)
                comp(scene, faded(g["body"], 1 - clamp(q / 0.18)), cx - g["body"].width / 2, base - g["body"].height + 120 * q)
            k = 0.4 + 0.6 * ease_out_back(clamp(q / 0.28), 2.0)
            it = g["item"].resize((max(1, int(CARD_W * k)), max(1, int(ITEM_H * k))), Image.BICUBIC)
            comp(scene, faded(it, clamp(q / 0.08)), cx - it.width / 2, base - ITEM_H / 2 - it.height / 2)
            if q > 0.15:
                kc = 0.6 + 0.4 * ease_out_back(clamp((q - 0.15) / 0.22), 2.2)
                ch = g["chip"].resize((int(CARD_W * kc), int(g["chip"].height * kc)), Image.BICUBIC)
                comp(scene, ch, cx - ch.width / 2, base + 10 + (g["chip"].height - ch.height) / 2)
        if t >= T_BIG:   # your present: drops onto the table, shakes, opens
            q = t - T_BIG
            cx, base = 540, 1300
            drop = min(1.0, (q / 0.3) ** 2)
            by = lerp(-500, 0, drop) + (12 * math.sin(q * 40) * math.exp(-(q - 0.3) * 8) if q > 0.3 else 0)
            if t < T_OPEN:
                shake = 4 * math.sin(q * 50) * clamp((q - 0.3) / 0.2)
                comp(scene, big_body, cx - big_body.width / 2 + shake, base - big_body.height + by)
                comp(scene, big_lid, cx - big_lid.width / 2 + shake, base - big_body.height - big_lid.height + 60 + by)
            else:
                qo = t - T_OPEN
                if qo < 0.6:
                    lid = big_lid.rotate(120 * qo, expand=True, resample=Image.BICUBIC)
                    comp(scene, faded(lid, 1 - clamp(qo / 0.5)), cx - lid.width / 2 - 300 * qo,
                         base - big_body.height - 120 - 900 * qo + 1800 * qo * qo)
                    comp(scene, faded(big_body, 1 - clamp(qo / 0.2)), cx - big_body.width / 2, base - big_body.height + 140 * qo)
                k = 0.4 + 0.6 * ease_out_back(clamp(qo / 0.3), 1.8)
                tb = tub.resize((int(tub.width * k), int(tub.height * k)), Image.BICUBIC)
                comp(scene, faded(tb, clamp(qo / 0.08)), cx - tb.width / 2, 1135 - tb.height / 2)
                if qo > 0.35:
                    kc = 0.6 + 0.4 * ease_out_back(clamp((qo - 0.35) / 0.22), 2.2)
                    ch = fchip.resize((int(fchip.width * kc), int(fchip.height * kc)), Image.BICUBIC)
                    comp(scene, ch, 80 + (fchip.width - ch.width) / 2, 838 + (fchip.height - ch.height) / 2)
        if t >= T_THANKS:
            q = t - T_THANKS
            sh = shout("…THANKS?", 76 * (1 + 0.25 * math.exp(-q * 9)), C["sun"], 5)
            comp(scene, faded(sh, clamp(q / 0.1)), 950 - sh.width, 846)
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
    times = [0.03, 0.4, 0.6, 1.0, 1.4, 1.8, 2.2, 2.6, 3.1, 3.5, 3.8, 4.1, 4.4, 4.7, 5.3, 6.3, 7.4, 8.5]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"gifts_open": [g[0] for g in GIFTS], "gifts_out": T_OUT, "big_present": T_BIG,
                       "reveal": [T_REV, T_REV + REV_D], "big_opens": T_OPEN, "punch": T_PUNCH, "thanks": T_THANKS,
                       "cta": T_CTA, "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
