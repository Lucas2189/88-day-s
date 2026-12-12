"""Eazy88 POV clip (van series) — "There's a huntsman in your van."
Close-up on the van's lit side window: a big spider silhouette crawls in. Your mate (off screen): "It's just a
huntsman, mate." / "He lives here now." Then it scuttles off: "…where did he go?" Zoom out, punch:
"You, tonight: sleeping on the roof." (you, in a sleeping bag on the roof rack).

Format: POV humour, no voiceover, ~8.4 s. Drawn in code (van_kit road, original spider drawing), brand tokens,
procedural sound. Everything that matters is written on screen. No claim about spiders (no "harmless").
Usage (from the repository root):
  python3 -I drafts/2026-12-17_HuntsmanPOV/render_huntsman_pov.py <out_dir>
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
from render_reel import draw_rich, text_width  # noqa: E402
from van_kit import Road, van_art  # noqa: E402

BASE = "Eazy88_TikTok_HuntsmanPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: THERE'S A *HUNTSMAN*", "IN YOUR VAN."]
PUNCH = ["YOU, TONIGHT:", "*SLEEPING ON THE ROOF.*"]
CTA = ["SEND THIS TO THE MATE", "WHO'D *SLEEP UP THERE TOO*"]

SAYS = [(1.5, ["IT'S *JUST A HUNTSMAN*,", "MATE."]), (2.4, ["HE *LIVES HERE* NOW."])]
T_IN0, T_IN1 = 0.3, 1.1           # the spider crawls in from the left edge of the window
T_OUT0, T_OUT1 = 3.1, 3.35        # ...and scuttles off to the right
T_WHERE = 3.4
T_REV, REV_D = 4.0, 0.8
T_PUNCH = 4.35
T_NOPE = 5.2
T_CTA = 5.9
T_SIG = 6.5
DUR = 8.4
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380

SA, SB = 5.5, 1.5                 # close-up on the window, then the whole van
WIN = (154, 54, 232, 98)          # middle side window, van coordinates (van faces right)
OUTL = TOK["n800"]
LIT = (0xF6, 0xC9, 0x7A)          # warm light inside the van: --sun mixed with --sunset


def col_mix(a, b, e):
    return tuple(int(round(x + (y - x) * e)) for x, y in zip(a, b))


def spider_layer(size, cx, cy, t, span):
    """Huntsman silhouette: flat body, eight long crab-like legs, centred at (cx, cy). span = leg span in px."""
    im = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(im, "RGBA")
    k = span / 2.0
    col = OUTL + (255,)
    for side in (-1, 1):
        for i, (a, l1, l2) in enumerate(((-55, 0.42, 0.55), (-20, 0.45, 0.6), (18, 0.43, 0.55), (52, 0.38, 0.5))):
            wig = 6 * math.sin(t * 22 + i * 1.7 + side)
            ang = math.radians(a + wig)
            kx, ky = cx + side * math.cos(ang) * l1 * k, cy + math.sin(ang) * l1 * k - 0.12 * k
            ang2 = math.radians(a * 1.25 + wig)
            fx, fy = kx + side * math.cos(ang2) * l2 * k, ky + math.sin(ang2) * l2 * k + 0.18 * k
            w = max(3, int(k * 0.06))
            d.line([(cx, cy), (kx, ky), (fx, fy)], fill=col, width=w, joint="curve")
            for j in range(4):   # hairy bits
                hx, hy = lerp(kx, fx, (j + 1) / 5), lerp(ky, fy, (j + 1) / 5)
                d.line([(hx, hy), (hx + side * 0.03 * k, hy - 0.04 * k)], fill=col, width=max(2, w // 2))
    d.ellipse((cx - 0.17 * k, cy - 0.15 * k, cx + 0.17 * k, cy + 0.15 * k), fill=col)          # head + thorax
    d.ellipse((cx - 0.14 * k, cy + 0.08 * k, cx + 0.14 * k, cy + 0.42 * k), fill=col)          # abdomen
    return im


def spider_pos(t):
    """Spider centre as a fraction of the window width (0 = left edge, 1 = right edge). None = gone."""
    if t < T_IN0:
        return -0.6
    if t < T_IN1:
        return lerp(-0.6, 0.48, smooth((t - T_IN0) / (T_IN1 - T_IN0)))
    if t < T_OUT0:
        return 0.48 + 0.02 * math.sin(t * 3)
    if t < T_OUT1:
        return lerp(0.48, 1.8, (t - T_OUT0) / (T_OUT1 - T_OUT0))
    return None


def say_tile(lines, size=50):
    SS = 2
    f = jakarta(size * SS, "ExtraBold")
    pad_x, pad_y, lh = 30, 20, int(size * 1.22)
    tw = max(text_width(f, ln) for ln in lines) / SS
    w, h = int(tw + 2 * pad_x), int(len(lines) * lh + 2 * pad_y - (lh - size) + 6)
    im = Image.new("RGBA", (w * SS, (h + 40) * SS), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.polygon([((w - 120) * SS, (h - 6) * SS), ((w - 60) * SS, (h - 6) * SS), ((w + 0) * SS, (h + 36) * SS)],
              fill=C["cream"] + (255,), outline=OUTL + (255,), width=5 * SS)
    d.rounded_rectangle((2 * SS, 2 * SS, (w - 2) * SS, (h - 2) * SS), 30 * SS, fill=C["cream"] + (255,),
                        outline=OUTL + (255,), width=5 * SS)
    d.rectangle(((w - 116) * SS, (h - 10) * SS, (w - 64) * SS, (h - 2) * SS), fill=C["cream"] + (255,))
    y = pad_y
    for ln in lines:
        draw_rich(d, (pad_x * SS, y * SS), ln, f, OUTL, C["primary"])
        y += lh
    return im.resize((w, h + 40), Image.LANCZOS)


def chip(text, size=40):
    f = jakarta(size, "ExtraBold")
    w = int(f.getlength(text) + 52)
    h = int(size * 1.9)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=TOK["n800"] + (240,))
    d.text((26, h / 2 - size * 0.62), text, font=f, fill=C["cream"] + (255,))
    return im


def shout(txt, size, col, angle):
    f = anton(int(size))
    tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(f.size * 1.5)), (0, 0, 0, 0))
    td = BlendDraw(tile, "RGBA")
    for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        td.text((20 + ox, 8 + oy), txt, font=f, fill=C["bg"] + (255,))
    td.text((20, 8), txt, font=f, fill=col + (255,))
    return tile.rotate(angle, expand=True, resample=Image.BICUBIC)


def draw_roof_you(d, vx, van_y, s, t):
    """You in a sleeping bag on the roof rack, eyes wide open."""
    S = lambda x, y: (vx + x * s, van_y + y * s)  # noqa: E731
    x0, y0 = S(40, -6)
    x1, y1 = S(262, 30)
    d.rounded_rectangle((x0, y0, x1, y1), int(16 * s), fill=C["green"] + (255,), outline=OUTL + (255,), width=max(2, int(3 * s)))
    d.line([S(70, 12), S(236, 12)], fill=TOK["secondary_dark"] + (255,), width=max(2, int(3 * s)))
    hx, hy = S(286, 4)
    r = 26 * s
    d.ellipse((hx - r, hy - r, hx + r, hy + r), fill=C["cream"] + (255,), outline=OUTL + (255,), width=max(2, int(3 * s)))
    for ex in (-8, 10):   # wide-open eyes (can't sleep)
        ex_, ey_ = hx + ex * s, hy - 6 * s
        d.ellipse((ex_ - 6 * s, ey_ - 6 * s, ex_ + 6 * s, ey_ + 6 * s), fill=C["cream"] + (255,), outline=OUTL + (255,), width=max(1, int(2 * s)))
        d.ellipse((ex_ - 2.5 * s, ey_ - 2.5 * s, ex_ + 2.5 * s, ey_ + 2.5 * s), fill=OUTL + (255,))
    d.line([(hx - 8 * s, hy + 12 * s), (hx + 10 * s, hy + 12 * s)], fill=OUTL + (255,), width=max(2, int(3 * s)))
    d.chord((hx - r - 2, hy - r - 2, hx + r + 2, hy + r * 0.3), 180, 360, fill=C["primary"] + (255,))   # beanie


def make_music():
    sy = Synth(17)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    t = 0.0
    while t < 1.0:   # calm evening plucks...
        put(m, sy.pluck(392.0 if int(t / 0.3) % 2 == 0 else 493.88, 0.3, 0.08, decay=0.992), t)
        t += 0.3
    t = T_IN0 + 0.1
    while t < T_OUT1:   # ...creepy tremolo as it crawls in, getting tighter
        f = 311.13 if t < 2.2 else 329.63
        put(m, sy.tone(f, 0.12, 0.05, a=0.01, r=0.05, nh=12, tilt=1.0, detune=(-6, 6)), t)
        put(m, sy.tone(f * 1.5, 0.12, 0.035, a=0.01, r=0.05, nh=10, tilt=1.1, detune=(-6, 6)), t)
        t += 0.13
    for i, tt in enumerate(np.arange(T_IN0, T_IN1, 0.09)):   # tiny scuttle ticks
        put(m, sy.tick(0.05, 3200.0 + 200 * (i % 3)), float(tt))
    for i, tt in enumerate(np.arange(T_OUT0, T_OUT1, 0.04)):
        put(m, sy.tick(0.06, 3400.0 + 300 * (i % 2)), float(tt))
    for tb, _ in SAYS:   # mate talking: muted wah syllables
        tt = tb
        while tt < tb + 0.5:
            put(m, sy.tone(240.0 * (1 + 0.15 * math.sin(tt * 40)), 0.07, 0.11, a=0.008, r=0.04, nh=16, tilt=0.9,
                           detune=(-3, 3), wah=(320, 1500)), tt)
            tt += 0.1
    for k, f in enumerate((440.0, 415.3)):   # "...where did he go?" dun-dun
        put(m, sy.pluck(f, 0.5, 0.14, decay=0.993), T_WHERE + k * 0.32)
    put(m, sy.whoosh(0.6, 0.1), T_REV - 0.1)
    for tc in (T_PUNCH + 0.3, T_PUNCH + 0.7, T_PUNCH + 1.1):   # crickets on the roof
        for j in range(3):
            nb = int(0.022 * SR)
            qq = np.arange(nb) / SR
            put(m, 0.06 * np.sin(2 * np.pi * 4600 * qq) * np.sin(np.pi * qq / 0.022), tc + j * 0.034)
    prog = [(392.0, 493.88, 587.33), (329.63, 392.0, 493.88), (349.23, 440.0, 523.25), (392.0, 493.88, 587.33)]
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
    title_im, title_bottom, title_size = text_block(TITLE, 120, 860, 80, 318)
    punch_im, punch_bottom, punch_size = text_block(PUNCH, 120, 860, 80, 318)
    cta_im, cta_bottom = make_cta(CTA, punch_bottom + 46)
    sig_im, _ = make_signature(1296)
    assert title_bottom <= R_TOP_A and cta_bottom <= R_TOP_B, (title_bottom, cta_bottom)
    says = [say_tile(lines) for _, lines in SAYS]
    where = chip("…WHERE DID HE GO?", size=50)

    sky = [(0.0, C["orange"], C["sun"], 0.0), (DUR, C["orange"], C["sun"], 0.0)]
    road = Road(DUR, lambda t: 0.0, sky, sun=lambda t, top, hz: (880, top + 120, 50, C["cream"]), bush_rows=(46, 60),
                seed=12)
    van = van_art(ss=6, surfboard=False)

    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        s = SA * ((SB / SA) ** e)
        top = lerp(R_TOP_A, R_TOP_B, e)
        # close-up: window centre at (540, 1010); wide: van centred at (540, ~1170)
        wx_c, wy_c = (WIN[0] + WIN[2]) / 2, (WIN[1] + WIN[3]) / 2
        cx_world = lerp(wx_c, 170, e)
        cy_screen = lerp(1000, 1150, e)
        cy_world = lerp(wy_c, 85, e)
        vx = 540 - cx_world * s
        van_top = cy_screen - cy_world * s
        gy = van_top + 162 * s

        def front(scene, d, ctx):
            x0, y0 = ctx["vx"] + WIN[0] * s, ctx["van_y"] + WIN[1] * s
            x1, y1 = ctx["vx"] + WIN[2] * s, ctx["van_y"] + WIN[3] * s
            d.rounded_rectangle((x0, y0, x1, y1), int(10 * s), fill=LIT + (255,))   # the light is on inside
            pos = spider_pos(t)
            if pos is not None:
                lay = spider_layer(scene.size, x0 + pos * (x1 - x0), (y0 + y1) / 2 - 4 * s, t, (x1 - x0) * 0.95)
                mask = Image.new("L", scene.size, 0)
                ImageDraw.Draw(mask).rounded_rectangle((x0, y0, x1, y1), int(10 * s), fill=255)
                scene.paste(lay, (0, 0), Image.fromarray(np.minimum(np.asarray(lay.getchannel("A")), np.asarray(mask))))
            if e > 0.35:
                draw_roof_you(ImageDraw.Draw(scene, "RGBA"), ctx["vx"], ctx["van_y"], s, t)

        scene, ctx = road.draw(t, s, vx, gy, top, van, front_of_van=front, bounce=0.0, headlights=False)
        d = ImageDraw.Draw(scene, "RGBA")
        ga = 1 - clamp((t - T_REV) / 0.25)
        if ga > 0:
            if 1.0 <= t < 1.6:   # you: "!!!"
                q = t - 1.0
                sh = shout("!!!", 150 * (1 + 0.3 * math.exp(-q * 10)), C["sun"], 8)
                comp(scene, faded(sh, ga * (1 - clamp((t - 1.45) / 0.15))), 90, top + 20)
            shown = [i for i, (tb, _) in enumerate(SAYS) if t >= tb]
            for i in shown:   # one bubble at a time: the newest replaces the previous one
                if i + 1 < len(SAYS) and t >= SAYS[i + 1][0] + 0.1:
                    continue
                tile = says[i]
                sc = 0.6 + 0.4 * ease_out_back(clamp((t - SAYS[i][0]) / 0.22))
                tl = tile.resize((max(1, int(tile.width * sc)), max(1, int(tile.height * sc))), Image.BICUBIC)
                a = ga * (1 - clamp((t - T_WHERE + 0.1) / 0.2))
                if i + 1 < len(SAYS):
                    a *= 1 - clamp((t - SAYS[i + 1][0]) / 0.1)
                comp(scene, faded(tl, a), 1000 - tl.width, top + 30)
            if t >= T_WHERE:
                sc = 0.6 + 0.4 * ease_out_back(clamp((t - T_WHERE) / 0.22))
                ch = where.resize((max(1, int(where.width * sc)), max(1, int(where.height * sc))), Image.BICUBIC)
                comp(scene, faded(ch, ga), 540 - ch.width / 2, top + 60)
        if t >= T_NOPE:
            q = t - T_NOPE
            sh = shout("NOPE.", 72 * (1 + 0.25 * math.exp(-q * 9)), C["cream"], -6)
            hx = ctx["vx"] + 286 * s
            comp(scene, faded(sh, clamp(q / 0.12)), hx - sh.width / 2 + 40, ctx["van_y"] - 40 * s - sh.height)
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
    times = [0.03, 0.4, 0.7, 1.1, 1.6, 2.1, 2.6, 3.0, 3.25, 3.6, 4.1, 4.5, 5.0, 5.4, 6.2, 7.0, 7.8, 8.3]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"spider_in": [T_IN0, T_IN1], "mate_says": [x[0] for x in SAYS], "spider_out": [T_OUT0, T_OUT1],
                       "where": T_WHERE, "reveal": [T_REV, T_REV + REV_D], "punch": T_PUNCH, "nope": T_NOPE,
                       "cta": T_CTA, "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
