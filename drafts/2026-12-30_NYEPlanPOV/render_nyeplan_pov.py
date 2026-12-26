"""Eazy88 POV clip (group chat) — "The group chat planning New Year's Eve."
A drawn group chat ("NYE CREW · 4"): fireworks! / the good spots fill up by 10 am / I'm asleep till 11 /
rooftop party? / sold out. / you: watch it on my phone? / typing… Punch: "Dec 30, 11 pm: still no plan."
Then a system line: "MAX LEFT THE GROUP". CTA: "Send this to your group chat."

Format: POV humour, no voiceover, ~8.6 s. Drawn in code (simple bubbles, not an app screen), brand tokens,
procedural sound. Everything that matters is written on screen. Names and messages are fiction. No product claim.
Usage (from the repository root):
  python3 -I drafts/2026-12-30_NYEPlanPOV/render_nyeplan_pov.py <out_dir>
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "templates", "tools"))
from pov_kit import (C, FPS, H, SR, TOK, W, BlendDraw, Encoder, Synth, anton, audio_report, band_mask, clamp,  # noqa: E402
                     comp, contact_sheet, ease_out_back, faded, finish, jakarta, lerp, make_background, make_cta,
                     make_signature, make_static, match_loudness, probe, smooth, text_block)
from render_reel import draw_rich, text_width  # noqa: E402

BASE = "Eazy88_TikTok_NYEPlanPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER LIFE"
LABEL = "Illustration"
TITLE = ["POV: THE GROUP CHAT", "PLANNING", "*NEW YEAR'S EVE.*"]
PUNCH = ["DEC 30, 11 PM:", "*STILL NO PLAN.*"]
CTA = ["SEND THIS TO", "*YOUR GROUP CHAT*"]

SS = 2
Y0 = 676
R_TOP_A, R_TOP_B, R_BOT = 660, 812, 1380
NAME_COL = {"TOM": C["primary"], "LÉA": TOK["secondary_dark"], "MAX": TOK["primary_dark"]}
MSGS = [   # (time it lands, who, lines)
    (0.35, "TOM", ["NYE PLANS?? *FIREWORKS!*"]),
    (0.95, "LÉA", ["THE GOOD SPOTS FILL UP", "*BY 10 AM.*"]),
    (1.6, "MAX", ["10 AM?? I'M ASLEEP *TILL 11.*"]),
    (2.2, "TOM", ["OK… ROOFTOP PARTY?"]),
    (2.7, "LÉA", ["*SOLD OUT.*"]),
    (3.2, "you", ["…WATCH IT ON MY PHONE?"]),
]
T_TYPING = 3.55
T_REV, REV_D = 4.0, 0.45
T_PUNCH = 4.35
T_LEFT = 5.0
T_CTA = 5.9
T_SIG = 6.5
DUR = 8.6
OUTL = TOK["n800"]


def header_card():
    """Group header: three little avatars + 'NYE CREW · 4'."""
    w, h = 860, 104
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    S = lambda *v: tuple(int(round(x * SS)) for x in v)  # noqa: E731
    d.rounded_rectangle(S(2, 2, w - 2, h - 2), 26 * SS, fill=C["surface"] + (255,), outline=C["line2"] + (255,), width=3 * SS)
    for k, col in enumerate((C["primary"], TOK["secondary_dark"], TOK["primary_dark"])):
        cx = 58 + k * 40
        d.ellipse(S(cx - 30, 22, cx + 30, 82), fill=col + (255,), outline=C["surface"] + (255,), width=4 * SS)
        d.ellipse(S(cx - 10, 32, cx + 10, 52), fill=C["cream"] + (255,))
        d.chord(S(cx - 20, 52, cx + 20, 92), 180, 360, fill=C["cream"] + (255,))
    d.text(S(180, 18), "NYE CREW", font=anton(48 * SS), fill=C["cream"] + (255,))
    d.text(S(186 + anton(48).getlength("NYE CREW"), 34), "· 4 MEMBERS", font=jakarta(28 * SS, "Bold"), fill=C["muted"] + (255,))
    return im.resize((w, h), Image.LANCZOS)


def bubble(lines, who, size=44):
    f = jakarta(size * SS, "ExtraBold")
    fn = jakarta(28 * SS, "ExtraBold")
    pad_x, pad_y, lh = 26, 16, int(size * 1.18)
    name_h = 0 if who == "you" else 36
    tw = max(text_width(f, ln) for ln in lines) / SS
    w, h = int(tw + 2 * pad_x), int(len(lines) * lh + 2 * pad_y + 4 + name_h)
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    fill = C["green"] if who == "you" else C["cream"]
    ink = C["cream"] if who == "you" else OUTL
    hl = C["sun"] if who == "you" else C["primary"]
    d.rounded_rectangle((2 * SS, 2 * SS, (w - 2) * SS, (h - 2) * SS), 24 * SS, fill=fill + (255,), outline=OUTL + (255,), width=4 * SS)
    y = pad_y
    if who != "you":
        d.text((pad_x * SS, (y - 2) * SS), who, font=fn, fill=NAME_COL[who] + (255,))
        y += name_h
    for ln in lines:
        draw_rich(d, (pad_x * SS, (y + 2) * SS), ln, f, ink, hl)
        y += lh
    return im.resize((w, h), Image.LANCZOS)


def typing_bubble(t):
    w, h = 150, 74
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((2, 2, w - 2, h - 2), 26, fill=C["cream"] + (255,), outline=OUTL + (255,), width=4)
    for k in range(3):
        a = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 9 - k * 1.1))
        d.ellipse((34 + k * 32, 26, 56 + k * 32, 48), fill=TOK["n600"] + (int(255 * a),))
    return im


def system_pill(txt):
    f = jakarta(36, "ExtraBold")
    w = int(f.getlength(txt) + 64)
    im = Image.new("RGBA", (w, 68), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w - 1, 67), 34, fill=TOK["n800"] + (245,), outline=C["sun"] + (255,), width=3)
    d.text((32, 11), txt, font=f, fill=C["cream"] + (255,))
    return im


def shout(txt, size, col, angle):
    f = anton(int(size))
    tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(f.size * 1.5)), (0, 0, 0, 0))
    td = BlendDraw(tile, "RGBA")
    for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        td.text((20 + ox, 8 + oy), txt, font=f, fill=C["bg"] + (255,))
    td.text((20, 8), txt, font=f, fill=col + (255,))
    return tile.rotate(angle, expand=True, resample=Image.BICUBIC)


def make_music():
    sy = Synth(30)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    beat, t, k = 0.25, 0.0, 0
    mel = [659.25, 783.99, 880.0, 783.99, 659.25, 587.33, 659.25, 523.25]
    while t < T_REV - 0.05:
        put(m, sy.pluck(mel[k % 8], 0.22, 0.07, decay=0.99), t)
        if k % 2 == 0:
            for j, f in enumerate((329.63, 392.0, 493.88)):
                put(m, sy.pluck(f, 0.3, 0.04, decay=0.99), t + j * 0.01)
        put(m, sy.tick(0.03, 6500.0), t)
        t += beat
        k += 1
    for tb, who, _ in MSGS:   # message pops
        put(m, sy.bell(1318.5 if who == "you" else 987.77, 0.07, 0.4), tb)
    for j in range(5):
        put(m, sy.tick(0.04, 3400.0), T_TYPING + 0.05 + j * 0.08)
    put(m, sy.whoosh(0.45, 0.07), T_REV - 0.1)
    for i, f in enumerate((392.0, 369.99, 349.23, 329.63)):   # deflated
        put(m, sy.tone(f, 0.22 if i < 3 else 0.55, 0.11, a=0.02, r=0.12, nh=18, tilt=0.85, detune=(-3, 3), wah=(380, 1300),
                       glide=(f * 0.95, 0.05)), T_PUNCH + 0.05 + i * 0.25)
    put(m, sy.tone(587.33, 0.3, 0.08, a=0.005, r=0.12, nh=8, tilt=1.2, detune=(0,), glide=(293.66, 0.25)), T_LEFT)   # someone left
    prog = [(392.0, 493.88, 587.33), (440.0, 523.25, 659.25), (349.23, 440.0, 523.25), (392.0, 493.88, 587.33)]
    t, k = 5.75, 0
    while t < DUR - 0.25:
        for j, f in enumerate(prog[(k // 2) % 4]):
            put(m, sy.pluck(f, 0.3, 0.07, decay=0.99), t + j * 0.01)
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
    cta_im, cta_bottom = make_cta(CTA, punch_bottom + 46)
    sig_im, _ = make_signature(1296)
    assert title_bottom <= R_TOP_A and cta_bottom <= R_TOP_B, (title_bottom, cta_bottom)

    head = header_card()
    items = [("head", head, 80, 0, -1.0)]
    y = head.height + 18
    for tb, who, lines in MSGS:
        b = bubble(lines, who)
        x = 940 - b.width if who == "you" else 80
        items.append((who, b, x, y, tb))
        y += b.height + 16
    y_typing = y
    for kind, b, x, yy, tb in items:
        assert x >= 80 and x + b.width <= 940, (kind, x, b.width)
    left = system_pill("MAX LEFT THE GROUP")

    scroll, vel = 0.0, 0.0
    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        top = lerp(R_TOP_A, R_TOP_B, e)
        target_line = lerp(1350, 1250, e)
        need = 0.0
        for kind, b, x, yy, tb in items:
            if t >= tb:
                need = max(need, Y0 + yy + b.height - target_line)
        if t >= T_TYPING:
            need = max(need, Y0 + y_typing + 74 - target_line)
        if t >= T_LEFT:
            need = max(need, Y0 + y_typing + 74 + 16 + 68 - target_line)
        for _ in range(4):
            vel += (14.0 ** 2 * (need - scroll) - 2 * 14.0 * vel) / (FPS * 4)
            scroll += vel / (FPS * 4)
        oy = Y0 - scroll

        scene = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for kind, b, x, yy, tb in items:
            if t < tb or oy + yy + b.height < top:
                continue
            vis = clamp((oy + yy - top + 30) / 50)   # fades out as it scrolls under the band edge
            if vis <= 0:
                continue
            k = 0.55 + 0.45 * ease_out_back(clamp((t - tb) / 0.22)) if tb >= 0 else 1.0
            im = b if k == 1.0 else b.resize((max(1, int(b.width * k)), max(1, int(b.height * k))), Image.BICUBIC)
            ax = x + (b.width - im.width) * (1.0 if kind == "you" else 0.0)
            comp(scene, faded(im, vis * (clamp((t - tb) / 0.1) if tb >= 0 else 1.0)), ax, oy + yy + (b.height - im.height) / 2)
        if t >= T_TYPING:   # someone is typing… forever
            comp(scene, faded(typing_bubble(t), clamp((t - T_TYPING) / 0.1)), 80, oy + y_typing)
        if t >= T_LEFT:
            q = t - T_LEFT
            k = 0.6 + 0.4 * ease_out_back(clamp(q / 0.22), 2.0)
            lp = left.resize((int(left.width * k), int(left.height * k)), Image.BICUBIC)
            comp(scene, faded(lp, clamp(q / 0.08)), 540 - lp.width / 2, oy + y_typing + 74 + 16 + (left.height - lp.height) / 2)
        if 0.35 <= t < 0.95:   # first action, written: the group wakes up
            q = t - 0.35
            sh = shout("BZZT BZZT", 64 * (1 + 0.25 * math.exp(-q * 9)), C["sun"], -5)
            comp(scene, faded(sh, 1 - clamp((q - 0.45) / 0.15)), 940 - sh.width, oy + 8)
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
    times = [0.03, 0.4, 0.7, 1.1, 1.7, 2.3, 2.8, 3.3, 3.7, 3.95, 4.3, 4.7, 5.1, 5.5, 6.2, 7.0, 8.0, 8.5]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "title_px": title_size, "punch_px": punch_size,
          "loudness_fix_db": loud_fix_db, "title_bottom": title_bottom, "punch_bottom": punch_bottom,
          "cta_bottom": cta_bottom,
          "timeline": {"messages": [m[0] for m in MSGS], "typing": T_TYPING, "reveal": [T_REV, T_REV + REV_D],
                       "punch": T_PUNCH, "left_group": T_LEFT, "cta": T_CTA, "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
