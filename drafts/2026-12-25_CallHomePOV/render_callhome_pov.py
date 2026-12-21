"""Eazy88 POV clip (Christmas Day, van at the beach) — "You video call home on Christmas Day."
Here: 1 pm, 34°C, the van in a Santa hat. RING… RING… Home picks up: 3:30 am, −2°C, Mum half asleep. "…HELLO??"
You: "MERRY CHRISTMAS! IT'S 34° HERE!" Mum wakes right up. Punch: "Mum, at 3:30 am: “Wearing sunscreen?”"
Then "…AND A HAT?" CTA: "Send this to someone back home."

Times: 1 pm in Adelaide (ACDT, UTC+10:30) is 3:30 am in Central Europe (CET, UTC+1) on 25 Dec. The call, the
people and the temperatures are fiction. The phone call screen is a plain drawing, not any real app.
Format: POV humour, no voiceover, ~8.6 s. Drawn in code, brand tokens, procedural sound. Everything that matters
is written on screen.
Usage (from the repository root):
  python3 -I drafts/2026-12-25_CallHomePOV/render_callhome_pov.py <out_dir>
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
from van_kit import col_mix, van_art  # noqa: E402

BASE = "Eazy88_TikTok_CallHomePOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: YOU VIDEO", "CALL HOME ON", "*CHRISTMAS DAY.*"]
PUNCH = ["MUM, AT 3:30 AM:", "*“WEARING SUNSCREEN?”*"]
CTA = ["SEND THIS TO SOMEONE", "*BACK HOME*"]

T_RING = (0.35, 0.85)
T_ANSWER = 1.3
T_HELLO = 1.45
T_YOU = 2.3
T_AWAKE = 3.2          # Mum leans in, eyes wide open
T_REV, REV_D = 4.0, 0.45
T_PUNCH = 4.35
T_HAT = 5.05
T_CTA = 5.9
T_SIG = 6.5
DUR = 8.6
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380

SS, OY, BH = 2, 640, 760
OUTL = TOK["n800"]
PH = (300, 836, 860, 1500)             # phone body
SC = (318, 854, 842, 1482)             # screen
WIN = (344, 960, 520, 1100)            # bedroom window (on the screen)
PIP = (704, 884, 822, 1024)            # your little self-view
MX, MY = 560, 1196                     # Mum's head centre


class P:
    """Draw on the 2x strip with screen coordinates."""

    def __init__(self, im):
        self.d = ImageDraw.Draw(im, "RGBA")

    @staticmethod
    def b(box):
        x0, y0, x1, y1 = box
        return (x0 * SS, (y0 - OY) * SS, x1 * SS, (y1 - OY) * SS)

    @staticmethod
    def pts(pts):
        return [(x * SS, (y - OY) * SS) for x, y in pts]

    def ell(self, box, fill, ow=0, oc=OUTL):
        self.d.ellipse(self.b(box), fill=fill, outline=oc if ow else None, width=int(ow * SS))

    def rr(self, box, r, fill, ow=0, oc=OUTL):
        self.d.rounded_rectangle(self.b(box), int(r * SS), fill=fill, outline=oc if ow else None, width=int(ow * SS))

    def rect(self, box, fill):
        self.d.rectangle(self.b(box), fill=fill)

    def poly(self, pts, fill, ow=0, oc=OUTL):
        self.d.polygon(self.pts(pts), fill=fill, outline=oc if ow else None, width=int(ow * SS))

    def chord(self, box, a0, a1, fill):
        self.d.chord(self.b(box), a0, a1, fill=fill)

    def line(self, pts, fill, w):
        self.d.line(self.pts(pts), fill=fill, width=int(w * SS), joint="curve")
        for x, y in (pts[0], pts[-1]):
            r = w / 2
            self.ell((x - r, y - r, x + r, y + r), fill)


def beach_bg():
    im = Image.new("RGBA", (W, H), C["bg"] + (255,))
    d = BlendDraw(im, "RGBA")
    for y in range(640, 906, 4):
        e = clamp((y - 640) / 266)
        d.rectangle((0, y, W, y + 4), fill=col_mix(C["orange"], C["sun"], e ** 1.3) + (255,))
    for g, a in ((2.2, 40), (1.6, 70)):
        d.ellipse((150 - 54 * g, 760 - 54 * g, 150 + 54 * g, 760 + 54 * g), fill=C["cream"] + (a,))
    d.ellipse((96, 706, 204, 814), fill=C["cream"] + (255,))
    d.rectangle((0, 906, W, 956), fill=TOK["n800"] + (255,))
    for k in range(5):
        yy = 912 + k * 9
        d.rectangle((150 - 30 - 18 * k, yy, 150 + 30 + 18 * k, yy + 3), fill=C["sunset"] + (150,))
    d.rectangle((0, 956, W, 1400), fill=C["sun"] + (255,))
    d.rectangle((0, 956, W, 968), fill=C["muted"] + (255,))
    for k in range(8):
        x = 20 + k * 140
        d.arc((x, 1120 + (k % 2) * 60, x + 60, 1140 + (k % 2) * 60), 200, 340, fill=C["orange"] + (130,), width=3)
    van = van_art(surfboard=True)
    s = 0.82
    vw, vh = int(340 * s), int(170 * s)
    vim = van.resize((vw, vh), Image.LANCZOS)
    vx, vy = 14, 1070 - vh
    im.alpha_composite(vim, (vx, vy))
    S = lambda x, y: (vx + x * s, vy + y * s)  # noqa: E731
    d.polygon([S(206, 40), S(318, 40), S(300, -40), S(250, -70)], fill=C["primary"] + (255,))   # Santa hat on the roof
    d.ellipse((*S(232, -92), *S(266, -58)), fill=C["cream"] + (255,))
    d.rounded_rectangle((*S(196, 30), *S(328, 50)), int(10 * s), fill=C["cream"] + (255,))
    return im


def draw_phone(p, t, awake, hat_q):
    p.rr(PH, 56, OUTL + (255,), 4, TOK["n600"] + (255,))
    if t < T_ANSWER:   # calling: plain drawn call screen
        p.rr(SC, 40, col_mix(OUTL, C["bg"], 0.4) + (255,))
        cx, cy = 580, 1110
        for k in range(3):   # ringing waves
            ph = ((t - 0.2) * 1.6 + k / 3) % 1.0
            r = 96 + 110 * ph
            a = int(150 * (1 - ph))
            p.ell((cx - r, cy - r, cx + r, cy + r), None, 5, C["green"] + (a,))
        p.ell((cx - 90, cy - 90, cx + 90, cy + 90), C["green"] + (255,), 5)
        p.ell((cx - 30, cy - 56, cx + 30, cy + 4), C["cream"] + (255,))           # simple person icon
        p.chord((cx - 56, cy + 14, cx + 56, cy + 110), 180, 360, C["cream"] + (255,))
        return
    p.rr(SC, 40, col_mix(C["bg"], OUTL, 0.55) + (255,))                          # dark bedroom
    p.ell((300, 1060, 520, 1300), C["sun"] + (40,))                              # bedside lamp glow
    p.ell((350, 1110, 470, 1250), C["sun"] + (40,))
    p.rr(WIN, 8, C["bg"] + (255,), 5, col_mix(C["cream"], C["muted"], 0.4) + (255,))   # window, snowing outside
    p.line([((WIN[0] + WIN[2]) / 2, WIN[1] + 4), ((WIN[0] + WIN[2]) / 2, WIN[3] - 4)], col_mix(C["cream"], C["muted"], 0.4) + (255,), 5)
    rng = np.random.default_rng(25)
    for _ in range(26):
        x0, ph, sp = rng.uniform(WIN[0] + 8, WIN[2] - 8), rng.uniform(0, 1), rng.uniform(0.25, 0.45)
        y = WIN[1] + 6 + ((ph + t * sp) % 1.0) * (WIN[3] - WIN[1] - 12)
        x = x0 + 5 * math.sin(t * 2 + ph * 6)
        p.ell((x - 3.5, y - 3.5, x + 3.5, y + 3.5), C["cream"] + (230,))
    p.rect((WIN[0] + 4, WIN[3] - 18, WIN[2] - 4, WIN[3] - 5), C["cream"] + (220,))    # snow on the sill
    # Mum: dressing gown, sleep mask pushed up, messy bun. Leans in (bigger) once she's awake.
    k = 1 + 0.22 * awake
    hx, hy = MX, MY - 30 * awake
    R = lambda *v: tuple(((x - MX) * k + MX if i % 2 == 0 else (x - MY) * k + hy) for i, x in enumerate(v))  # noqa: E731
    p.rr(R(MX - 190, MY + 70, MX + 190, MY + 420), 90, C["green"] + (255,), 5)                          # gown
    p.poly([R(MX - 60, MY + 70), R(MX, MY + 190), R(MX + 60, MY + 70)], C["cream"] + (255,))           # collar
    p.ell(R(MX - 70, MY - 150, MX + 70, MY - 30), TOK["n600"] + (255,), 5)                              # bun
    for a in (-0.9, -0.3, 0.4, 1.0):   # flyaway hairs
        x0, y0 = R(MX + 60 * math.sin(a), MY - 120)
        x1, y1 = R(MX + 110 * math.sin(a), MY - 160 - 20 * math.cos(a))
        p.line([(x0, y0), (x1, y1)], TOK["n600"] + (255,), 6)
    p.ell(R(MX - 96, MY - 96, MX + 96, MY + 96), C["cream"] + (255,), 5)                                # head
    p.rr(R(MX - 92, MY - 82, MX + 92, MY - 46), 18, C["primary"] + (255,), 4)                           # sleep mask
    for ex in (MX - 36, MX + 36):
        if awake < 0.5:   # half asleep
            p.line([R(ex - 16, MY - 6), R(ex + 16, MY - 6)], OUTL + (255,), 6)
        else:             # wide awake, worried
            p.ell(R(ex - 18, MY - 26, ex + 18, MY + 10), (255, 255, 255, 255), 4)
            p.ell(R(ex - 7, MY - 15, ex + 7, MY - 1), OUTL + (255,))
            tilt = -8 if ex < MX else 8   # worried eyebrows (inner ends up)
            p.line([R(ex - 20, MY - 38 - tilt), R(ex + 20, MY - 38 + tilt)], OUTL + (255,), 5)
    if awake < 0.5:
        yawn = 0.5 + 0.5 * math.sin(t * 3)
        p.ell(R(MX - 14, MY + 32, MX + 14, MY + 52 + 14 * yawn), OUTL + (255,))                       # yawn
    else:
        p.ell(R(MX - 12, MY + 38, MX + 12, MY + 58), OUTL + (255,))                                     # "o"
    if t >= T_AWAKE and awake > 0.3:   # "!" over her head
        q = t - T_AWAKE
        a = int(255 * clamp(q / 0.1) * (1 - clamp((q - 0.7) / 0.2)))
        if a > 0:
            p.rr((MX + 120, hy - 250, MX + 146, hy - 170), 12, C["sun"] + (a,), 4, OUTL + (a,))
            p.ell((MX + 120, hy - 160, MX + 146, hy - 134), C["sun"] + (a,), 4, OUTL + (a,))
    # your self-view: you at the beach in a hat
    p.rr(PIP, 16, C["orange"] + (255,), 4, C["cream"] + (255,))
    p.rect((PIP[0] + 4, PIP[3] - 40, PIP[2] - 4, PIP[3] - 16), C["sun"] + (255,))
    px, py = (PIP[0] + PIP[2]) / 2, PIP[3] - 52
    p.ell((px - 26, py - 26, px + 26, py + 26), C["cream"] + (255,), 3)
    p.ell((px - 46, py - 26, px + 46, py - 12), C["sun"] + (255,), 3)
    p.rr((px - 26, py - 50, px + 26, py - 18), 12, C["sun"] + (255,), 3)


def fingers(p):
    """Your fingers behind the phone's right edge (drawn first, only the tips show)."""
    for k in range(3):
        y = 1180 + k * 62
        p.rr((800, y, 884, y + 54), 26, C["cream"] + (255,), 5)


