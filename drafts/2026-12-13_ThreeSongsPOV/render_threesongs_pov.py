"""Eazy88 POV clip (van series) — "No signal for hours and only 3 songs downloaded."
The van drives on, the play counter climbs, the hours go by. Punch: "Hour 7: you're doing the harmonies."

Format: POV humour, no voiceover, ~8.4 s. Drawn in code (van_kit road), brand tokens, procedural sound.
The joke is also written on screen (play counter, "LA LA LAAA" bubble), so it works with the sound off.
Usage (from the repository root):
  python3 -I drafts/2026-12-13_ThreeSongsPOV/render_threesongs_pov.py <out_dir>
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "templates", "tools"))
from pov_kit import (C, FPS, SR, TOK, BlendDraw, Encoder, Synth, anton, audio_report, band_mask, clamp,  # noqa: E402
                     comp, contact_sheet, faded, finish, jakarta, lerp, make_background, make_cta, make_signature,
                     make_static, match_loudness, probe, smooth, text_block)
from van_kit import Road, van_art  # noqa: E402

BASE = "Eazy88_TikTok_ThreeSongsPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: NO SIGNAL FOR HOURS", "AND ONLY *3 SONGS*", "DOWNLOADED."]
PUNCH = ["HOUR 7: YOU'RE DOING", "*THE HARMONIES.*"]
CTA = ["SEND THIS TO THE MATE WHO", "*FORGOT THE PLAYLIST*"]

T_REV, REV_D = 4.0, 0.8           # zoom out on the empty road
T_PUNCH = 4.35
T_CTA = 5.6
T_SIG = 6.2
DUR = 8.4
LOOP = 1.2                        # the song: one 1.2 s phrase, on repeat

SA, SB = 1.0, 0.5
VX_A = 250                        # van rear on screen (camera follows the van)
GY_A, GY_B = 1300, 1250
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380
V0 = 260.0

# play counter: 1x at the start, then it races (the hours go by)
PLAY_KEYS = [(0.0, 1), (0.4, 2), (1.0, 3), (1.6, 8), (2.2, 17), (2.8, 29), (3.4, 44), (T_REV, 58)]
HOUR_KEYS = [(0.0, 1), (1.2, 2), (1.8, 3), (2.4, 4), (3.0, 5), (3.6, 6), (T_REV, 7)]


def step(keys, t):
    v = keys[0][1]
    for tk, val in keys:
        if t >= tk:
            v = val
    return v


def plays_at(t):
    """Smoothly counting number shown on the chip."""
    for (t0, a), (t1, b) in zip(PLAY_KEYS, PLAY_KEYS[1:]):
        if t0 <= t < t1:
            return int(a + (b - a) * clamp((t - t0) / (t1 - t0)))
    return PLAY_KEYS[-1][1]


def speed(t):
    return V0


def sun(t, top, hz):
    """The sun crosses the sky as the hours go by (stays high enough for a bright scene)."""
    e = clamp(t / T_REV)
    return lerp(180, 860, e), top + 90 + 50 * math.sin(e * math.pi * 0.9), 44, C["cream"]


def no_service_chip():
    f = jakarta(30, "ExtraBold")
    lab = "NO SERVICE"
    w = int(f.getlength(lab) + 118)
    im = Image.new("RGBA", (w, 62), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 61), 31, fill=TOK["n800"] + (235,))
    for i in range(4):   # empty signal bars, crossed out
        h = 10 + i * 7
        d.rounded_rectangle((22 + i * 13, 46 - h, 31 + i * 13, 46), 2, fill=TOK["n600"] + (255,))
    d.line([(20, 16), (74, 48)], fill=C["primary"] + (255,), width=5)
    d.text((92, 13), lab, font=f, fill=C["cream"] + (255,))
    return im


def song_chip(t):
    """'PLAYED 31 TIMES' — the number counts up as the hours go by."""
    n = plays_at(t)
    f = jakarta(36, "ExtraBold")
    fn = anton(58)
    a, b, c = "PLAYED ", f"{n}", " TIMES"
    w = int(f.getlength(a) + fn.getlength(b) + f.getlength(c) + 110)
    im = Image.new("RGBA", (w, 84), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 83), 42, fill=TOK["n800"] + (240,))
    note(d, 38, 50, 1.25, C["orange"])
    x = 76
    d.text((x, 20), a, font=f, fill=C["cream"] + (255,))
    x += f.getlength(a)
    d.text((x, 4), b, font=fn, fill=C["sun"] + (255,))
    x += fn.getlength(b)
    d.text((x, 20), c, font=f, fill=C["cream"] + (255,))
    return im


def hour_chip(t):
    f = jakarta(30, "ExtraBold")
    lab = f"HOUR {step(HOUR_KEYS, t)}"
    w = int(f.getlength(lab) + 48)
    im = Image.new("RGBA", (w, 62), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 61), 31, fill=C["primary"] + (240,))
    d.text((24, 13), lab, font=f, fill=C["cream"] + (255,))
    return im


def note(d, x, y, k, col, alpha=255):
    """Drawn eighth note (the fonts have no music glyph)."""
    r = 9 * k
    d.ellipse((x - r * 1.3, y - r, x + r * 1.3, y + r), fill=col + (alpha,))
    d.rectangle((x + r * 1.0, y - 30 * k, x + r * 1.0 + 4 * k, y), fill=col + (alpha,))
    d.polygon([(x + r + 4 * k, y - 30 * k), (x + r + 18 * k, y - 20 * k), (x + r + 18 * k, y - 14 * k),
               (x + r + 4 * k, y - 22 * k)], fill=col + (alpha,))


def lala_bubble(k):
    """Speech bubble 'LA LA LAAA!' with two notes; k = pop scale."""
    f = anton(int(70 * k))
    txt = "LA LA LAAA!"
    tw = f.getlength(txt)
    w, h = int(tw + 150 * k), int(f.size * 1.5)
    im = Image.new("RGBA", (w, h + int(34 * k)), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, h), 28 * k, fill=C["cream"] + (255,))
    d.polygon([(w * 0.22, h - 2), (w * 0.18, h + 32 * k), (w * 0.36, h - 2)], fill=C["cream"] + (255,))
    note(d, 40 * k, h * 0.62, 1.1 * k, C["primary"])
    d.text((76 * k, h * 0.5 - f.size * 0.62), txt, font=f, fill=C["bg"] + (255,))
    note(d, w - 50 * k, h * 0.62, 1.1 * k, C["primary"])
    return im


def make_music():
    """One cheerful original phrase on repeat (that is the joke); after the punch a second voice adds harmonies."""
    sy = Synth(13)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    mel = [587.33, 739.99, 880.0, 739.99, 783.99, 739.99, 659.25, 587.33]     # D5 F#5 A5 F#5 G5 F#5 E5 D5
    har = [739.99, 880.0, 1108.73, 880.0, 987.77, 880.0, 783.99, 739.99]      # a third above
    chords = [(293.66, 369.99, 440.0), (392.0, 493.88, 587.33)]
    t0 = 0.0
    while t0 < DUR - 0.6:
        for i, f in enumerate(mel):
            put(m, sy.pluck(f, 0.3, 0.13 if t0 < T_REV else 0.11, decay=0.992), t0 + i * LOOP / 8)
        for j, ch in enumerate(chords):
            for q, f in enumerate(ch):
                put(m, sy.pluck(f, 0.5, 0.06, decay=0.994), t0 + j * LOOP / 2 + q * 0.012)
        if t0 >= T_PUNCH - 0.1:   # "doing the harmonies": a sung-sounding second line
            for i, f in enumerate(har):
                put(m, sy.tone(f, LOOP / 8 * 0.95, 0.07, a=0.02, r=0.06, nh=8, tilt=1.4, detune=(-4, 4),
                               vib=0.012, vib_rate=5.5, vib_delay=0.04), t0 + i * LOOP / 8)
        t0 += LOOP
    put(m, sy.bell(1174.66, 0.1), 0.02)
    for f in (587.33, 739.99, 880.0, 1174.66):
        put(m, sy.bell(f, 0.05), DUR - 0.85)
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
    road = Road(DUR, speed, sky, sun=sun, bush_rows=(46, 60), seed=7)
    van = van_art()
    nsc = no_service_chip()

    m, sy = make_music()
    put = sy.put
    last_n = None
    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        s = SA * ((SB / SA) ** e)
        vx = lerp(VX_A, 540 - 170 * SB, e)
        gy = lerp(GY_A, GY_B, e)
        top = lerp(R_TOP_A, R_TOP_B, e)

        def front(scene, d, ctx):
            # notes floating out of the open window, more and more as the hours go by
            nn = 2 + int(4 * clamp(t / T_REV))
            for i in range(nn):
                ph = (t * 0.9 + i / nn) % 1.0
                x = ctx["vx"] + ctx["vw"] * 0.78 + (ph * 160 + 30 * math.sin(ph * 6 + i)) * ctx["s"]
                y = ctx["van_y"] + 30 * ctx["s"] - ph * 260 * ctx["s"]
                a = int(255 * min(1.0, ph * 5) * min(1.0, (1 - ph) * 2.5))
                note(d, x, y, 2.6 * ctx["s"], C["primary"] if i % 2 else C["bg"], a)

        scene, ctx = road.draw(t, s, vx, gy, top, van, front_of_van=front, bounce=1.5)
        if t < T_REV + 0.2:
            a = 1 - clamp((t - T_REV) / 0.2)
            comp(scene, faded(nsc, a), 80, top + 36)
            sc = song_chip(t)
            n = plays_at(t)
            pop = 1 + (0.12 if n != last_n and t > 0.3 else 0.0)
            if pop > 1:
                sc = sc.resize((int(sc.width * pop), int(sc.height * pop)), Image.LANCZOS)
            comp(scene, faded(sc, a), 80, top + 112 - (sc.height - 84) / 2)
            if t >= 1.2:
                hc = hour_chip(t)
                comp(scene, faded(hc, a * clamp((t - 1.2) / 0.15)), 1000 - hc.width - 60, top + 36)
            if n != last_n and last_n is not None and n <= 3:
                put(m, sy.tick(0.1, 2200.0), t)
            last_n = n
        if t >= T_PUNCH - 0.15:   # the van sings
            dt = t - (T_PUNCH - 0.15)
            k = 1 + 0.3 * math.exp(-dt * 10)
            bub = lala_bubble(k * 0.9)
            bx = ctx["vx"] + ctx["vw"] * 0.55
            by = ctx["van_y"] - bub.height - 20
            comp(scene, faded(bub, clamp(dt / 0.12)), bx, by)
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
    put(m, sy.whoosh(0.6, 0.12), T_REV - 0.1)
    mp4 = finish(OUT, BASE, os.path.join(tmp, "video.mp4"), sy.master(m, reverb=0.2, fade=0.3, sub=0.4), tmp)
    loud_fix_db = match_loudness(mp4, tmp)
    times = [0.03, 0.4, 0.8, 1.3, 1.9, 2.5, 3.1, 3.7, 4.1, 4.5, 5.0, 5.7, 6.4, 7.2, 8.1]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"first_change": 0.4, "hours_race": [1.2, T_REV], "reveal": [T_REV, T_REV + REV_D],
                       "punch": T_PUNCH, "cta": T_CTA, "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
