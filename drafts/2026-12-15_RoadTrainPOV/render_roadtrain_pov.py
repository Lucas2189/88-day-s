"""Eazy88 POV clip (van series) — "A road train overtakes your van."
HOOONK! The truck passes in the far lane, trailer after trailer (counted on screen); the van wobbles in the gust and
the surfboard rattles, then flies off the roof. Punch: "Your surfboard: now in another state."
CTA: "Send this to the mate who never straps the board" (the gag doubles as a reminder to strap your load).

Format: POV humour, no voiceover, ~8.4 s. Drawn in code (van_kit road), brand tokens, procedural sound. Sounds are
also written on screen ("HOOONK!", "WHOOSH"), so it works with the sound off. The truck is an original drawing.
Usage (from the repository root):
  python3 -I drafts/2026-12-15_RoadTrainPOV/render_roadtrain_pov.py <out_dir>
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "templates", "tools"))
from pov_kit import (C, FPS, SR, TOK, BlendDraw, Encoder, Synth, anton, audio_report, band_mask, clamp,  # noqa: E402
                     comp, contact_sheet, ease_out_back, faded, finish, jakarta, lerp, make_background, make_cta,
                     make_signature, make_static, match_loudness, probe, scaled, smooth, text_block)
from van_kit import RS, VAN_W, Road, day_sun, paste, van_art  # noqa: E402

BASE = "Eazy88_TikTok_RoadTrainPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: A *ROAD TRAIN*", "OVERTAKES YOUR VAN."]
PUNCH = ["YOUR SURFBOARD:", "*NOW IN ANOTHER STATE.*"]
CTA = ["SEND THIS TO THE MATE WHO", "*NEVER STRAPS THE BOARD*"]

T_HONK = 0.3
T_PASS0, T_PASS1 = 0.35, 3.55     # truck nose enters at the left edge ... truck tail passes the van's nose
T_FLY = 3.45                      # the gust takes the board
T_REV, REV_D = 4.0, 0.8
T_PUNCH = 4.35
T_CTA = 5.6
T_SIG = 6.2
DUR = 8.4

SA, SB = 1.0, 0.5
VX_A = 300                        # van rear on screen
GY_A, GY_B = 1300, 1250
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380
V0 = 240.0
LANE_UP = 22                      # the far lane: the truck sits a little higher, behind the van

CAB_W, TRL_W, GAP, TRUCK_H = 250, 420, 22, 232
N_TRL = 3
TRUCK_L = CAB_W + N_TRL * (TRL_W + GAP)


def speed(t):
    return V0


def truck_art():
    """Prime mover facing right (cab on the right) pulling three box trailers. Original drawing, no brand."""
    w, h = TRUCK_L, TRUCK_H
    im = Image.new("RGBA", (w * RS, h * RS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im, "RGBA")
    S = lambda *v: tuple(int(round(x * RS)) for x in v)  # noqa: E731
    body = [C["cream"], TOK["secondary_dark"], C["cream"]]
    for i in range(N_TRL):   # trailers from the back (left) to the front
        x0 = i * (TRL_W + GAP)
        d.rounded_rectangle(S(x0, 20, x0 + TRL_W, 180), 10 * RS, fill=body[i] + (255,))
        d.rectangle(S(x0 + 6, 36, x0 + TRL_W - 6, 44), fill=(C["primary"] if i != 1 else C["sun"]) + (255,))
        d.rectangle(S(x0 + 30, 180, x0 + TRL_W - 30, 190), fill=TOK["n800"] + (255,))
        for wx in (x0 + 60, x0 + 120, x0 + TRL_W - 120, x0 + TRL_W - 60):
            d.ellipse(S(wx - 27, 178, wx + 27, 232), fill=C["ink_deep"] + (255,))
            d.ellipse(S(wx - 9, 196, wx + 9, 214), fill=TOK["n600"] + (255,))
        if i < N_TRL - 1:   # drawbar to the next one
            d.rectangle(S(x0 + TRL_W - 4, 172, x0 + TRL_W + GAP + 4, 180), fill=TOK["n800"] + (255,))
    x0 = N_TRL * (TRL_W + GAP)
    d.rectangle(S(x0 - GAP - 4, 172, x0 + 30, 182), fill=TOK["n800"] + (255,))
    d.rounded_rectangle(S(x0 + 20, 150, x0 + CAB_W, 190), 8 * RS, fill=TOK["n800"] + (255,))          # chassis
    d.rounded_rectangle(S(x0 + 70, 40, x0 + CAB_W - 10, 172), 18 * RS, fill=C["primary"] + (255,))   # cab
    d.rounded_rectangle(S(x0 + 150, 58, x0 + CAB_W - 22, 108), 10 * RS, fill=C["bg"] + (255,))       # window
    d.rectangle(S(x0 + 84, 0, x0 + 98, 60), fill=TOK["n600"] + (255,))                               # exhaust stack
    d.rounded_rectangle(S(x0 + CAB_W - 16, 120, x0 + CAB_W + 6, 176), 6 * RS, fill=TOK["n600"] + (255,))   # bull bar
    d.ellipse(S(x0 + CAB_W - 30, 128, x0 + CAB_W - 10, 148), fill=C["sun"] + (255,))
    for wx in (x0 + 90, x0 + 200):
        d.ellipse(S(wx - 29, 174, wx + 29, 232), fill=C["ink_deep"] + (255,))
        d.ellipse(S(wx - 10, 193, wx + 10, 213), fill=C["cream"] + (255,))
    return im


def board_art():
    """The surfboard from van_art, as a separate piece so it can rattle and fly."""
    w, h = 264, 18
    im = Image.new("RGBA", (w * RS, h * RS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im, "RGBA")
    d.rounded_rectangle((0, 0, w * RS - 1, h * RS - 1), 9 * RS, fill=C["cream"] + (255,))
    d.rectangle((48 * RS, 7 * RS, 216 * RS, 11 * RS), fill=C["green"] + (255,))
    return im


def front_rel(t):
    """Truck nose position relative to the van's rear (world units)."""
    start = -(VX_A + 40)                               # just off the left edge of the screen
    end = VAN_W + TRUCK_L + 60                         # tail just past the van's nose
    e = clamp((t - T_PASS0) / (T_PASS1 - T_PASS0))
    return lerp(start, end, e) + max(0.0, t - T_PASS1) * (end - start) / (T_PASS1 - T_PASS0)


