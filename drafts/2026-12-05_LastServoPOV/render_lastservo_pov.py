"""Eazy88 POV clip (van series) — "The last servo for 400 km." The closer the van gets, the higher the price
climbs; it goes up once more while you park. Punch: "You fill up anyway." Prices are invented (label on screen).

Format: POV humour, no voiceover, ~8.4 s. Drawn in code (van_kit road), brand tokens, procedural sound.
Usage (from the repository root):
  python3 -I drafts/2026-12-05_LastServoPOV/render_lastservo_pov.py <out_dir>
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

BASE = "Eazy88_TikTok_LastServoPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration · not real prices"
TITLE = ["POV: THE LAST SERVO", "FOR *400 KM.*"]
PUNCH = ["YOU FILL UP", "*ANYWAY.*"]
CTA = ["SEND THIS TO THE MATE WHO", "SAID *'WE'LL FILL UP LATER'*"]

T_STOP0, T_STOP1 = 1.5, 3.1       # the van slows down, then stops at the pump
T_BUMP = 3.55                     # the price goes up once more while you park
T_REV, REV_D = 4.0, 0.8
T_PUNCH = 4.35
T_CTA = 5.6
T_SIG = 6.2
DUR = 8.4

SA, SB = 1.0, 0.45                # fixed camera on the servo; zooms out at the reveal
VX0 = 20                          # van rear on screen at t = 0
GY_A, GY_B = 1300, 1236
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380
V0 = 230.0
PRICES = [1.99, 2.29, 2.59, 2.89, 3.19, 3.49, 3.89, 4.29, 4.79]   # dollars per litre — invented for the joke
FINAL = 4.99


def speed(t):
    return V0 * (1 - smooth((t - T_STOP0) / (T_STOP1 - T_STOP0)))


def servo_art():
    """Small outback service station: building, canopy, one pump. Original, no brand."""
    w, h = 520, 250
    im = Image.new("RGBA", (w * RS, h * RS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im, "RGBA")
    S = lambda *v: tuple(int(round(x * RS)) for x in v)  # noqa: E731
    d.rectangle(S(250, 90, 510, 250), fill=C["cream"] + (255,))                     # shop
    d.rectangle(S(250, 90, 510, 112), fill=C["primary"] + (255,))
    d.rectangle(S(290, 150, 380, 250), fill=TOK["n800"] + (255,))                   # door
    d.rectangle(S(400, 140, 490, 200), fill=C["bg"] + (255,))                       # window
    d.text(S(268, 92), "FUEL · FOOD · ICE", font=jakarta(16 * RS, "ExtraBold"), fill=C["cream"] + (255,))
    d.rectangle(S(0, 40, 250, 62), fill=TOK["n800"] + (255,))                       # canopy
    d.rectangle(S(0, 58, 250, 66), fill=C["orange"] + (255,))
    for x in (20, 220):
        d.rectangle(S(x, 66, x + 12, 250), fill=TOK["n600"] + (255,))
    d.rounded_rectangle(S(100, 150, 150, 250), 6 * RS, fill=C["cream"] + (255,))     # pump
    d.rectangle(S(108, 160, 142, 184), fill=C["bg"] + (255,))
    d.line([S(150, 190), S(166, 196), S(166, 236)], fill=TOK["n800"] + (255,), width=4 * RS)
    return im


def price_board(price, pop):
    """Tall price sign: 'UNLEADED' + the price, built every frame."""
    w, h, post = 200, 150, 170
    im = Image.new("RGBA", (w * RS, (h + post) * RS), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rectangle(((w / 2 - 8) * RS, (h - 4) * RS, (w / 2 + 8) * RS, (h + post) * RS), fill=TOK["n600"] + (255,))
    d.rounded_rectangle((0, 0, w * RS - 1, h * RS), 14 * RS, fill=TOK["n800"] + (255,))
    d.rectangle((0, 0, w * RS, 36 * RS), fill=C["primary"] + (255,))
    d.rounded_rectangle((0, 0, w * RS - 1, 40 * RS), 14 * RS, fill=C["primary"] + (255,))
    fs = jakarta(22 * RS, "ExtraBold")
    lab = "UNLEADED"
    d.text(((w * RS - fs.getlength(lab)) / 2, 6 * RS), lab, font=fs, fill=C["cream"] + (255,))
    fb = anton(int(76 * RS * pop))
    txt = f"${price:.2f}"
    tw = fb.getlength(txt)
    d.text(((w * RS - tw) / 2, (48 - 10 * (pop - 1)) * RS), txt, font=fb, fill=C["sun"] + (255,))
    return im


def fuel_chip(t, top):
    on = (t * 2.5) % 1 < 0.6
    f = jakarta(32, "ExtraBold")
    lab = "FUEL"
    w = int(f.getlength(lab) + 170)
    im = Image.new("RGBA", (w, 62), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 61), 31, fill=TOK["n800"] + (235,))
    d.text((22, 11), lab, font=f, fill=C["cream"] + (255,))
    x0 = 30 + f.getlength(lab)
    for i in range(4):   # gauge: only the first bar, blinking
        col = C["primary"] if i == 0 and on else TOK["n600"]
        d.rounded_rectangle((x0 + i * 26, 18, x0 + i * 26 + 18, 44), 4, fill=col + (255,))
    d.text((x0 + 4 * 26 + 6, 11), "E", font=f, fill=(C["orange"] if on else C["muted"]) + (255,))
    return im


def make_music():
    sy = Synth(71)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    prog = [((293.66, 369.99, 440.0, 587.33), 146.83), ((329.63, 415.30, 493.88, 659.25), 164.81),
            ((293.66, 369.99, 493.88, 587.33), 123.47), ((293.66, 392.0, 493.88, 587.33), 196.0)]
    t, k = 0.0, 0
    while t < T_STOP1:   # road-trip strum, slowing down as the van does
        ch, root = prog[(k // 2) % 4]
        for j, f in enumerate(ch):
            put(m, sy.pluck(f, 0.5, 0.12, decay=0.993), t + j * 0.014)
        put(m, sy.pluck(root * 2, 0.45, 0.14, decay=0.99), t)
        t += lerp(0.45, 0.8, smooth((t - T_STOP0) / (T_STOP1 - T_STOP0)))
        k += 1
    put(m, sy.bell(1174.66, 0.1), 0.02)
    return m, sy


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

    sky = [(0.0, C["sun"], C["cream"], 0.0), (DUR, C["sun"], C["cream"], 0.0)]
    road = Road(DUR, speed, sky, sun=lambda t, top, hz: day_sun(t, top, hz, x=880, y_off=100), bush_rows=(46, 60))
    x_stop = road.X(T_STOP1)
    servo_x = x_stop + VAN_W - 90          # left edge of the servo art: the pump sits just past the van's nose
    board_x = x_stop + 120                 # price board: its panel shows above the parked van
    wc_a = road.X(0.0) + (540 - VX0) / SA  # world x at the screen centre (fixed camera)
    wc_b = servo_x + 60                    # reveal: centre on the servo, zoomed out
    sign = sign_art("LAST FUEL FOR", "400 KM", colour="y")
    signs = [(wc_a - 360, sign)]
    servo = servo_art()
    van = van_art()

    def price_at(t):
        """Price on the board: climbs one step every ~0.3 s as the van gets closer, once more after parking."""
        if t >= T_BUMP:
            return FINAL, 1 + 0.35 * math.exp(-(t - T_BUMP) * 9)
        i = min(len(PRICES) - 1, int(max(0.0, t - 0.25) / 0.33))
        ti = 0.25 + i * 0.33
        return PRICES[i], 1 + 0.18 * math.exp(-(t - ti) * 12) if i else 1.0

    def behind(scene, d, ctx):
        t, s, X, gy, vx = ctx["t"], ctx["s"], ctx["X"], ctx["gy"], ctx["vx"]
        aw, ah = servo.width / RS * s, servo.height / RS * s
        paste(scene, scaled(("servo", round(aw)), servo, aw, ah), vx + (servo_x - X) * s, gy - 30 * s - ah)
        price, pop = price_at(t)
        b = price_board(price, pop)
        bw, bh = b.width / RS * s, b.height / RS * s
        paste(scene, b.resize((max(1, int(bw)), max(1, int(bh))), Image.LANCZOS), vx + (board_x - X) * s - bw / 2,
              gy - 30 * s - bh)

    m, sy = make_music()
    put = sy.put
    last = None
    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        price, _ = price_at(t)
        if price != last:   # each new price: a slot-machine tick
            if last is not None:
                put(m, sy.tick(0.16, 1500.0 + 120 * PRICES.index(price) if price in PRICES else 2600.0), t)
            last = price
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        s = SA * ((SB / SA) ** e)
        wc = lerp(wc_a, wc_b, e)
        vx = 540 + (road.X(t) - wc) * s     # fixed camera: the van drives in from the left
        gy = lerp(GY_A, GY_B, e)
        top = lerp(R_TOP_A, R_TOP_B, e)
        scene, ctx = road.draw(t, s, vx, gy, top, van, signs=signs, behind_van=behind, bounce=1.5)
        if t < T_REV + 0.2:
            chip = fuel_chip(t, top)
            comp(scene, chip, 80, top + 40)
        if t >= T_BUMP and t < T_REV:   # "KA-CHING!" on the bump
            dt = t - T_BUMP
            f = anton(int(96 * (1 + 0.35 * math.exp(-dt * 12))))
            txt = "KA-CHING!"
            tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(f.size * 1.5)), (0, 0, 0, 0))
            td = BlendDraw(tile, "RGBA")
            for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
                td.text((20 + ox, 8 + oy), txt, font=f, fill=C["bg"] + (255,))
            td.text((20, 8), txt, font=f, fill=C["sun"] + (255,))
            tile = tile.rotate(-6, expand=True, resample=Image.BICUBIC)
            bx = 540 + (board_x - wc) * s
            comp(scene, faded(tile, 1 - clamp((t - T_REV + 0.2) / 0.2)), bx - tile.width / 2, top + 70)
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
    # the rest of the score: ka-ching, a deflated two-note answer, then the call-to-action strum
    put(m, sy.bell(2093.0, 0.16, 0.8), T_BUMP)
    put(m, sy.bell(2637.0, 0.12, 0.8), T_BUMP + 0.06)
    put(m, sy.snare(0.25), T_BUMP)
    put(m, sy.tone(392.0, 0.22, 0.14, a=0.01, r=0.1, nh=10, tilt=1.0, detune=(-3, 3), wah=(500, 1400)), T_REV + 0.1)
    put(m, sy.tone(293.66, 0.7, 0.14, a=0.01, r=0.25, nh=10, tilt=1.0, detune=(-3, 3), wah=(500, 1100), vib=0.02,
                   vib_rate=5.5, vib_delay=0.2), T_REV + 0.38)
    prog = [(392.0, 493.88, 587.33), (440.0, 523.25, 659.25), (349.23, 440.0, 523.25), (392.0, 493.88, 587.33)]
    t, k = T_PUNCH + 0.6, 0
    while t < DUR - 0.25:
        for j, f in enumerate(prog[(k // 2) % 4]):
            put(m, sy.pluck(f, 0.45, 0.09, decay=0.993), t + j * 0.012)
        t += 0.45
        k += 1
    for f in (783.99, 987.77, 1174.66):
        put(m, sy.bell(f, 0.06), DUR - 0.85)
    mp4 = finish(OUT, BASE, os.path.join(tmp, "video.mp4"), sy.master(m, reverb=0.2, fade=0.3, sub=0.4), tmp)
    loud_fix_db = match_loudness(mp4, tmp)
    times = [0.03, 0.4, 0.8, 1.2, 1.6, 2.0, 2.4, 2.8, 3.2, 3.6, 3.9, 4.3, 4.8, 5.3, 6.0, 6.8, 7.6, 8.1]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"slow": [T_STOP0, T_STOP1], "price_bump": T_BUMP, "reveal": [T_REV, T_REV + REV_D],
                       "punch": T_PUNCH, "cta": T_CTA, "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
