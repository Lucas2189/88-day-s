"""Eazy88 POV clip (farm, no van) — "4:30 am alarm for the farm shift."
You get ready (hi-vis, steel caps, sunscreen, water: checklist pops), then the farm group chat buzzes:
"No picking today. Rain." Punch: "You, in full hi-vis, at 4:52 am." It starts raining on you.

Format: POV humour, no voiceover, ~8.6 s. Farm scene drawn in code (2x supersampled; painter and bubbles from
drafts/2026-12-12_BringAPlatePOV), brand tokens, procedural sound. Sounds are also written on screen
("BEEP BEEP!", "BZZT", "SIGH."), so it works with the sound off. The message is a plain bubble, not an app screen.
Usage (from the repository root):
  python3 -I drafts/2026-12-14_RainedOffPOV/render_rainedoff_pov.py <out_dir>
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
                     contact_sheet, ease_out_back, faded, finish, jakarta, lerp, make_background, make_cta,
                     make_signature, make_static, match_loudness, probe, smooth, text_block)
from render_reel import draw_rich, text_width  # noqa: E402
from van_kit import col_mix  # noqa: E402

BASE = "Eazy88_TikTok_RainedOffPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: 4:30 AM ALARM", "FOR THE *FARM SHIFT.*"]
PUNCH = ["YOU, IN FULL HI-VIS,", "*AT 4:52 AM.*"]
CTA = ["SEND THIS TO", "YOUR *FARM CREW*"]

T_BEEP = 0.3
CHECKS = [(0.75, "HI-VIS"), (1.15, "STEEL CAPS"), (1.55, "SUNSCREEN"), (1.95, "3 L OF WATER")]
T_BUZZ = 2.4
MSG = ["*NO PICKING TODAY.*", "RAIN. SEE YOU TOMORROW."]
T_REV, REV_D = 4.1, 0.5           # the rain starts
T_PUNCH = 4.35
T_SIGH = 5.2
T_CTA = 6.1
T_SIG = 6.7
DUR = 8.6
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380
CLOCK = [(0.0, "4:30"), (0.75, "4:34"), (1.15, "4:39"), (1.55, "4:44"), (1.95, "4:48"), (T_BUZZ, "4:52")]

SS, OY, BH = 2, 600, 800          # the scene strip (y 600..1400) is drawn at 2x, then reduced
HORIZON = 1112
OUTL = TOK["n800"]
HAT = TOK["primary_dark"]
YX = 330                          # your head, x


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

    def chord(self, box, a0, a1, fill, ow=0, oc=OUTL):
        self.d.chord(self.b(box), a0, a1, fill=fill, outline=oc if ow else None, width=int(ow * SS))

    def line(self, pts, fill, w):
        self.d.line(self.pts(pts), fill=fill, width=int(w * SS), joint="curve")
        for x, y in (pts[0], pts[-1]):
            r = w / 2
            self.ell((x - r, y - r, x + r, y + r), fill)

    def limb(self, pts, fill, w, ow=4):
        self.line(pts, OUTL, w + 2 * ow)
        self.line(pts, fill, w)


def make_strip_bg(grey):
    """Pre-dawn farm: dark sky with a warm glow at the horizon, vine rows, the farm shed. grey = rain mood."""
    h = BH * SS
    ys = OY + np.arange(h) / SS
    sky_e = np.clip((ys - OY) / (HORIZON - OY), 0, 1)[:, None] ** 1.6
    gnd_e = np.clip((ys - HORIZON) / (OY + BH - HORIZON), 0, 1)[:, None]
    top = np.array(col_mix(TOK["n800"], C["bg"], 0.3))
    glow = np.array(col_mix(C["sunset"], TOK["n600"], 0.65 * grey))
    sky = (1 - sky_e) * top + sky_e * glow
    g0 = np.array(col_mix(TOK["primary_dark"], TOK["n800"], 0.45 + 0.2 * grey))
    g1 = np.array(col_mix(TOK["primary_dark"], TOK["n800"], 0.7 + 0.2 * grey))
    gnd = (1 - gnd_e) * g0 + gnd_e * g1
    col = np.where((ys < HORIZON)[:, None], sky, gnd)
    arr = np.repeat(col[:, None, :], W * SS, axis=1).astype(np.uint8)
    im = Image.fromarray(arr, "RGB")
    p = P(im)
    rng = np.random.default_rng(4)
    for _ in range(28 if grey == 0 else 0):   # last stars
        x, y, r = rng.uniform(0, W), rng.uniform(OY + 70, HORIZON - 160), rng.uniform(1.5, 3.2)
        p.ell((x - r, y - r, x + r, y + r), C["cream"] + (200,))
    x = -20
    while x < W + 20:   # tree line
        r = rng.uniform(14, 30)
        p.ell((x - r, HORIZON - r * 1.1, x + r, HORIZON + 6), TOK["n800"])
        x += r * 1.5
    p.rect((0, HORIZON - 2, W, HORIZON + 4), TOK["n800"])
    # the shed on the right, one light on
    p.rect((640, 1010, 900, 1112), col_mix(TOK["n800"], TOK["n600"], 0.4))
    p.poly([(620, 1012), (770, 960), (920, 1012)], TOK["n600"])
    p.rect((700, 1044, 740, 1084), C["sun"] if grey == 0 else col_mix(C["sun"], TOK["n600"], 0.4))
    for y, s in ((1150, 18), (1200, 26), (1270, 40), (1360, 58)):   # vine rows
        p.rect((0, y + s * 0.35, W, y + s * 0.55), TOK["n800"])
        x = -s
        while x < W + s:
            p.ell((x - s, y - s, x + s, y + s * 0.6), col_mix(TOK["secondary_dark"], TOK["n800"], 0.35), 2, TOK["n800"])
            x += s * 1.7
    return im


def draw_you(p, t, phone, droop):
    """You, ready to go: wide-brim hat, hi-vis vest, water bottle; phone up from the buzz; head drops in the rain."""
    x = YX
    hy = 1150 + droop
    p.rr((x - 104, 1214, x - 40, 1352), 20, TOK["secondary_dark"], 4)                 # backpack
    p.rr((x - 70, 1206, x + 70, 1460), 42, C["green"], 4)                             # long sleeves
    p.rr((x - 58, 1214, x + 58, 1460), 30, C["sun"], 4)                               # hi-vis vest
    for y in (1290, 1340):
        p.rect((x - 56, y, x + 56, y + 12), C["muted"])                               # reflective tape
    p.rr((x - 132, 1250, x - 100, 1320), 10, C["cream"], 3)                           # water bottle (on the pack)
    p.rect((x - 128, 1240, x - 104, 1254), C["primary"])
    if phone:   # arm up, phone in front of the face
        p.limb([(x + 50, 1250), (x + 104, 1196)], C["green"], 28)
        p.rr((x + 84, 1124, x + 132, 1206), 8, OUTL, 3)
        p.rr((x + 90, 1132, x + 126, 1196), 4, C["cream"] if droop < 6 else col_mix(C["cream"], TOK["n600"], 0.4))
        p.ell((x + 86, 1186, x + 118, 1214), C["cream"], 3)
    else:       # thumbs up: ready
        p.limb([(x + 50, 1250), (x + 96, 1210)], C["green"], 28)
        p.rr((x + 92, 1166, x + 106, 1196), 7, C["cream"], 3)
        p.ell((x + 82, 1188, x + 116, 1220), C["cream"], 3)
    p.ell((x - 46, hy - 46, x + 46, hy + 46), C["cream"], 4)                          # head
    for ex in (x - 6, x + 20):
        if phone and droop < 6:   # wide eyes reading the message
            p.ell((ex - 8, hy - 14, ex + 8, hy + 2), C["cream"], 3)
            p.ell((ex - 3, hy - 9, ex + 3, hy - 3), OUTL)
        elif droop >= 6:          # tired, half-closed
            p.line([(ex - 7, hy - 4), (ex + 7, hy - 4)], OUTL, 4)
        else:
            p.ell((ex - 5, hy - 11, ex + 5, hy - 1), OUTL)
    if droop >= 6:
        p.chord((x - 4, hy + 18, x + 26, hy + 34), 180, 360, OUTL)                   # frown
    elif phone:
        p.ell((x + 2, hy + 14, x + 18, hy + 30), OUTL)                               # "o"
    else:
        p.chord((x - 6, hy + 6, x + 28, hy + 28), 0, 180, OUTL)                      # grin
    p.ell((x - 92, hy - 40, x + 92, hy - 14), HAT, 4)                                 # hat brim
    p.rr((x - 48, hy - 84, x + 48, hy - 26), 22, HAT, 4)                              # crown
    p.rect((x - 46, hy - 40, x + 46, hy - 30), OUTL)


def chip(text, fill, fg, check=False, size=40):
    f = jakarta(size, "ExtraBold")
    w = int(f.getlength(text) + 48 + (44 if check else 0))
    h = int(size * 1.9)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=fill + (240,))
    x = 24
    if check:
        d.line([(x, h * 0.52), (x + 11, h * 0.68), (x + 30, h * 0.3)], fill=C["green"] + (255,), width=7)
        x += 44
    d.text((x, h / 2 - size * 0.62), text, font=f, fill=fg + (255,))
    return im


def clock_chip(t):
    lab = CLOCK[0][1]
    for tk, v in CLOCK:
        if t >= tk:
            lab = v
    f = anton(56)
    txt = f"{lab} AM"
    w = int(f.getlength(txt) + 48)
    im = Image.new("RGBA", (w, 84), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 83), 24, fill=TOK["n800"] + (240,), outline=C["primary"] + (255,), width=4)
    d.text((24, 4), txt, font=f, fill=C["sun"] + (255,))
    return im


def shout(txt, size, col, angle):
    f = anton(int(size))
    tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(f.size * 1.5)), (0, 0, 0, 0))
    td = BlendDraw(tile, "RGBA")
    for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        td.text((20 + ox, 8 + oy), txt, font=f, fill=C["bg"] + (255,))
    td.text((20, 8), txt, font=f, fill=col + (255,))
    return tile.rotate(angle, expand=True, resample=Image.BICUBIC)


def message_card(size=50):
    """A plain message bubble with a small 'FARM GROUP CHAT' label (an illustration, not an app screen)."""
    f = jakarta(size * SS, "ExtraBold")
    fl = jakarta(28 * SS, "ExtraBold")
    pad_x, pad_y, lh = 30, 18, int(size * 1.25)
    tw = max(max(text_width(f, ln) for ln in MSG) / SS, fl.getlength("FARM GROUP CHAT") / SS)
    w, h = int(tw + 2 * pad_x), int(40 + len(MSG) * lh + 2 * pad_y)
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((2 * SS, 2 * SS, (w - 2) * SS, (h - 2) * SS), 26 * SS, fill=C["cream"] + (255,),
                        outline=OUTL + (255,), width=5 * SS)
    d.text((pad_x * SS, pad_y * SS), "FARM GROUP CHAT", font=fl, fill=C["green"] + (255,))
    y = pad_y + 40
    for ln in MSG:
        draw_rich(d, (pad_x * SS, y * SS), ln, f, OUTL, C["primary"])
        y += lh
    return im.resize((w, h), Image.LANCZOS)


def rain_layer(t, a, rng_seed=3):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if a <= 0:
        return im
    d = ImageDraw.Draw(im, "RGBA")
    rng = np.random.default_rng(rng_seed)
    for _ in range(140):
        x0, y0, sp = rng.uniform(-200, W), rng.uniform(0, 1), rng.uniform(0.9, 1.3)
        y = R_TOP_A + ((y0 + t * 1.6 * sp) % 1.0) * (R_BOT - R_TOP_A + 80) - 40
        x = x0 + (y - R_TOP_A) * 0.25
        d.line([(x, y), (x + 9, y + 36)], fill=C["cream"] + (int(150 * a),), width=3)
    return im


def make_music():
    sy = Synth(14)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    for k in range(4):   # alarm: "BEEP BEEP" x2
        put(m, sy.tone(1318.5, 0.09, 0.12, a=0.004, r=0.02, nh=5, tilt=1.6, detune=(0,)), T_BEEP + k * 0.16 + (k // 2) * 0.12)
    beat, t, k = 0.22, 0.75, 0   # brisk "getting ready" groove
    bass = [220.0, 220.0, 293.66, 220.0, 329.63, 220.0, 293.66, 277.18]
    while t < T_BUZZ - 0.05:
        if k % 2 == 0:
            put(m, sy.pluck(bass[(k // 2) % 8], 0.25, 0.11, decay=0.99), t)
        else:
            for j, f in enumerate((440.0, 554.37, 659.25)):
                put(m, sy.pluck(f, 0.18, 0.05, decay=0.985), t + j * 0.008)
            put(m, sy.tick(0.05, 6000.0), t)
        t += beat
        k += 1
    for i, (tc, _) in enumerate(CHECKS):   # each check: a bright ding
        put(m, sy.bell(1046.5 + 130 * i, 0.08, 0.5), tc)
    for k in range(3):   # phone buzz
        put(m, sy.tone(233.08, 0.12, 0.09, a=0.005, r=0.02, nh=24, tilt=0.6, detune=(-8, 8)), T_BUZZ + k * 0.17)
    put(m, sy.bell(1567.98, 0.06, 0.6), T_BUZZ + 0.35)   # message lands
    for i, f in enumerate((392.0, 369.99, 349.23, 329.63)):   # sad trombone as the rain starts
        put(m, sy.tone(f, 0.26 if i < 3 else 0.7, 0.12, a=0.02, r=0.12, nh=18, tilt=0.85, detune=(-3, 3), wah=(380, 1300),
                       glide=(f * 0.95, 0.05), vib=0.02 if i == 3 else 0.0, vib_rate=5.0, vib_delay=0.2), T_REV + i * 0.28)
    put(m, sy.whoosh(0.5, 0.05), T_SIGH)   # "sigh"
    t = T_REV
    while t < DUR - 0.3:   # rain: soft, high, never boomy
        put(m, sy.whoosh(0.9, 0.035, peak=0.5), t)
        t += 0.45
    prog = [(440.0, 554.37, 659.25), (369.99, 440.0, 554.37), (293.66, 369.99, 440.0), (329.63, 415.3, 493.88)]
    t, k = 5.9, 0
    while t < DUR - 0.25:
        for j, f in enumerate(prog[(k // 2) % 4]):
            put(m, sy.pluck(f, 0.3, 0.07, decay=0.99), t + 0.25 + j * 0.01)
        t += 0.5
        k += 1
    for f in (880.0, 1108.73, 1318.5):
        put(m, sy.bell(f, 0.05), DUR - 0.85)
    return sy.master(m, reverb=0.18, fade=0.3, sub=0.4)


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
    strips = [make_strip_bg(0), make_strip_bg(1)]
    chips = [chip(lab, TOK["n800"], C["cream"], check=True) for _, lab in CHECKS]
    card = message_card()
    sigh = None

    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        top = lerp(R_TOP_A, R_TOP_B, e)
        strip = strips[0].copy() if e <= 0 else Image.blend(strips[0], strips[1], e)
        p = P(strip)
        droop = 14 * smooth((t - T_REV) / 0.6) if t >= T_REV else 0.0
        draw_you(p, t, t >= T_BUZZ, droop)
        scene = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        scene.paste(strip.resize((W, BH), Image.LANCZOS), (0, OY))
        ga = 1 - clamp((t - T_REV) / 0.25)
        if ga > 0:
            cc = clock_chip(t)
            if any(0 <= t - tk < 0.12 for tk, _ in CLOCK[1:]):
                cc = cc.resize((int(cc.width * 1.08), int(cc.height * 1.08)), Image.LANCZOS)
            comp(scene, faded(cc, ga), 80, top + 34)
            if T_BEEP <= t < 1.1:   # alarm
                k = 1 + 0.3 * math.exp(-(t - T_BEEP) * 10)
                sh = shout("BEEP BEEP!", 78 * k, C["sun"], 5 * math.sin(t * 40))
                comp(scene, sh, 80 + cc.width + 20, top + 20)
            fade_checks = 1 - clamp((t - T_BUZZ) / 0.2)
            for i, (tc, _) in enumerate(CHECKS):
                if t >= tc and fade_checks > 0:
                    s = 0.6 + 0.4 * ease_out_back(clamp((t - tc) / 0.22))
                    ch = chips[i]
                    if s != 1:
                        ch = ch.resize((max(1, int(ch.width * s)), max(1, int(ch.height * s))), Image.BICUBIC)
                    comp(scene, faded(ch, ga * fade_checks), 940 - ch.width, top + 140 + i * 92)
            if t >= T_BUZZ:   # phone buzzes, then the message pops
                if t < T_BUZZ + 0.45:
                    sh = shout("BZZT", 70, C["cream"], 8 * math.sin(t * 60))
                    comp(scene, faded(sh, ga), YX + 120, 1080)
                if t >= T_BUZZ + 0.35:
                    s = 0.6 + 0.4 * ease_out_back(clamp((t - T_BUZZ - 0.35) / 0.25))
                    cd = card.resize((max(1, int(card.width * s)), max(1, int(card.height * s))), Image.BICUBIC)
                    comp(scene, faded(cd, ga), 940 - cd.width, top + 150 + (card.height - cd.height) / 2)
        scene.alpha_composite(rain_layer(t, e))
        if t >= T_SIGH:
            sa = clamp((t - T_SIGH) / 0.15)
            sigh = shout("SIGH.", 64 * (1 + 0.2 * math.exp(-(t - T_SIGH) * 8)), C["cream"], -6)
            comp(scene, faded(sigh, sa), YX + 90, 1000)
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
    times = [0.03, 0.4, 0.9, 1.3, 1.7, 2.1, 2.5, 2.9, 3.4, 3.9, 4.3, 4.8, 5.4, 6.2, 7.0, 8.3]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "title_px": title_size, "punch_px": punch_size,
          "loudness_fix_db": loud_fix_db, "title_bottom": title_bottom, "punch_bottom": punch_bottom,
          "cta_bottom": cta_bottom,
          "timeline": {"beep": T_BEEP, "checks": [c[0] for c in CHECKS], "buzz": T_BUZZ, "rain": [T_REV, T_REV + REV_D],
                       "punch": T_PUNCH, "sigh": T_SIGH, "cta": T_CTA, "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
