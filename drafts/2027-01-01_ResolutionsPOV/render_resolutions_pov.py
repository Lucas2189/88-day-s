"""Eazy88 POV clip (New Year's Day) — "Your 2027 resolutions, Jan 1."
A notebook page: 2027 RESOLUTIONS. 1. UP AT 6 AM / 2. SAVE MONEY / 3. EAT HEALTHY / 4. NO PHONE IN BED.
The clock runs 12:01 am -> 2 pm and each one is crossed out by a stamp: WOKE UP AT 11 / $14 SMOOTHIE /
2-MINUTE NOODLES / 4 HRS SCREEN TIME. Punch: "Jan 1, 2 pm: new year, same noodles." Then the pen adds
"5. TRY AGAIN IN 2028". CTA (objective: comments): "What's your 2027 resolution? Tell us below."

Format: POV humour, no voiceover, ~8.6 s. Drawn in code, brand tokens, procedural sound.
Everything that matters is written on screen. Prices and times are made up for the joke. No product claim.
Usage (from the repository root):
  python3 -I drafts/2027-01-01_ResolutionsPOV/render_resolutions_pov.py <out_dir>
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "templates", "tools"))
from pov_kit import (C, FPS, H, SAFE, SR, TOK, W, BlendDraw, Encoder, Synth, anton, audio_report, band_mask,  # noqa: E402
                     clamp, comp, contact_sheet, ease_out_back, faded, finish, jakarta, lerp, make_background,
                     make_signature, make_static, match_loudness, probe, smooth, text_block)
from render_reel import draw_rich, fit_font, text_width  # noqa: E402
from van_kit import col_mix  # noqa: E402

BASE = "Eazy88_TikTok_ResolutionsPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: YOUR 2027", "*RESOLUTIONS*", "ON JAN 1."]
PUNCH = ["JAN 1, 2 PM:", "*NEW YEAR, SAME NOODLES.*"]
CTA = ["WHAT'S YOUR 2027 RESOLUTION?", "*TELL US BELOW*"]

R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380
NB_W, NB_H = 860, 600
ITEM_Y = [176 + 90 * i for i in range(5)]          # baselines of the lines on the page (local)
ITEMS = ["1. UP AT 6 AM", "2. SAVE MONEY", "3. EAT HEALTHY", "4. NO PHONE IN BED"]
T_WRITE = [0.35, 0.6, 0.85, 1.1]                    # first action: you write them, fast and proud
WRITE_D = 0.24
FAILS = [  # (time, clock label, stamp, stamp colour, angle)
    (1.6, "JAN 1 · 11 AM", "WOKE UP AT 11", C["primary"], -6),
    (2.15, "JAN 1 · 12 PM", "$14 SMOOTHIE", TOK["secondary_dark"], 5),
    (2.7, "JAN 1 · 1 PM", "2-MINUTE NOODLES", TOK["primary_dark"], -4),
    (3.25, "JAN 1 · 2 PM", "4 HRS SCREEN TIME", C["primary"], 6),
]
T_REV, REV_D = 4.0, 0.45
T_PUNCH = 4.35
T_AGAIN = 5.0
AGAIN = "5. TRY AGAIN IN 2028"
T_CTA = 5.9
T_SIG = 6.5
DUR = 8.6
OUTL = TOK["n800"]
INK = (38, 52, 92)                                   # ballpoint blue ink (drawing only, not a brand colour)
DESK = col_mix(TOK["n800"], TOK["primary_dark"], 0.35)


def notebook_base():
    im = Image.new("RGBA", (NB_W, NB_H), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((8, 14, NB_W - 2, NB_H - 2), 22, fill=(0, 0, 0, 90))                  # shadow
    d.rounded_rectangle((0, 6, NB_W - 10, NB_H - 10), 22, fill=C["cream"] + (255,), outline=OUTL + (255,), width=4)
    for y in ITEM_Y:
        d.line([(24, y + 10), (NB_W - 34, y + 10)], fill=C["neutral"] + (255,), width=3)
    d.line([(100, 20), (100, NB_H - 22)], fill=col_mix(C["primary"], C["cream"], 0.35) + (255,), width=3)   # margin
    for k in range(13):   # spiral rings along the top
        cx = 60 + k * 62
        d.ellipse((cx - 9, -4, cx + 9, 26), outline=TOK["n600"] + (255,), width=5)
    f = anton(60)
    d.text((122, 26), "2027 RESOLUTIONS", font=f, fill=INK + (255,))
    w = f.getlength("2027 RESOLUTIONS")
    pts = [(122 + w * u / 20, 104 + 4 * math.sin(u * 1.7)) for u in range(21)]
    d.line(pts, fill=INK + (255,), width=5)
    return im


def item_tile(txt, col=INK):
    f = jakarta(44, "ExtraBold")
    w = int(f.getlength(txt) + 8)
    im = Image.new("RGBA", (w, 64), (0, 0, 0, 0))
    BlendDraw(im, "RGBA").text((2, 4), txt, font=f, fill=col + (255,))
    return im


def stamp_tile(txt, col, angle):
    f = anton(38)
    w, h = int(f.getlength(txt) + 40), 66
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((3, 3, w - 3, h - 3), 14, fill=C["cream"] + (235,), outline=col + (255,), width=6)
    d.text((20, 5), txt, font=f, fill=col + (255,))
    return im.rotate(angle, expand=True, resample=Image.BICUBIC)


def pen_tile():
    im = Image.new("RGBA", (60, 220), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((16, 0, 44, 168), 10, fill=C["orange"] + (255,), outline=OUTL + (255,), width=3)
    d.rectangle((16, 130, 44, 168), fill=C["cream"] + (255,), outline=OUTL + (255,), width=3)
    d.polygon([(18, 166), (42, 166), (30, 214)], fill=C["cream"] + (255,), outline=OUTL + (255,))
    d.polygon([(26, 200), (34, 200), (30, 214)], fill=INK + (255,))
    return im.rotate(-28, expand=True, resample=Image.BICUBIC)   # tip ends up bottom-left


def clock_chip(text, size=38):
    f = jakarta(size, "ExtraBold")
    w = int(f.getlength(text) + 80 + 34)
    im = Image.new("RGBA", (w, 80), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 79), 40, fill=TOK["n800"] + (240,))
    d.ellipse((24, 20, 64, 60), outline=C["cream"] + (255,), width=4)
    d.line([(44, 40), (44, 27)], fill=C["cream"] + (255,), width=4)
    d.line([(44, 40), (54, 44)], fill=C["cream"] + (255,), width=4)
    d.text((80, 17), text, font=f, fill=C["cream"] + (255,))
    return im


def shout(txt, size, col, angle):
    f = anton(int(size))
    tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(f.size * 1.5)), (0, 0, 0, 0))
    td = BlendDraw(tile, "RGBA")
    for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        td.text((20 + ox, 8 + oy), txt, font=f, fill=C["bg"] + (255,))
    td.text((20, 8), txt, font=f, fill=col + (255,))
    return tile.rotate(angle, expand=True, resample=Image.BICUBIC)


def icon_comment(d, cx, cy, s, color, alpha):
    """Speech bubble with three dots (drawn; the kit has no comment icon)."""
    d.rounded_rectangle((cx - s, cy - s * 0.78, cx + s, cy + s * 0.56), s * 0.4, fill=color + (alpha,))
    d.polygon([(cx - s * 0.55, cy + s * 0.4), (cx - s * 0.05, cy + s * 0.5), (cx - s * 0.7, cy + s * 1.0)], fill=color + (alpha,))
    for k in (-1, 0, 1):
        x = cx + k * s * 0.5
        d.ellipse((x - s * 0.13, cy - s * 0.24, x + s * 0.13, cy + 0.02 * s), fill=C["bg"] + (alpha,))


def make_cta_comment(lines, y_icon, size=52, x=80, max_w=860):
    """Same layout as pov_kit.make_cta, with a comment icon (objective: comments)."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    icon_comment(d, x + 36, y_icon, 36, C["orange"], 255)
    f = fit_font(lines, size, max_w)
    y = y_icon + 56
    for ln in lines:
        assert x + text_width(f, ln, 1) <= SAFE[2] + 1, f"CTA leaves the safe area: {ln}"
        draw_rich(d, (x, y), ln, f, C["cream"], C["orange"], tracking=1)
        y += int(f.size * 1.12)
    return im, y