def trailer_count(t):
    """How many trailers have been passing the van so far (cab first, then trailers)."""
    rel = front_rel(t) - VAN_W            # how far the nose is past the van's nose
    if rel < CAB_W:
        return 0
    return min(N_TRL, 1 + int((rel - CAB_W) / (TRL_W + GAP)))


def chip(text, fill, fg, size=40):
    f = jakarta(size, "ExtraBold")
    w = int(f.getlength(text) + 52)
    h = int(size * 1.9)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=fill + (240,))
    d.text((26, h / 2 - size * 0.62), text, font=f, fill=fg + (255,))
    return im


def shout(txt, size, col, angle):
    f = anton(int(size))
    tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(f.size * 1.5)), (0, 0, 0, 0))
    td = BlendDraw(tile, "RGBA")
    for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        td.text((20 + ox, 8 + oy), txt, font=f, fill=C["bg"] + (255,))
    td.text((20, 8), txt, font=f, fill=col + (255,))
    return tile.rotate(angle, expand=True, resample=Image.BICUBIC)


def gust(t):
    """0..1: how hard the van is being pushed (strongest while the truck is alongside, peak at the tail)."""
    rel = front_rel(t)
    alongside = clamp((rel - 0) / 200) * (1 - clamp((rel - (VAN_W + TRUCK_L)) / 260))
    return alongside * (0.55 + 0.45 * clamp((rel - TRUCK_L * 0.7) / (TRUCK_L * 0.3)))


