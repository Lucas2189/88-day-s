"""Eazy88 POV clip (van series) — "The GPS found a shortcut." 120 km of unsealed road; the van rattles
and loses its stuff one item at a time (mug, pan, sleeping bag, surfboard). Punch: "2 km down. 118 to go."

Format: POV humour, no voiceover, ~8.5 s. Drawn in code (van_kit road with a dirt section), brand tokens,
procedural sound; the sounds are also written on screen.
Usage (from the repository root):
  python3 -I drafts/2026-12-04_ShortcutPOV/render_shortcut_pov.py <out_dir>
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
                     comp, contact_sheet, faded, finish, jakarta, lerp, make_background, make_cta, make_signature,
                     make_static, match_loudness, probe, scaled, smooth, text_block)
from van_kit import RS, VAN_W, Road, day_sun, paste, sign_art, van_art  # noqa: E402

BASE = "Eazy88_TikTok_ShortcutPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: THE GPS FOUND", "*A SHORTCUT.*"]
PUNCH = ["2 KM DOWN.", "*118 TO GO.*"]
CTA = ["SEND THIS TO THE MATE WHO", "SAID *'IT'S A SHORTCUT'*"]

T_DIRT = 0.55                     # the van's rear reaches the dirt
ITEMS = [  # (launch time, name, world x offset from the van's rear, launch height, sfx text)
    (1.3, "mug", 150, 80, "CLANG!"),
    (1.9, "pan", 230, 80, "CLATTER"),
    (2.5, "bag", 60, 90, "FLOMP"),
    (3.1, "board", 170, 160, "THUD!"),
]
# on-screen sounds: one at a time, alternating left / right above the van
SFX = [(0.75, "RATTLE RATTLE", 540, 880, 80, -4, "cream")] + [
    (t + 0.25, s, (300, 770)[i % 2], (930, 900)[i % 2], 88, (-6, 5, -3, 6)[i], ("sun", "orange", "cream", "sunset")[i])
    for i, (t, _, _, _, s) in enumerate(ITEMS)]
SFX_LIFE = 0.75
ITEM_K = 1.5                      # items drawn 1.5x so they read while flying
T_KM2 = 3.6
T_REV, REV_D = 4.0, 0.8
T_PUNCH = 4.35
T_CTA = 5.6
T_SIG = 6.2
DUR = 8.4

SA, SB = 1.8, 0.55
VCX_A = 520
GY_A, GY_B = 1290, 1236
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380
V_SEALED, V_DIRT = 700.0, 430.0


def speed(t):
    return lerp(V_SEALED, V_DIRT, smooth((t - T_DIRT + 0.1) / 0.5))


def item_art(name):
    if name == "mug":
        w, h = 34, 36
        im = Image.new("RGBA", (w * RS, h * RS), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.ellipse((20 * RS, 8 * RS, 34 * RS, 26 * RS), outline=C["cream"] + (255,), width=4 * RS)
        d.rounded_rectangle((0, 2 * RS, 26 * RS, 36 * RS - 1), 6 * RS, fill=C["cream"] + (255,))
        d.rectangle((0, 10 * RS, 26 * RS, 16 * RS), fill=C["primary"] + (255,))
    elif name == "pan":
        w, h = 84, 40
        im = Image.new("RGBA", (w * RS, h * RS), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((40 * RS, 16 * RS, 84 * RS - 1, 24 * RS), 4 * RS, fill=TOK["n600"] + (255,))
        d.ellipse((0, 0, 44 * RS, 40 * RS - 1), fill=TOK["n800"] + (255,), outline=TOK["n600"] + (255,), width=3 * RS)
    elif name == "bag":
        w, h = 74, 34
        im = Image.new("RGBA", (w * RS, h * RS), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, 74 * RS - 1, 34 * RS - 1), 16 * RS, fill=C["green"] + (255,))
        for x in (20, 37, 54):
            d.line([(x * RS, 2 * RS), (x * RS, 32 * RS)], fill=TOK["secondary_dark"] + (255,), width=3 * RS)
    else:   # the surfboard, same as on the van's roof
        w, h = 264, 18
        im = Image.new("RGBA", (w * RS, h * RS), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, w * RS - 1, h * RS - 1), 9 * RS, fill=C["cream"] + (255,))
        d.rectangle((48 * RS, 7 * RS, 216 * RS, 11 * RS), fill=C["green"] + (255,))
    return im


def item_state(road, t, t0, xoff, h0):
    """World x, height above the road and spin of an item thrown from the van at t0."""
    dt = t - t0
    x0 = road.X(t0) + xoff
    wx = x0 + 420 * (1 - math.exp(-2.5 * dt)) / 2.5
    h = h0 + 520 * dt - 1100 * dt * dt
    t_land = (520 + math.sqrt(520 ** 2 + 4 * 1100 * h0)) / (2 * 1100)
    if dt >= t_land:
        h = 14 * abs(math.sin((dt - t_land) * 14)) * math.exp(-(dt - t_land) * 6)
        spin = 380 * t_land
    else:
        spin = 380 * dt
    return wx, max(0.0, h), spin


def sfx_layer(t):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for ts, txt, x, y, size, rot, col in SFX:
        dt = t - ts
        life = 0.6 if ts == SFX[0][0] else SFX_LIFE
        a = min(1 - clamp((t - T_REV) / 0.2), 1 - clamp((dt - life) / 0.2))
        if t < ts or a <= 0:
            continue
        pop = 1 + 0.35 * math.exp(-dt * 12)
        f = anton(int(size * pop))
        tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(size * pop * 1.6)), (0, 0, 0, 0))
        td = BlendDraw(tile, "RGBA")
        for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
            td.text((20 + ox, 10 + oy), txt, font=f, fill=C["bg"] + (255,))
        td.text((20, 10), txt, font=f, fill=C[col] + (255,))
        tile = tile.rotate(rot, expand=True, resample=Image.BICUBIC)
        comp(im, faded(tile, a), x - tile.width / 2, y - tile.height / 2)
    return im


def km_chip(t, top):
    """Small distance counter at the top right of the scene."""
    if t < T_DIRT:
        return None
    lab = "UNSEALED · KM 1 / 120" if t < T_KM2 else "UNSEALED · KM 2 / 120"
    f = jakarta(32, "ExtraBold")
    w = int(f.getlength(lab) + 44)
    im = Image.new("RGBA", (w, 60), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 59), 30, fill=TOK["n800"] + (235,))
    d.text((22, 11), lab, font=f, fill=(C["sun"] if t < T_KM2 else C["orange"]) + (255,))
    pop = 1 + 0.25 * math.exp(-(t - (T_KM2 if t >= T_KM2 else T_DIRT)) * 10)
    if pop > 1.01:
        im = im.resize((int(w * pop), int(60 * pop)), Image.BICUBIC)
    return im


def make_music():
    sy = Synth(57)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    rng = np.random.default_rng(12)
    prog = [((293.66, 369.99, 440.0, 587.33), 146.83), ((329.63, 415.30, 493.88, 659.25), 164.81),
            ((293.66, 369.99, 493.88, 587.33), 123.47), ((293.66, 392.0, 493.88, 587.33), 196.0)]
    t, k = 0.0, 0
    while t < T_REV:   # road-trip strum; on the dirt every strum gets shaken
        ch, root = prog[(k // 2) % 4]
        jit = 0.0 if t < T_DIRT else 0.03
        for j, f in enumerate(ch):
            put(m, sy.pluck(f * (1 + rng.uniform(-1, 1) * jit * 0.2), 0.5, 0.13, decay=0.993), t + j * 0.014 + rng.uniform(0, jit))
        put(m, sy.pluck(root * 2, 0.45, 0.15, decay=0.99), t)
        t += 0.5 if t < T_DIRT else 0.42
        k += 1
    t = T_DIRT   # corrugations: fast irregular ticks and a rumble
    while t < T_REV:
        put(m, sy.tick(rng.uniform(0.05, 0.11), rng.uniform(900, 2200)), t)
        t += rng.uniform(0.045, 0.075)
    put(m, sy.bell(1174.66, 0.1), 0.02)
    for t0, name, *_ in ITEMS:
        if name == "mug":
            put(m, sy.bell(1760.0, 0.18, 0.6), t0 + 0.45)
        elif name == "pan":
            put(m, sy.bell(523.25 * 1.05, 0.22, 0.9), t0 + 0.45)
            for q in range(3):
                put(m, sy.bell(523.25 * 1.05, 0.08, 0.4), t0 + 0.6 + q * 0.1)
        elif name == "bag":
            put(m, sy.whoosh(0.3, 0.12, peak=0.5), t0 + 0.2)
            put(m, sy.timp(180.0, 0.25, 0.3, decay=12), t0 + 0.45)
        else:
            put(m, sy.whoosh(0.5, 0.12, peak=0.4), t0)
            put(m, sy.timp(165.0, 0.4, 0.5, decay=10), t0 + 0.55)
    put(m, sy.bell(880.0, 0.12, 0.6), T_KM2)            # km counter: ding
    put(m, sy.scratch(0.35), T_REV)                     # record scratch at the reveal
    t, k = T_PUNCH + 0.35, 0
    while t < DUR - 0.2:
        ch, _ = prog[(k // 2) % 4]
        for j, f in enumerate(ch):
            put(m, sy.pluck(f, 0.5, 0.1, decay=0.993), t + j * 0.014)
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
    title_im, title_bottom, title_size = text_block(TITLE, 110, 860, 80, 318)
    punch_im, punch_bottom, punch_size = text_block(PUNCH, 120, 860, 80, 318)
    cta_im, cta_bottom = make_cta(CTA, punch_bottom + 46)
    sig_im, _ = make_signature(1296)
    assert title_bottom <= R_TOP_A and cta_bottom <= R_TOP_B, (title_bottom, cta_bottom)

    probe_road = Road(DUR, speed, [(0.0, C["sun"], C["cream"], 0.0), (DUR, C["sun"], C["cream"], 0.0)])
    x_dirt = probe_road.X(T_DIRT)
    road = Road(DUR, speed, [(0.0, C["sun"], C["cream"], 0.0), (DUR, C["sun"], C["cream"], 0.0)],
                sun=lambda t, top, hz: day_sun(t, top, hz, x=860, y_off=110), dirt_from=x_dirt)
    sign = sign_art("UNSEALED ROAD", "NEXT 120 KM", colour="y")
    signs = [(x_dirt - 40, sign)]
    arts = {name: item_art(name) for _, name, *_ in ITEMS}
    vans = {}

    def behind(scene, d, ctx):
        t, s, X, gy, vx = ctx["t"], ctx["s"], ctx["X"], ctx["gy"], ctx["vx"]
        for k in range(16):   # dust left behind in the world
            te = t - k * 0.07
            if te < T_DIRT:
                break
            age = t - te
            wx = road.X(te) - 8
            r = (16 + 70 * age) * s
            a = 0.5 * (1 - age / 1.15)
            if a > 0:
                x = vx + (wx - X) * s - 10 * s
                y = gy - (12 + 40 * age) * s
                d.ellipse((x - r, y - r, x + r, y + r), fill=C["sun"] + (int(255 * a),))
        draw_items(scene, ctx, airborne=False)

    def draw_items(scene, ctx, airborne):
        """Items in the air are drawn in front of the van, items on the road behind it."""
        t, s, X, gy, vx = ctx["t"], ctx["s"], ctx["X"], ctx["gy"], ctx["vx"]
        for t0, name, xoff, h0, _ in ITEMS:
            if t < t0:
                continue
            wx, h, spin = item_state(road, t, t0, xoff, h0)
            if (h > 6) != airborne:
                continue
            art = arts[name]
            k = 1.0 if name == "board" else ITEM_K
            aw, ah = art.width / RS * s * k, art.height / RS * s * k
            im = scaled((name, round(aw)), art, aw, ah).rotate(spin, expand=True, resample=Image.BICUBIC)
            paste(scene, im, vx + (wx - X) * s - im.width / 2, gy - 10 * s - h * s - im.height / 2)

    def front(scene, d, ctx):
        draw_items(scene, ctx, airborne=True)

    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        board_on = t < ITEMS[3][0]
        if board_on not in vans:
            vans[board_on] = van_art(surfboard=board_on)
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        s = SA * ((SB / SA) ** e)
        vcx = lerp(VCX_A, 700, e)
        gy = lerp(GY_A, GY_B, e)
        top = lerp(R_TOP_A, R_TOP_B, e)
        on_dirt = t >= T_DIRT
        rattle = (6 * math.sin(t * 47) + 4 * math.sin(t * 83 + 1.3)) * s if on_dirt and t < T_REV + 0.3 else 0.0
        tilt = (1.6 * math.sin(t * 29) if on_dirt and t < T_REV + 0.3 else 0.0)
        scene, ctx = road.draw(t, s, vcx - VAN_W / 2 * s, gy, top, vans[board_on], signs=signs, behind_van=behind,
                               front_of_van=front, van_dy=rattle, van_angle=tilt, bounce=1.0)
        if on_dirt and t < T_REV:   # the camera shakes with the van
            sh = 5 * math.sin(t * 61)
            scene = scene.transform(scene.size, Image.AFFINE, (1, 0, 0, 0, 1, sh))
        scene.alpha_composite(sfx_layer(t))
        chip = km_chip(t, top)
        if chip is not None:
            comp(scene, chip, 1000 - chip.width, top + 40)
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
    times = [0.03, 0.35, 0.7, 1.0, 1.45, 1.75, 2.1, 2.45, 2.8, 3.2, 3.6, 3.9, 4.3, 4.8, 5.3, 6.0, 7.2, 8.1]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"dirt": T_DIRT, "items": [i[0] for i in ITEMS], "km2": T_KM2, "reveal": [T_REV, T_REV + REV_D],
                       "punch": T_PUNCH, "cta": T_CTA, "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