def make_music():
    sy = Synth(27)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    beat, t, k = 0.25, 0.0, 0   # bright, confident groove while you write
    mel = [783.99, 880.0, 987.77, 1174.66, 987.77, 880.0, 783.99, 659.25]
    while t < 1.55:
        put(m, sy.pluck(mel[k % 8], 0.22, 0.08, decay=0.99), t)
        if k % 2 == 0:
            for j, f in enumerate((392.0, 493.88, 587.33)):
                put(m, sy.pluck(f, 0.3, 0.045, decay=0.99), t + j * 0.01)
        put(m, sy.tick(0.03, 6500.0), t)
        t += beat
        k += 1
    for tw in T_WRITE + [T_AGAIN]:   # pen scribble
        for j in range(5):
            put(m, sy.tick(0.03, 4200.0 + 300 * (j % 2)), tw + j * 0.045)
    for i, (tf, *_r) in enumerate(FAILS):   # each fail: stamp + a step down
        put(m, sy.slap(0.2), tf)
        put(m, sy.clap(0.1), tf + 0.01)
        f = (659.25, 587.33, 523.25, 493.88)[i]
        put(m, sy.tone(f, 0.3, 0.09, a=0.01, r=0.1, nh=14, tilt=0.9, detune=(-3, 3), wah=(400, 1200), glide=(f * 0.92, 0.1)),
            tf + 0.08)
    put(m, sy.whoosh(0.45, 0.07), T_REV - 0.1)
    for i, f in enumerate((392.0, 369.99, 349.23, 329.63)):   # deflated
        put(m, sy.tone(f, 0.22 if i < 3 else 0.55, 0.1, a=0.02, r=0.12, nh=18, tilt=0.85, detune=(-3, 3), wah=(380, 1300),
                       glide=(f * 0.95, 0.05)), T_PUNCH + 0.05 + i * 0.25)
    prog = [(392.0, 493.88, 587.33), (440.0, 523.25, 659.25), (349.23, 440.0, 523.25), (392.0, 493.88, 587.33)]
    t, k = 5.75, 0
    while t < DUR - 0.25:
        for j, f in enumerate(prog[(k // 2) % 4]):
            put(m, sy.pluck(f, 0.3, 0.065, decay=0.99), t + j * 0.01)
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
    cta_im, cta_bottom = make_cta_comment(CTA, punch_bottom + 46)
    sig_im, _ = make_signature(1296)
    assert title_bottom <= R_TOP_A and cta_bottom <= R_TOP_B, (title_bottom, cta_bottom)

    base = notebook_base()
    items = [item_tile(s) for s in ITEMS]
    again = item_tile(AGAIN, TOK["secondary_dark"])
    stamps = [stamp_tile(s, col, a) for _, _, s, col, a in FAILS]
    pen = pen_tile()
    hype = shout("NEW YEAR, NEW ME!", 66, C["sun"], 5)
    chips = {}
    X_TXT = 122

    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        top = lerp(R_TOP_A, R_TOP_B, e)
        scene = Image.new("RGBA", (W, H), DESK + (255,))

        page = base.copy()
        pd = BlendDraw(page, "RGBA")
        pen_at = None
        writes = [(tw, items[i], ITEM_Y[i]) for i, tw in enumerate(T_WRITE)] + [(T_AGAIN, again, ITEM_Y[4])]
        for tw, tile, y in writes:
            if t < tw:
                continue
            p = clamp((t - tw) / WRITE_D)
            cw = max(1, int(tile.width * p))
            page.alpha_composite(tile.crop((0, 0, cw, tile.height)), (X_TXT, y - 52))
            if p < 1:
                pen_at = (X_TXT + cw, y - 4)
        for i, (tf, _, _, col, _) in enumerate(FAILS):
            if t < tf:
                continue
            y = ITEM_Y[i] - 22
            p = clamp((t - tf) / 0.12)
            x1 = X_TXT - 6 + (items[i].width + 12) * p
            pd.line([(X_TXT - 6, y + 3), (x1, y - 3)], fill=C["primary"] + (255,), width=7)
            st = stamps[i]
            q = t - tf - 0.05
            if q > 0:
                k = 1 + 0.7 * math.exp(-q * 13)
                sim = st.resize((int(st.width * k), int(st.height * k)), Image.BICUBIC)
                cx, cy = NB_W - 22 - st.width / 2, ITEM_Y[i] - 24
                sim = faded(sim, clamp(q / 0.06))
                page.alpha_composite(sim, (int(cx - sim.width / 2), int(cy - sim.height / 2)))
        if pen_at:
            page.alpha_composite(pen, (int(pen_at[0] - 10), int(pen_at[1] - pen.height + 6)))

        k_nb = lerp(1.0, 0.82, e)   # smaller after the reveal, so line 5 stays above the signature
        nb_y = lerp(766, top + 8, e)
        pim = page if k_nb == 1.0 else page.resize((int(NB_W * k_nb), int(NB_H * k_nb)), Image.BICUBIC)
        comp(scene, pim, 540 - pim.width / 2 - 5 * k_nb, nb_y)
        # clock chip above the page (fades out at the reveal)
        lab = "JAN 1 · 12:01 AM"
        for tf, l, *_r in FAILS:
            if t >= tf:
                lab = l
        if lab not in chips:
            chips[lab] = clock_chip(lab)
        ga = 1 - clamp((t - (T_REV - 0.2)) / 0.2)
        if ga > 0:
            comp(scene, faded(chips[lab], ga), 80, top + 6)
        if T_WRITE[0] <= t < 1.55:
            q = t - T_WRITE[0]
            hs = 1 + 0.25 * math.exp(-q * 9)
            h = hype.resize((int(hype.width * hs), int(hype.height * hs)), Image.BICUBIC)
            comp(scene, faded(h, 1 - clamp((q - 1.0) / 0.2)), 940 - h.width + 10, 766 + ITEM_Y[4] - 70)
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
    times = [0.03, 0.4, 0.7, 1.0, 1.4, 1.7, 2.0, 2.3, 2.8, 3.4, 3.8, 4.1, 4.5, 5.1, 5.5, 6.3, 7.4, 8.5]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"write": T_WRITE, "fails": [f[0] for f in FAILS], "reveal": [T_REV, T_REV + REV_D],
                       "punch": T_PUNCH, "try_again": T_AGAIN, "cta": T_CTA, "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
