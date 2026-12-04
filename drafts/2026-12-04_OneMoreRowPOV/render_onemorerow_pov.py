"""Eazy88 POV clip — "The supervisor says 'just one more row.'" From 3 pm to night, row after row.
Punch: "It's been 'one more row' since 3 PM." Call to action = a question for the comments (test vs "send this").

Format: POV humour, no voiceover, ~8.5 s. Farm drawn in code (2x supersampled), brand tokens, procedural sound.
Usage (from the repository root):
  python3 -I drafts/2026-12-04_OneMoreRowPOV/render_onemorerow_pov.py <out_dir>
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "templates", "tools"))
from pov_kit import (C, FPS, H, SR, TOK, W, BlendDraw, Encoder, Synth, anton, audio_report, band_mask, clamp, comp,  # noqa: E402
                     contact_sheet, draw_rich, ease_out_back, faded, finish, fit_font, jakarta, lerp, make_background,
                     make_signature, make_static, match_loudness, probe, smooth, text_block, text_width)
from van_kit import col_mix  # noqa: E402

BASE = "Eazy88_TikTok_OneMoreRowPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: THE SUPERVISOR", "SAYS *'JUST ONE*", "*MORE ROW.'*"]
PUNCH = ["'ONE MORE ROW'", "*SINCE 3 PM.*"]
CTA = ["YOUR LONGEST *'ONE MORE ROW'*?", "TELL US IN THE *COMMENTS*"]

# (time the boss says it, bubble text, clock after the next row, row number after it)
STEPS = [(0.3, "JUST ONE MORE ROW!", "4:10 PM", 2),
         (1.25, "ONE MORE ROW!", "5:15 PM", 3),
         (2.0, "ONE MORE, MATE!", "6:20 PM", 4),
         (2.6, "LAST ONE, PROMISE!", "7:30 PM", 5),
         (3.1, "ONE MORE ROW!", "8:45 PM", 6)]
SLIDE_DELAY, SLIDE_D = 0.35, 0.3
T_REV, REV_D = 3.95, 0.5
T_PUNCH = 4.2
T_CTA = 5.5
T_SIG = 6.1
DUR = 8.4
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380

SS, OY, BH = 2, 600, 800
HORIZON = 1112
OUTL = TOK["n800"]
HAT = TOK["primary_dark"]
MOUST = col_mix(TOK["n800"], TOK["primary_dark"], 0.35)
YOU_X, YOU_K, YOU_DY = 300, 1.45, -70
BOSS_K, BOSS_ANCHOR, BOSS_DY = 1.2, (800, 1380), -20
ROW_W = 900                                   # world px scrolled for each new row
BUB_R, BUB_BOTTOM = 940, 885
TAIL_TIP = (742, 935)


class P:
    """Draw on the 2x strip with screen coordinates, optionally scaled by `k` around `anchor`."""

    def __init__(self, im, k=1.0, anchor=(0, 0), dy=0):
        self.d = ImageDraw.Draw(im, "RGBA")
        self.k, (self.ax, self.ay), self.dy = k, anchor, dy

    def tx(self, x, y):
        return ((self.ax + (x - self.ax) * self.k) * SS, (self.ay + (y - self.ay) * self.k + self.dy - OY) * SS)

    def b(self, box):
        return self.tx(box[0], box[1]) + self.tx(box[2], box[3])

    def pts(self, pts):
        return [self.tx(x, y) for x, y in pts]

    def w(self, v):
        return max(1, int(v * SS * self.k))

    def ell(self, box, fill, ow=0, oc=OUTL):
        self.d.ellipse(self.b(box), fill=fill, outline=oc if ow else None, width=self.w(ow) if ow else 0)

    def rr(self, box, r, fill, ow=0, oc=OUTL):
        self.d.rounded_rectangle(self.b(box), self.w(r), fill=fill, outline=oc if ow else None,
                                 width=self.w(ow) if ow else 0)

    def rect(self, box, fill):
        self.d.rectangle(self.b(box), fill=fill)

    def poly(self, pts, fill):
        self.d.polygon(self.pts(pts), fill=fill)

    def chord(self, box, a0, a1, fill, ow=0, oc=OUTL):
        self.d.chord(self.b(box), a0, a1, fill=fill, outline=oc if ow else None, width=self.w(ow) if ow else 0)

    def line(self, pts, fill, w):
        self.d.line(self.pts(pts), fill=fill, width=self.w(w), joint="curve")
        for x, y in (pts[0], pts[-1]):
            r = w / 2
            self.ell((x - r, y - r, x + r, y + r), fill)

    def limb(self, pts, fill, w, ow=4):
        self.line(pts, OUTL, w + 2 * ow)
        self.line(pts, fill, w)


def step_index(t):
    """Number of rows finished (0..len(STEPS)) at time t."""
    return sum(1 for ts, *_ in STEPS if t >= ts + SLIDE_DELAY + SLIDE_D)


def scroll(t):
    return ROW_W * sum(smooth((t - ts - SLIDE_DELAY) / SLIDE_D) for ts, *_ in STEPS)


def phase(t):
    """0 = mid-afternoon, 1 = night; follows the rows."""
    return clamp(scroll(t) / (ROW_W * len(STEPS)))


def sky_cols(p):
    keys = [(0.0, C["orange"], C["sun"]), (0.45, C["primary"], C["sunset"]), (0.75, TOK["primary_dark"], C["primary"]),
            (1.0, C["bg"], TOK["n800"])]
    for (p0, a0, b0), (p1, a1, b1) in zip(keys, keys[1:]):
        if p <= p1:
            e = (p - p0) / (p1 - p0)
            return col_mix(a0, a1, e), col_mix(b0, b1, e)
    return keys[-1][1], keys[-1][2]


def draw_world(t):
    p = phase(t)
    top, hor = sky_cols(p)
    hb = BH * SS
    ys = OY + np.arange(hb) / SS
    g0 = np.array(col_mix(col_mix(C["sunset"], TOK["primary_dark"], 0.35), TOK["n800"], 0.7 * p))
    g1 = np.array(col_mix(col_mix(C["sunset"], TOK["primary_dark"], 0.7), C["bg"], 0.7 * p))
    se = np.clip((ys - OY) / (HORIZON - OY), 0, 1)[:, None]
    ge = np.clip((ys - HORIZON) / (OY + BH - HORIZON), 0, 1)[:, None]
    col = np.where((ys < HORIZON)[:, None], (1 - se) * np.array(top) + se * np.array(hor), (1 - ge) * g0 + ge * g1)
    im = Image.fromarray(col[:, None, :].astype(np.uint8), "RGB").resize((W * SS, hb), Image.NEAREST)
    pp = P(im)
    if p < 0.8:   # the sun goes down behind the trees
        sy = lerp(760, 1150, smooth(p / 0.8))
        r = 58
        sc = col_mix(C["cream"], C["sunset"], p)
        pp.ell((180 - r * 1.5, sy - r * 1.5, 180 + r * 1.5, sy + r * 1.5), sc + (60,))
        pp.ell((180 - r, sy - r, 180 + r, sy + r), sc + (255,))
    if p > 0.7:   # moon and stars
        a = int(255 * smooth((p - 0.7) / 0.3))
        rng = np.random.default_rng(5)
        for _ in range(40):
            x, y, r = rng.uniform(0, W), rng.uniform(OY + 80, HORIZON - 60), rng.uniform(1.5, 3.2)
            pp.ell((x - r, y - r, x + r, y + r), C["cream"] + (a,))
        pp.ell((180, 720, 240, 780), C["cream"] + (a,))
        pp.ell((196, 712, 256, 772), top + (a,))
    sc_x = scroll(t)
    rng = np.random.default_rng(7)
    tree = col_mix(TOK["secondary_dark"], C["bg"], 0.6 * p)
    x = -40 - (sc_x * 0.15) % 60
    while x < W + 40:
        rr = 14 + 16 * rng.random()
        pp.ell((x - rr, HORIZON - rr * 1.1, x + rr, HORIZON + 6), tree)
        x += rr * 1.5
    pp.rect((0, HORIZON - 2, W, HORIZON + 4), tree)
    leaf = col_mix(C["green"], TOK["n800"], 0.6 * p)
    dirt = col_mix(col_mix(TOK["n800"], TOK["primary_dark"], 0.5), C["bg"], 0.5 * p)
    berry = col_mix(C["primary"], TOK["n800"], 0.5 * p)
    for y, s, par in ((1140, 16, 0.35), (1182, 24, 0.6), (1244, 36, 1.0)):
        pp.rect((0, y + s * 0.35, W, y + s * 0.55), dirt)
        off = (sc_x * par) % (s * 1.7)
        x = -s - off
        k = 0
        while x < W + s:
            pp.ell((x - s, y - s, x + s, y + s * 0.6), leaf, 2, col_mix(TOK["secondary_dark"], C["bg"], 0.6 * p))
            if s > 20 and (k % 3 == 0):
                pp.ell((x - s * 0.25, y - s * 0.1, x + s * 0.1, y + s * 0.25), berry)
            x += s * 1.7
            k += 1
    return im


def draw_you(p, t, tired, rows):
    cx = YOU_X
    # bucket of strawberries: the pile grows row after row
    p.rr((cx - 190, 1300, cx - 100, 1372), 10, C["cream"], 4)
    for i in range(min(3 + rows * 2, 14)):
        bx = cx - 178 + (i * 17) % 70
        by = 1294 - 12 * (i // 4)
        p.ell((bx - 11, by - 11, bx + 11, by + 11), C["primary"], 2)
    slump = tired * 34
    p.rr((cx - 58, 1214 + slump, cx + 58, 1372), 40, C["green"], 4)
    rate = lerp(9, 3, tired)
    hand = (cx + 98, 1300 + 14 * math.sin(t * rate) + slump * 0.6)
    p.limb([(cx + 44, 1240 + slump), hand], C["green"], 24)
    p.ell((hand[0] - 14, hand[1] - 14, hand[0] + 14, hand[1] + 14), C["cream"], 3)
    hx, hy = cx, 1170 + slump * 1.1
    p.ell((hx - 46, hy - 46, hx + 46, hy + 46), C["cream"], 4)
    if tired < 0.55:
        for ex in (hx - 14, hx + 18):
            p.ell((ex - 5, hy - 10, ex + 5, hy), OUTL)
    else:   # half-closed eyes
        for ex in (hx - 14, hx + 18):
            p.line([(ex - 7, hy - 4), (ex + 7, hy - 4)], OUTL, 4)
            p.line([(ex - 7, hy - 8), (ex + 7, hy - 8)], C["cream"], 3)
    if tired < 0.25:
        p.chord((hx - 16, hy + 2, hx + 22, hy + 24), 0, 180, OUTL)
    elif tired < 0.6:
        p.line([(hx - 10, hy + 16), (hx + 18, hy + 16)], OUTL, 4)
    else:
        p.ell((hx - 6, hy + 10, hx + 14, hy + 28), OUTL)
    cy = hy - 14
    p.chord((hx - 50, cy - 50, hx + 50, cy + 40), 180, 360, C["primary"], 4)
    p.rr((hx + 22, cy - 10, hx + 76, cy + 2), 6, C["primary"], 3)


def draw_boss(p, t, talking, torch):
    bob = 3 * math.sin(t * 9) if talking else 0
    p.rr((718, 1218 + bob, 882, 1460), 46, C["sun"], 4)
    for y in (1290, 1336):
        p.rect((722, y + bob, 878, y + 12 + bob), C["muted"])
    hx, hy = 652 + 10 * math.sin(t * 6), 1192 + 8 * math.sin(t * 5)   # points at the next row
    p.limb([(738, 1256 + bob), (hx, hy)], C["sun"], 30)
    p.limb([(hx, hy), (hx - 34, hy - 6)], C["cream"], 10, 3)
    p.ell((hx - 19, hy - 19, hx + 19, hy + 19), C["cream"], 3)
    p.ell((746, 1112 + bob, 854, 1220 + bob), C["cream"], 4)
    for ex in (776, 808):
        p.ell((ex - 6, 1148 + bob, ex + 6, 1160 + bob), OUTL)
    mo = 4 + 13 * abs(math.sin(t * 23)) if talking else 3
    p.ell((768, 1190 + bob, 796, 1194 + mo + bob), OUTL)
    p.ell((752, 1172 + bob, 788, 1194 + bob), MOUST)
    p.ell((780, 1172 + bob, 816, 1194 + bob), MOUST)
    p.ell((704, 1098 + bob, 896, 1134 + bob), HAT, 4)
    p.rr((742, 1050 + bob, 858, 1118 + bob), 26, HAT, 4)
    p.rect((745, 1096 + bob, 855, 1108 + bob), OUTL)
    if torch:   # head torch at night
        p.ell((740, 1100 + bob, 760, 1120 + bob), C["sun"])


def torch_beam(scene, t):
    """Head-torch beam from the boss towards the rows (screen coordinates)."""
    a = smooth((phase(t) - 0.78) / 0.15)
    if a <= 0:
        return
    lay = Image.new("RGBA", scene.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay, "RGBA")
    bx, by = BOSS_ANCHOR[0] + (750 - BOSS_ANCHOR[0]) * BOSS_K, BOSS_ANCHOR[1] + (1110 - BOSS_ANCHOR[1]) * BOSS_K + BOSS_DY
    d.polygon([(bx, by - 6), (40, 1170), (40, 1330)], fill=C["sun"] + (int(55 * a),))
    scene.alpha_composite(lay)


def bubble_tile(text, size=54):
    f = jakarta(size * SS, "ExtraBold")
    pad_x, pad_y = 30, 18
    tw = text_width(f, text) / SS
    w, h = int(tw + 2 * pad_x), int(size * 1.25 + 2 * pad_y)
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((2 * SS, 2 * SS, (w - 2) * SS, (h - 2) * SS), 30 * SS, fill=C["cream"] + (255,),
                        outline=OUTL + (255,), width=5 * SS)
    draw_rich(d, (pad_x * SS, pad_y * SS), text, f, OUTL, C["primary"])
    return im.resize((w, h), Image.LANCZOS)


def chip(text, colour):
    f = jakarta(34, "ExtraBold")
    w = int(f.getlength(text) + 44)
    im = Image.new("RGBA", (w, 62), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 61), 31, fill=TOK["n800"] + (235,))
    d.text((22, 11), text, font=f, fill=colour + (255,))
    return im


def make_cta_comment(lines, y_icon, size=52, x=80, max_w=860):
    """Like pov_kit.make_cta, with a speech-bubble icon (the call to action is a question for the comments)."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    cx, cy, r = x + 36, y_icon, 36
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=C["orange"] + (255,))
    d.rounded_rectangle((cx - 20, cy - 15, cx + 20, cy + 11), 8, fill=C["bg"] + (255,))
    d.polygon([(cx - 10, cy + 9), (cx - 14, cy + 20), (cx + 1, cy + 10)], fill=C["bg"] + (255,))
    f = fit_font(lines, size, max_w)
    y = y_icon + 56
    for ln in lines:
        assert x + text_width(f, ln, 1) <= 941, f"CTA leaves the safe area: {ln}"
        draw_rich(d, (x, y), ln, f, C["cream"], C["orange"], tracking=1)
        y += int(f.size * 1.12)
    return im, y


