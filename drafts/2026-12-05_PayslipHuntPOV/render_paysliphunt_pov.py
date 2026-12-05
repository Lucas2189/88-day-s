"""Eazy88 POV clip (88 days) — "You need every payslip from your 88 days." The hunt: email, chats, 9,817 photos,
under the van seat... the last one is in the washing machine. Call to action = a question for the comments.

Format: POV humour, no voiceover, ~8.4 s. Drawn in code (2x supersampled character), brand tokens, procedural
sound. The payslip shown is an illustration marked EXAMPLE, with no real figures.
Usage (from the repository root):
  python3 -I drafts/2026-12-05_PayslipHuntPOV/render_paysliphunt_pov.py <out_dir>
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
from van_kit import col_mix, van_art  # noqa: E402

BASE = "Eazy88_TikTok_PayslipHuntPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: YOU NEED EVERY", "PAYSLIP FROM YOUR", "*88 DAYS.*"]
PUNCH = ["THE LAST ONE WAS IN THE", "*WASHING MACHINE.*"]
CTA = ["WHERE DO YOU KEEP YOUR", "*PAYSLIPS*? TELL US BELOW"]

# (time, icon, place, result, result is good?)
CARDS = [(0.35, "mail", "EMAIL", "2 FOUND", True),
         (0.95, "chat", "CHATS", "1 FOUND", True),
         (1.55, "photo", "9,817 PHOTOS", "1 FOUND · BLURRY", True),
         (2.2, "van", "UNDER THE VAN SEAT", "1 FOUND · COFFEE STAIN", True),
         (2.95, "wash", "WASHING MACHINE", "1 FOUND · SOGGY", False)]
FOUND = [2, 3, 4, 5, 6]
TOTAL = 6
T_REV, REV_D = 3.85, 0.5
T_LINE = 4.05                     # the soggy payslip on the washing line
T_PUNCH = 4.25
T_CTA = 5.5
T_SIG = 6.1
DUR = 8.4
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380

SS, OY, BH = 2, 600, 800
OUTL = TOK["n800"]
YOU_X, YOU_K, YOU_DY = 250, 1.45, -40
CARD_X, CARD_W, CARD_H, CARD_GAP, CARD_Y0 = 440, 500, 96, 14, 790


class P:
    def __init__(self, im, k=1.0, anchor=(0, 0), dy=0):
        self.d = ImageDraw.Draw(im, "RGBA")
        self.k, (self.ax, self.ay), self.dy = k, anchor, dy

    def tx(self, x, y):
        return ((self.ax + (x - self.ax) * self.k) * SS, (self.ay + (y - self.ay) * self.k + self.dy - OY) * SS)

    def b(self, box):
        return self.tx(box[0], box[1]) + self.tx(box[2], box[3])

    def w(self, v):
        return max(1, int(v * SS * self.k))

    def ell(self, box, fill, ow=0, oc=OUTL):
        self.d.ellipse(self.b(box), fill=fill, outline=oc if ow else None, width=self.w(ow) if ow else 0)

    def rr(self, box, r, fill, ow=0, oc=OUTL):
        self.d.rounded_rectangle(self.b(box), self.w(r), fill=fill, outline=oc if ow else None,
                                 width=self.w(ow) if ow else 0)

    def chord(self, box, a0, a1, fill, ow=0, oc=OUTL):
        self.d.chord(self.b(box), a0, a1, fill=fill, outline=oc if ow else None, width=self.w(ow) if ow else 0)

    def line(self, pts, fill, w):
        self.d.line([self.tx(x, y) for x, y in pts], fill=fill, width=self.w(w), joint="curve")
        for x, y in (pts[0], pts[-1]):
            r = w / 2
            self.ell((x - r, y - r, x + r, y + r), fill)

    def limb(self, pts, fill, w, ow=4):
        self.line(pts, OUTL, w + 2 * ow)
        self.line(pts, fill, w)


def n_cards(t):
    return sum(1 for c in CARDS if t >= c[0])


def background():
    """A warm room: wall, a window with the outback, floor. Static."""
    h = BH * SS
    im = Image.new("RGB", (W * SS, h), C["sun"])
    d = ImageDraw.Draw(im)
    ys = np.arange(h)
    grad = np.clip(ys / h, 0, 1)[:, None]
    col = (1 - grad) * np.array(col_mix(C["sun"], C["cream"], 0.35)) + grad * np.array(C["sun"])
    im = Image.fromarray(np.repeat(col[:, None, :], W * SS, axis=1).astype(np.uint8), "RGB")
    p = P(im)
    p.rr((0, 1330, W, 1400), 0, col_mix(TOK["primary_dark"], C["sunset"], 0.4))              # floor
    return im


def draw_you(p, t, nfound):
    cx = YOU_X
    panic = clamp(nfound / 5)
    p.rr((cx - 58, 1214, cx + 58, 1372), 40, C["green"], 4)
    # arm holding the phone up, shaking a little more each time
    sh = 3 * panic * math.sin(t * 40)
    hx, hy = cx + 74 + sh, 1222
    p.limb([(cx + 40, 1250), (hx, hy)], C["green"], 24)
    p.rr((hx - 18, hy - 50, hx + 18, hy + 10), 8, OUTL)
    p.rr((hx - 13, hy - 44, hx + 13, hy + 2), 5, col_mix(C["sun"], C["cream"], 0.6))
    for k in range(4):   # scrolling, from the very first frame
        ly = hy - 40 + ((k * 11 - t * 70) % 44)
        p.line([(hx - 8, ly), (hx + 8 - 6 * (k % 2), ly)], TOK["n600"], 2)
    p.ell((hx - 14, hy - 14, hx + 14, hy + 14), C["cream"], 3)
    hx2, hy2 = cx, 1170
    p.ell((hx2 - 46, hy2 - 46, hx2 + 46, hy2 + 46), C["cream"], 4)
    r = 5 + 4 * panic
    for ex in (hx2 - 2, hx2 + 24):   # eyes on the phone, wider and wider
        if panic > 0.3:
            p.ell((ex - r, hy2 - 8 - r, ex + r, hy2 - 8 + r), C["cream"], 3)
            p.ell((ex + 1, hy2 - 11, ex + 7, hy2 - 5), OUTL)
        else:
            p.ell((ex - 5, hy2 - 13, ex + 5, hy2 - 3), OUTL)
    if panic < 0.5:
        p.line([(hx2 - 6, hy2 + 18), (hx2 + 20, hy2 + 18)], OUTL, 4)
    else:
        p.ell((hx2, hy2 + 10, hx2 + 18, hy2 + 30), OUTL)
    cy = hy2 - 14
    p.chord((hx2 - 50, cy - 50, hx2 + 50, cy + 40), 180, 360, C["primary"], 4)
    p.rr((hx2 + 22, cy - 10, hx2 + 76, cy + 2), 6, C["primary"], 3)
    for k in range(int(panic * 4)):   # sweat drops
        ang = -2.4 + k * 0.6
        ph = (t * 1.4 + k * 0.3) % 1
        x = hx2 + 60 * math.cos(ang)
        y = hy2 + 54 * math.sin(ang) + 40 * ph
        p.ell((x - 7, y - 7, x + 7, y + 7), C["cream"] + (int(255 * (1 - ph)),), 2)


def icon(kind, size=64):
    s = 3
    im = Image.new("RGBA", (size * s, size * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im, "RGBA")
    S = lambda *v: tuple(int(x * s * size / 64) for x in v)  # noqa: E731
    d.rounded_rectangle(S(0, 0, 63, 63), 16 * s, fill=C["orange"] + (255,))
    if kind == "mail":
        d.rounded_rectangle(S(12, 18, 52, 46), 4 * s, fill=C["cream"] + (255,))
        d.line([S(13, 20), S(32, 34), S(51, 20)], fill=OUTL + (255,), width=3 * s)
    elif kind == "chat":
        d.rounded_rectangle(S(12, 14, 52, 40), 8 * s, fill=C["cream"] + (255,))
        d.polygon([S(20, 38), S(16, 50), S(30, 39)], fill=C["cream"] + (255,))
    elif kind == "photo":
        d.rounded_rectangle(S(12, 20, 52, 46), 6 * s, fill=C["cream"] + (255,))
        d.rectangle(S(24, 15, 38, 21), fill=C["cream"] + (255,))
        d.ellipse(S(24, 25, 40, 41), fill=OUTL + (255,))
    elif kind == "van":
        v = van_art(ss=1).resize((44 * s * size // 64, 22 * s * size // 64), Image.LANCZOS)
        im.alpha_composite(v, (10 * s * size // 64, 22 * s * size // 64))
        d.rounded_rectangle(S(0, 0, 63, 63), 16 * s, outline=C["orange"] + (255,), width=1)
    else:   # washing machine
        d.rounded_rectangle(S(14, 10, 50, 54), 5 * s, fill=C["cream"] + (255,))
        d.ellipse(S(20, 22, 44, 46), fill=col_mix(C["muted"], C["green_l"], 0.4) + (255,), outline=OUTL + (255,), width=2 * s)
        d.ellipse(S(18, 13, 22, 17), fill=OUTL + (255,))
    return im.resize((size, size), Image.LANCZOS)


def card(c, pop):
    _, kind, place, result, good = c
    im = Image.new("RGBA", (CARD_W, CARD_H), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, CARD_W - 1, CARD_H - 1), 22, fill=C["cream"] + (255,), outline=OUTL + (255,), width=4)
    im.alpha_composite(icon(kind), (16, (CARD_H - 64) // 2))
    fp, fr = jakarta(34, "ExtraBold"), jakarta(28, "ExtraBold")
    d.text((96, 10), place, font=fp, fill=OUTL + (255,))
    col = TOK["secondary_dark"] if good else C["primary"]
    d.text((96, 52), result, font=fr, fill=col + (255,))
    if pop != 1:
        im = im.resize((max(1, int(CARD_W * pop)), max(1, int(CARD_H * pop))), Image.BICUBIC)
    return im


def counter_chip(n, t_last):
    f = jakarta(34, "ExtraBold")
    lab = f"PAYSLIPS FOUND: {n} / {TOTAL}"
    w = int(f.getlength(lab) + 44)
    im = Image.new("RGBA", (w, 62), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 61), 31, fill=TOK["n800"] + (235,))
    d.text((22, 11), lab, font=f, fill=(C["green_l"] if n == TOTAL else C["sun"]) + (255,))
    return im


def soggy_payslip():
    """Illustration of a generic payslip marked EXAMPLE (no real figures), soaked and pegged on a line."""
    w, h = 240, 300
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    pts = [(10 + 6 * math.sin(y / 18), y) for y in range(10, h - 10, 6)]
    right = [(w - 10 + 6 * math.sin(y / 16 + 1), y) for y in range(h - 10, 10, -6)]
    d.polygon(pts + right, fill=col_mix(C["cream"], C["muted"], 0.35) + (255,))
    d.text((30, 26), "PAYSLIP", font=jakarta(30, "ExtraBold"), fill=OUTL + (255,))
    for k in range(6):
        y = 80 + k * 26
        d.line([(30, y + 3 * math.sin(k)), (w - 40 - 20 * (k % 2), y - 2 * math.sin(k))], fill=TOK["n600"] + (180,), width=5)
    fe = anton(52)
    tile = Image.new("RGBA", (220, 80), (0, 0, 0, 0))
    td = BlendDraw(tile, "RGBA")
    td.rounded_rectangle((4, 4, 216, 76), 10, outline=C["primary"] + (255,), width=5)
    td.text((22, 6), "EXAMPLE", font=fe, fill=C["primary"] + (255,))
    tile = tile.rotate(14, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(tile, (w // 2 - tile.width // 2, 150))
    return im


def make_cta_comment(lines, y_icon, size=52, x=80, max_w=860):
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
    sy = Synth(83)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    rng = np.random.default_rng(8)
    # nervous plucked ostinato, faster with each card
    notes = [329.63, 392.0, 440.0, 392.0, 329.63, 293.66, 329.63, 392.0]
    t, k = 0.1, 0
    while t < T_REV:
        put(m, sy.pluck(notes[k % 8], 0.3, 0.11, decay=0.986), t)
        if k % 2 == 0:
            put(m, sy.tick(0.05, 5200.0), t)
        t += lerp(0.24, 0.15, clamp(t / T_REV))
        k += 1
    for i, (tc, kind, *_rest) in enumerate(CARDS):
        for _ in range(10):   # rummaging: paper and clicks
            put(m, sy.tick(rng.uniform(0.04, 0.09), rng.uniform(2200, 4800)), tc - 0.25 + rng.uniform(0, 0.25))
        if kind == "wash":    # washing machine: slosh, then a sad squelch
            put(m, sy.whoosh(0.6, 0.12, peak=0.5), tc)
            put(m, sy.tone(520.0, 0.25, 0.12, a=0.01, r=0.1, nh=6, tilt=1.2, detune=(0,), glide=(260.0, 0.0), vib=0.05,
                           vib_rate=9, vib_delay=0.0), tc + 0.3)
        else:
            put(m, sy.bell(1046.5 + 130 * i, 0.09, 0.6), tc + 0.05)
    for k, t0 in enumerate((T_LINE, T_LINE + 0.3, T_LINE + 0.55)):   # drips
        put(m, sy.tone(1300.0 - 150 * k, 0.07, 0.14, a=0.003, r=0.06, nh=2, tilt=2.0, detune=(0,), glide=(450.0, 0.0)), t0)
    prog = [(392.0, 493.88, 587.33), (440.0, 523.25, 659.25), (349.23, 440.0, 523.25), (392.0, 493.88, 587.33)]
    t, k = T_PUNCH + 0.5, 0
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
    punch_im, punch_bottom, punch_size = text_block(PUNCH, 110, 860, 80, 318)
    cta_im, cta_bottom = make_cta_comment(CTA, punch_bottom + 46)
    sig_im, _ = make_signature(1296)
    assert title_bottom <= R_TOP_A and cta_bottom <= R_TOP_B, (title_bottom, cta_bottom)
    room = background()
    slip = soggy_payslip()

    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        top = lerp(R_TOP_A, R_TOP_B, e)
        nc = n_cards(t)
        strip = room.copy()
        draw_you(P(strip, YOU_K, (YOU_X, 1372), YOU_DY), t, nc)
        scene = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        scene.paste(strip.resize((W, BH), Image.LANCZOS), (0, OY))
        ca_ = 1 - clamp((t - T_REV) / 0.25)
        if ca_ > 0:   # the search cards, stacked on the right
            for i in range(nc):
                tc = CARDS[i][0]
                pop = 0.7 + 0.3 * ease_out_back(clamp((t - tc) / 0.25))
                im = card(CARDS[i], pop)
                y = CARD_Y0 + i * (CARD_H + CARD_GAP)
                comp(scene, faded(im, ca_), CARD_X + (CARD_W - im.width) / 2, y + (CARD_H - im.height) / 2)
            found = 0 if nc == 0 else FOUND[nc - 1]
            comp(scene, faded(counter_chip(found, 0), ca_), 80, top + 40)
        if t >= T_LINE:   # the last payslip, drying on a washing line
            q = smooth((t - T_LINE) / 0.4)
            ly = 900
            lay = Image.new("RGBA", scene.size, (0, 0, 0, 0))
            dl = ImageDraw.Draw(lay, "RGBA")
            dl.line([(0, ly), (W, ly + 20)], fill=OUTL + (255,), width=4)
            sx = 560
            sw = slip.rotate(3 * math.sin(t * 3), expand=True, resample=Image.BICUBIC)
            comp(lay, sw, sx - sw.width / 2, ly + 6)
            dl = ImageDraw.Draw(lay, "RGBA")
            dl.rounded_rectangle((sx - 60, ly - 14, sx - 44, ly + 26), 4, fill=C["green"] + (255,))
            dl.rounded_rectangle((sx + 44, ly - 10, sx + 60, ly + 30), 4, fill=C["green"] + (255,))
            for k in range(4):   # drips
                ph = (t * 1.3 + k * 0.27) % 1
                dx = sx - 80 + k * 52
                dy = ly + 300 + 140 * ph
                dl.ellipse((dx - 6, dy - 9, dx + 6, dy + 9), fill=C["cream"] + (int(230 * (1 - ph)),))
            scene.alpha_composite(faded(lay, q))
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
    times = [0.03, 0.45, 0.8, 1.1, 1.4, 1.7, 2.0, 2.35, 2.7, 3.1, 3.5, 3.9, 4.3, 4.8, 5.4, 6.2, 7.2, 8.1]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": loud_fix_db, "title_px": title_size,
          "punch_px": punch_size, "title_bottom": title_bottom, "punch_bottom": punch_bottom, "cta_bottom": cta_bottom,
          "timeline": {"cards": [c[0] for c in CARDS], "reveal": [T_REV, T_REV + REV_D], "line": T_LINE,
                       "punch": T_PUNCH, "cta": T_CTA, "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