def hand(p):
    """Your thumb on the phone's left edge and your sleeve."""
    p.rr((272, 1262, 336, 1392), 30, C["cream"] + (255,), 5)
    p.rr((850, 1350, 1010, 1430), 30, C["green"] + (255,), 5)


def chip(lines_or_text, w=None, size=36, icon=None):
    f = jakarta(size, "ExtraBold")
    txt = lines_or_text
    w = w or int(f.getlength(txt) + 56 + (52 if icon else 0))
    im = Image.new("RGBA", (w, 72), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 71), 36, fill=TOK["n800"] + (238,))
    x = 28
    if icon == "sun":
        d.ellipse((x, 22, x + 28, 50), fill=C["sun"] + (255,))
        for a in range(8):
            ang = a * math.pi / 4
            d.line([(x + 14 + 19 * math.cos(ang), 36 + 19 * math.sin(ang)), (x + 14 + 25 * math.cos(ang), 36 + 25 * math.sin(ang))],
                   fill=C["sun"] + (255,), width=4)
        x += 52
    elif icon == "snow":
        for a in range(3):
            ang = a * math.pi / 3
            d.line([(x + 14 - 15 * math.cos(ang), 36 - 15 * math.sin(ang)), (x + 14 + 15 * math.cos(ang), 36 + 15 * math.sin(ang))],
                   fill=C["cream"] + (255,), width=4)
        x += 52
    d.text((x, 14), txt, font=f, fill=C["cream"] + (255,))
    return im