def make_music():
    sy = Synth(63)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    rng = np.random.default_rng(3)

    def mumble(t0, t1, base, rate, amp=0.16):
        t = t0
        while t < t1:
            d = rng.uniform(0.06, 0.1)
            f = base * rng.uniform(0.85, 1.25)
            put(m, sy.tone(f, d, amp, a=0.008, r=0.04, nh=16, tilt=0.9, detune=(-3, 3), wah=(320, 1500),
                           glide=(f * rng.uniform(0.8, 1.15), 0.02)), t)
            t += 1 / rate * rng.uniform(0.85, 1.15)

    # easy-going pluck groove that slows down as the evening drags on
    bass = [196.0, 196.0, 261.63, 196.0, 293.66, 196.0, 261.63, 246.94]
    t, k = 0.0, 0
    while t < T_REV:
        p = phase(t)
        if k % 2 == 0:
            put(m, sy.pluck(bass[(k // 2) % 8], 0.3, 0.12, decay=0.99), t)
        else:
            for j, f in enumerate((392.0, 493.88, 587.33)):
                put(m, sy.pluck(f, 0.2, lerp(0.05, 0.03, p), decay=0.985), t + j * 0.008)
        t += lerp(0.25, 0.34, p)
        k += 1
    for i, (ts, text, *_rest) in enumerate(STEPS):
        mumble(ts, ts + 0.32 + 0.02 * len(text) / 4, 260.0 - 6 * i, 10.0)
        put(m, sy.tick(0.12, 2400.0), ts)                                   # bubble pop
        put(m, sy.whoosh(0.3, 0.1, peak=0.5), ts + SLIDE_DELAY)             # next row
        put(m, sy.bell(1046.5 + 60 * i, 0.07, 0.5), ts + SLIDE_DELAY + SLIDE_D)
        if i >= 2:   # your sigh
            put(m, sy.tone(392.0, 0.35, 0.08, a=0.05, r=0.15, nh=4, tilt=1.6, detune=(0,), glide=(262.0, 0.0)),
                ts + SLIDE_DELAY + SLIDE_D + 0.05)
    for tc in np.arange(2.9, DUR - 0.4, 0.55):   # crickets once it's dark
        for j in range(3):
            nb = int(0.022 * SR)
            q = np.arange(nb) / SR
            put(m, 0.045 * np.sin(2 * np.pi * 4600 * q) * np.sin(np.pi * q / 0.022), tc + j * 0.034)
    put(m, sy.scratch(0.3), T_REV)
    prog = [(392.0, 493.88, 587.33), (440.0, 523.25, 659.25), (349.23, 440.0, 523.25), (392.0, 493.88, 587.33)]
    t, k = T_PUNCH + 0.4, 0
    while t < DUR - 0.25:
        for j, f in enumerate(prog[(k // 2) % 4]):
            put(m, sy.pluck(f, 0.45, 0.09, decay=0.993), t + j * 0.012)
        t += 0.45
        k += 1
    for f in (783.99, 987.77, 1174.66):
        put(m, sy.bell(f, 0.06), DUR - 0.85)
    return sy.master(m, reverb=0.18, fade=0.3, sub=0.4)


def main():
    os.makedirs(OUT, exist_ok=True)
    tmp = os.path.join(OUT, "_tmp")
    os.makedirs(tmp, exist_ok=True)
    bg = make_background().convert("RGBA")
    static = make_static(HEADER, LABEL)
    title_im, title_bottom, title_size = text_block(TITLE, 102, 860, 80, 318)
    punch_im, punch_bottom, punch_size = text_block(PUNCH, 120, 860, 80, 318)
    cta_im, cta_bottom = make_cta_comment(CTA, punch_bottom + 46)
    sig_im, _ = make_signature(1296)
    assert title_bottom <= R_TOP_A and cta_bottom <= R_TOP_B, (title_bottom, cta_bottom)
    bubbles = [bubble_tile(s[1]) for s in STEPS]
    assert all(BUB_R - b.width >= 80 for b in bubbles), [b.width for b in bubbles]

    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        top = lerp(R_TOP_A, R_TOP_B, e)
        rows = step_index(t)
        p = phase(t)
        strip = draw_world(t)
        draw_you(P(strip, YOU_K, (YOU_X, 1372), YOU_DY), t, clamp(p * 1.15), rows)
        cur = max([i for i, s in enumerate(STEPS) if t >= s[0]], default=-1)
        talking = cur >= 0 and t < STEPS[cur][0] + 0.45
        draw_boss(P(strip, BOSS_K, BOSS_ANCHOR, BOSS_DY), t, talking, p > 0.75)
        scene = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        scene.paste(strip.resize((W, BH), Image.LANCZOS), (0, OY))
        torch_beam(scene, t)
        # the boss's bubble: one at a time, pops in, fades when the row slides
        if cur >= 0 and t < T_REV:
            ts = STEPS[cur][0]
            a = 1 - clamp((t - ts - SLIDE_DELAY - SLIDE_D) / 0.15) if cur < len(STEPS) - 1 or t < ts + 0.9 else 0.0
            a = min(a, 1 - clamp((t - T_REV + 0.2) / 0.2))
            if a > 0:
                b = bubbles[cur]
                s = 0.6 + 0.4 * ease_out_back(clamp((t - ts) / 0.22))
                bt = b.resize((max(1, int(b.width * s)), max(1, int(b.height * s))), Image.BICUBIC)
                lay = Image.new("RGBA", scene.size, (0, 0, 0, 0))
                dl = ImageDraw.Draw(lay, "RGBA")
                dl.polygon([(BUB_R - 220, BUB_BOTTOM - 10), (BUB_R - 160, BUB_BOTTOM - 10), TAIL_TIP],
                           fill=C["cream"] + (255,), outline=OUTL + (255,), width=5)
                comp(lay, bt, BUB_R - bt.width, BUB_BOTTOM - bt.height)
                scene.alpha_composite(faded(lay, a))
        # counters: row number and clock
        clock = "3:00 PM" if rows == 0 else STEPS[rows - 1][2]
        row_lab = f"ROW {rows + 1}"
        c1 = chip(row_lab, C["sun"])
        c2 = chip(clock, C["cream"] if p < 0.75 else C["sun"])
        comp(scene, c1, 80, top + 40)
        comp(scene, c2, 80 + c1.width + 14, top + 40)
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
    times = [0.03, 0.4, 0.75, 1.0, 1.4, 1.75, 2.1, 2.4, 2.7, 3.0, 3.3, 3.7, 4.1, 4.6, 5.2, 6.0, 7.2, 8.1]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"bubbles": [s[0] for s in STEPS], "reveal": [T_REV, T_REV + REV_D], "punch": T_PUNCH,
                       "cta": T_CTA, "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