def make_music():
    sy = Synth(15)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    for f in (233.08, 293.66, 349.23):   # HOOONK: brassy air-horn chord
        put(m, sy.tone(f, 0.55, 0.075, a=0.01, r=0.08, nh=22, tilt=0.55, detune=(-5, 5)), T_HONK)
    beat, t, k = 0.24, 0.0, 0   # driving groove, it gets drowned by the truck
    bass = [196.0, 196.0, 246.94, 196.0, 293.66, 196.0, 261.63, 246.94]
    while t < T_FLY:
        put(m, sy.pluck(bass[(k // 2) % 8] * (2 if k % 2 else 1), 0.25, 0.09, decay=0.99), t)
        if k % 2:
            put(m, sy.tick(0.04, 6000.0), t)
        t += beat
        k += 1
    t = T_PASS0 + 0.3
    while t < T_PASS1:   # rumble of the trailers going by (noise, kept above 150 Hz)
        put(m, sy.whoosh(0.5, 0.05 + 0.04 * gust(t), peak=0.5), t)
        t += 0.25
    put(m, sy.whoosh(0.8, 0.14, peak=0.35), T_FLY - 0.05)          # the gust takes the board
    put(m, sy.tone(880.0, 0.5, 0.07, a=0.01, r=0.1, nh=6, tilt=1.4, detune=(0,), glide=(1760.0, 0.0)), T_FLY)   # board flying off
    for i, f in enumerate((392.0, 369.99, 349.23, 329.63)):           # sad trombone
        put(m, sy.tone(f, 0.24 if i < 3 else 0.7, 0.12, a=0.02, r=0.12, nh=18, tilt=0.85, detune=(-3, 3),
                       wah=(380, 1300), glide=(f * 0.95, 0.05), vib=0.02 if i == 3 else 0.0, vib_rate=5.0,
                       vib_delay=0.2), T_PUNCH + 0.05 + i * 0.27)
    prog = [(392.0, 493.88, 587.33), (440.0, 523.25, 659.25), (349.23, 440.0, 523.25), (392.0, 493.88, 587.33)]
    t, k = 5.7, 0
    while t < DUR - 0.25:
        for j, f in enumerate(prog[(k // 2) % 4]):
            put(m, sy.pluck(f, 0.3, 0.07, decay=0.99), t + 0.25 + j * 0.01)
        t += 0.5
        k += 1
    for f in (783.99, 987.77, 1174.66):
        put(m, sy.bell(f, 0.06), DUR - 0.85)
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
    road = Road(DUR, speed, sky, sun=lambda t, top, hz: day_sun(t, top, hz, x=860, y_off=100), bush_rows=(46, 60),
                seed=9)
    van = van_art(surfboard=False)
    truck = truck_art()
    board = board_art()
    chips = [chip("THE CAB…", TOK["n800"], C["cream"])] + \
            [chip(f"TRAILER {i + 1}…", TOK["n800"], C["cream"]) for i in range(N_TRL)]

    m, sy = make_music()
    put = sy.put
    last_k = None
    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        s = SA * ((SB / SA) ** e)
        vx = lerp(VX_A, 540 - 170 * SB - 140, e)
        gy = lerp(GY_A, GY_B, e)
        top = lerp(R_TOP_A, R_TOP_B, e)
        g = gust(t)
        ang = 2.6 * g * math.sin(t * 17)
        dy = -3 * g * abs(math.sin(t * 23))

        def behind(scene, d, ctx):
            s_, X = ctx["s"], ctx["X"]
            tx = ctx["vx"] + (front_rel(t) - TRUCK_L) * s_
            tw, th = TRUCK_L * s_, TRUCK_H * s_
            if tx < 1080 + 20 and tx + tw > -20:
                bob = 2 * math.sin(t * 29) * s_
                paste(scene, scaled(("truck", round(tw)), truck, tw, th), tx, ctx["gy"] - LANE_UP * s_ - th + 8 * s_ + bob)
            # red dust kicked up behind the truck
            rng = np.random.default_rng(int(t * FPS))
            for _ in range(10):
                px = tx - rng.uniform(0, 160) * s_
                py = ctx["gy"] - LANE_UP * s_ - rng.uniform(0, 60) * s_
                r = rng.uniform(14, 34) * s_
                d.ellipse((px - r, py - r, px + r, py + r), fill=C["sunset"] + (70,))

        def front(scene, d, ctx):
            s_ = ctx["s"]
            bw, bh = 264 * s_, 18 * s_
            bx = ctx["vx"] + 38 * s_
            by = ctx["van_y"] + 10 * s_ + 4 * g * math.sin(t * 41) * s_
            rot = 3 * g * math.sin(t * 37)
            if t >= T_FLY:   # the gust lifts the board up and back, spinning
                q = t - T_FLY
                bx += -300 * q * s_
                by += -300 * q * s_ + 60 * q * q * s_
                rot = 200 * q
                k = 1 + 0.9 * smooth(q / 0.6)   # cartoon: it tumbles towards the camera
                bw, bh = bw * k, bh * k * 1.6
            im = scaled(("board", round(bw), round(bh)), board, bw, bh)
            if rot:
                im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
            paste(scene, im, bx + bw / 2 - im.width / 2, by + bh / 2 - im.height / 2)

        scene, ctx = road.draw(t, s, vx, gy, top, van, behind_van=behind, front_of_van=front, bounce=1.2,
                               van_dy=dy, van_angle=ang)
        ga = 1 - clamp((t - T_REV) / 0.25)
        if ga > 0:
            k = trailer_count(t) if front_rel(t) > VAN_W else -1
            if k >= 0:
                if k != last_k:
                    put(m, sy.tick(0.12, 2000.0 + 250 * k), t)
                    t_k = t
                    last_k = k
                pop = 0.6 + 0.4 * ease_out_back(clamp((t - t_k) / 0.22))
                ch = chips[k]
                ch = ch.resize((max(1, int(ch.width * pop)), max(1, int(ch.height * pop))), Image.BICUBIC)
                comp(scene, faded(ch, ga), 940 - ch.width, top + 40)
            if T_HONK <= t < 1.3:
                q = t - T_HONK
                sh = shout("HOOONK!", 96 * (1 + 0.3 * math.exp(-q * 9)), C["sun"], 6 * math.sin(t * 45))
                comp(scene, faded(sh, ga * (1 - clamp((t - 1.1) / 0.2))), 80, top + 30)
        if T_FLY <= t < T_PUNCH + 0.4:
            q = t - T_FLY
            sh = shout("WHOOSH!", 84 * (1 + 0.25 * math.exp(-q * 9)), C["cream"], -8)
            comp(scene, faded(sh, clamp(q / 0.1) * (1 - clamp((t - T_PUNCH - 0.2) / 0.2))), 560, top + 60)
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
    mp4 = finish(OUT, BASE, os.path.join(tmp, "video.mp4"), sy.master(m, reverb=0.2, fade=0.3, sub=0.4), tmp)
    loud_fix_db = match_loudness(mp4, tmp)
    times = [0.03, 0.4, 0.8, 1.2, 1.6, 2.0, 2.4, 2.8, 3.2, 3.5, 3.8, 4.1, 4.4, 4.7, 5.0, 5.4, 6.6, 8.2]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"honk": T_HONK, "pass": [T_PASS0, T_PASS1], "board_flies": T_FLY, "reveal": [T_REV, T_REV + REV_D],
                       "punch": T_PUNCH, "cta": T_CTA, "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