def bubble(text, who, size=40):
    f = jakarta(size, "ExtraBold")
    pad_x, pad_y = 26, 14
    w, h = int(text_width(f, text) + 2 * pad_x), int(size * 1.2 + 2 * pad_y)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    fill = C["green"] if who == "you" else C["cream"]
    ink = C["cream"] if who == "you" else OUTL
    hl = C["sun"] if who == "you" else C["primary"]
    d.rounded_rectangle((2, 2, w - 2, h - 2), 24, fill=fill + (255,), outline=OUTL + (255,), width=4)
    draw_rich(d, (pad_x, pad_y + 2), text, f, ink, hl)
    return im


def shout(txt, size, col, angle):
    f = anton(int(size))
    tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(f.size * 1.5)), (0, 0, 0, 0))
    td = BlendDraw(tile, "RGBA")
    for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        td.text((20 + ox, 8 + oy), txt, font=f, fill=C["bg"] + (255,))
    td.text((20, 8), txt, font=f, fill=col + (255,))
    return tile.rotate(angle, expand=True, resample=Image.BICUBIC)


def pop(im, q, k0=0.6, over=2.2):
    k = k0 + (1 - k0) * ease_out_back(clamp(q / 0.22), over)
    return im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.BICUBIC)


def make_music():
    sy = Synth(25)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    t, k = 0.0, 0   # beachy ukulele-ish strum from the start
    chords = [(392.0, 493.88, 587.33), (440.0, 523.25, 659.25)]
    while t < T_ANSWER - 0.1:
        for j, f in enumerate(chords[(k // 2) % 2]):
            put(m, sy.pluck(f, 0.25, 0.045, decay=0.99), t + j * 0.012)
        t += 0.25
        k += 1
    for tr in T_RING:   # ring trill (original two-note pattern)
        for q in range(6):
            put(m, sy.bell((1318.5, 1567.98)[q % 2], 0.05, 0.25), tr + q * 0.05)
    put(m, sy.tick(0.1, 2600.0), T_ANSWER)   # pick up
    put(m, sy.tone(330.0, 0.55, 0.06, a=0.08, r=0.2, nh=6, tilt=1.5, detune=(0,), glide=(220.0, 0.1)), T_HELLO)   # yawn
    for q, f in enumerate((587.33, 659.25, 783.99, 987.77)):   # you, cheerful
        put(m, sy.pluck(f, 0.3, 0.08, decay=0.993), T_YOU + q * 0.07)
    put(m, sy.timp(196.0, 0.12), T_AWAKE)
    put(m, sy.tone(880.0, 0.12, 0.08, a=0.005, r=0.08, nh=6, tilt=1.2, detune=(-4, 4)), T_AWAKE + 0.02)
    put(m, sy.whoosh(0.45, 0.07), T_REV - 0.1)
    for j, f in enumerate((783.99, 987.77, 1174.66)):   # punch: a warm ding
        put(m, sy.bell(f, 0.07, 0.9), T_PUNCH + j * 0.03)
    for q, f in enumerate((523.25, 440.0)):   # "...and a hat?" uh-oh
        put(m, sy.tone(f, 0.18, 0.08, a=0.01, r=0.1, nh=12, tilt=1.0, detune=(-3, 3)), T_HAT + q * 0.22)
    prog = [(392.0, 493.88, 587.33), (440.0, 523.25, 659.25), (349.23, 440.0, 523.25), (392.0, 493.88, 587.33)]
    t, k = 5.75, 0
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
    beach = beach_bg()
    here = chip("HERE: 1 PM · 34°C", icon="sun")
    home = chip("HOME: 3:30 AM · −2°C", size=32, icon="snow")
    calling = chip("CALLING HOME…", size=34)
    b_hello = bubble("…HELLO??", "them")
    b_you = bubble("MERRY CHRISTMAS! IT'S *34°* HERE!", "you", size=36)
    b_hat = bubble("…AND A *HAT?*", "them")
    for im, x in ((b_you, 940 - b_you.width), (here, 80)):
        assert 80 <= x and x + im.width <= 940, im.size

    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        top = lerp(R_TOP_A, R_TOP_B, e)
        awake = smooth((t - T_AWAKE) / 0.3) if t >= T_AWAKE else 0.0
        strip = Image.new("RGBA", (W * SS, BH * SS), (0, 0, 0, 0))
        p = P(strip)
        bob = 4 * math.sin(t * 2.2)   # hand-held
        fingers(p)
        draw_phone(p, t, awake, t - T_HAT)
        hand(p)
        lay = strip.resize((W, BH), Image.LANCZOS)
        scene = beach.copy()
        scene.alpha_composite(lay, (0, int(OY + bob)))
        if t < T_ANSWER:
            comp(scene, calling, 580 - calling.width / 2, 1250 + bob)
        else:
            comp(scene, home, 336, 870 + bob)
        hz = 1 - clamp((t - (T_REV - 0.2)) / 0.2)
        if hz > 0:
            comp(scene, faded(here, hz), 80, 690)
        for k_, tr in enumerate(T_RING):   # RING… RING… written
            if tr <= t < T_ANSWER + 0.15:
                q = t - tr
                sh = shout("RING…", 76 * (1 + 0.25 * math.exp(-q * 9)), C["sun"], 6 if k_ == 0 else -5)
                a = 1 - clamp((t - T_ANSWER) / 0.15)
                comp(scene, faded(sh, a), (560, 760)[k_] - sh.width / 2 + 60, (770, 740)[k_])
        if T_HELLO <= t < T_AWAKE + 0.2:
            q = t - T_HELLO
            im = pop(b_hello, q)
            comp(scene, faded(im, 1 - clamp((t - T_AWAKE) / 0.2)), 600 + (b_hello.width - im.width) / 2, 1030 + bob)
        if T_YOU <= t < T_REV:
            q = t - T_YOU
            im = pop(b_you, q)
            comp(scene, faded(im, 1 - clamp((t - (T_REV - 0.2)) / 0.2)), 940 - im.width, 780 + (b_you.height - im.height) / 2)
        if t >= T_HAT:
            q = t - T_HAT
            im = pop(b_hat, q)
            comp(scene, im, 620 + (b_hat.width - im.width) / 2, 960 + bob)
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
    times = [0.03, 0.4, 0.9, 1.25, 1.4, 1.7, 2.1, 2.5, 2.9, 3.3, 3.7, 4.1, 4.5, 5.0, 5.4, 6.3, 7.4, 8.5]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"ring": list(T_RING), "answer": T_ANSWER, "hello": T_HELLO, "you": T_YOU, "mum_awake": T_AWAKE,
                       "reveal": [T_REV, T_REV + REV_D], "punch": T_PUNCH, "and_a_hat": T_HAT, "cta": T_CTA,
                       "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
