"""Eazy88 short tip in POV form (test validated by Lucas on 12 Dec) — "You found the perfect room."
A drawn room listing, then the chat: no inspection, bond first, passport photo; a RED FLAG pops for each.
Punch (the tip, from Scamwatch): "Can't inspect it? Don't pay for it." Then BLOCKED.

Format: short tip as a POV, no voiceover, ~9.4 s, objective: saves (one CTA). Compared with the 31 s tips reel
"Room scams" (exports/2026-12-05_RoomScamsReel/, posted 11 Dec). Source of the advice:
references/official-sources/2026-11-17_piece-rates_and_rental-scams_notes.md (Scamwatch, "Never pay money for a
rental property you cannot inspect."). The chat is a set of plain drawn bubbles, not an app screen; the listing,
the price and the messages are fiction (label "Illustration").
Usage (from the repository root):
  python3 -I drafts/2026-12-22_RoomScamPOV/render_roomscam_pov.py <out_dir>
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "templates", "tools"))
from pov_kit import (C, FPS, H, SAFE, SR, TOK, W, BlendDraw, Encoder, Synth, anton, audio_report, band_mask, clamp,  # noqa: E402
                     comp, contact_sheet, ease_out_back, faded, finish, jakarta, lerp, make_background,
                     make_signature, make_static, match_loudness, probe, smooth, text_block)
from render_reel import draw_rich, fit_font, icon_bookmark, text_width  # noqa: E402

BASE = "Eazy88_TikTok_RoomScamPOV"
OUT = sys.argv[1]
HEADER = "EAZY88 · BACKPACKER TIPS"
LABEL = "Illustration"
TITLE = ["POV: YOU FOUND", "THE *PERFECT ROOM.*"]
PUNCH = ["CAN'T INSPECT IT?", "*DON'T PAY FOR IT.*"]
CTA = ["SAVE THIS BEFORE YOU", "*PAY ANY BOND*"]
SOURCE = "Tip: Scamwatch (scamwatch.gov.au)"

SS = 2
Y0 = 676                         # top of the chat stack on screen (before it scrolls)
R_TOP_A, R_TOP_B, R_BOT = 660, 830, 1380
T_YOU = 0.35                     # first action: you ask
# (time the bubble lands, who, lines, time its red flag pops)
MSGS = [
    (T_YOU, "you", ["IS IT STILL AVAILABLE?"], None),
    (0.95, "them", ["YES! I'M OVERSEAS THOUGH,", "SO *NO INSPECTION.*"], 1.3),
    (1.95, "them", ["SEND THE *BOND* FIRST,", "THEN I'LL POST THE KEYS."], 2.3),
    (2.95, "them", ["AND A PHOTO OF", "YOUR *PASSPORT.*"], 3.3),
]
T_REV, REV_D = 4.0, 0.45
T_PUNCH = 4.35
T_BLOCK = 5.0
T_CTA = 5.9
T_SIG = 6.5
DUR = 9.4
OUTL = TOK["n800"]


# ---------------------------------------------------------------- pieces of the chat (drawn once)
def listing_card():
    """A drawn room listing: picture (bed, window on the sea), price and tags. Fiction, not a real ad."""
    w, h = 860, 196
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    S = lambda *v: tuple(int(round(x * SS)) for x in v)  # noqa: E731
    d.rounded_rectangle(S(2, 2, w - 2, h - 2), 26 * SS, fill=C["surface"] + (255,), outline=C["line2"] + (255,), width=3 * SS)
    # picture
    px0, py0, px1, py1 = 18, 18, 318, 178
    d.rounded_rectangle(S(px0, py0, px1, py1), 18 * SS, fill=C["sun"] + (255,))
    d.rounded_rectangle(S(px0 + 150, py0 + 18, px1 - 18, py0 + 92), 8 * SS, fill=C["cream"] + (255,), outline=OUTL + (255,), width=3 * SS)
    d.rectangle(S(px0 + 153, py0 + 60, px1 - 21, py0 + 89), fill=C["green"] + (255,))           # the sea
    d.ellipse(S(px1 - 70, py0 + 30, px1 - 44, py0 + 56), fill=C["sunset"] + (255,))             # sun
    d.line([S(px0 + 216, py0 + 18), S(px0 + 216, py0 + 92)], fill=OUTL + (255,), width=3 * SS)
    d.rounded_rectangle(S(px0 + 22, py0 + 96, px0 + 262, py0 + 150), 10 * SS, fill=C["cream"] + (255,), outline=OUTL + (255,), width=3 * SS)
    d.rounded_rectangle(S(px0 + 22, py0 + 74, px0 + 92, py0 + 104), 10 * SS, fill=C["orange"] + (255,), outline=OUTL + (255,), width=3 * SS)
    d.rectangle(S(px0 + 22, py0 + 120, px0 + 262, py0 + 128), fill=C["primary"] + (255,))
    # text
    fl = jakarta(24 * SS, "ExtraBold")
    fp = anton(64 * SS)
    ft = jakarta(28 * SS, "Bold")
    x = 346
    d.text(S(x, 22), "ROOM FOR RENT", font=fl, fill=C["muted"] + (255,))
    d.text(S(x, 50), "$120", font=fp, fill=C["sun"] + (255,))
    d.text(S(x + fp.getlength("$120") / SS + 10, 82), "/ WEEK", font=ft, fill=C["cream"] + (255,))
    d.text(S(x, 140), "NEAR THE BEACH · BILLS INCL.", font=jakarta(26 * SS, "ExtraBold"), fill=C["orange"] + (255,))
    return im.resize((w, h), Image.LANCZOS)


def bubble(lines, who, size=36):
    f = jakarta(size * SS, "ExtraBold")
    pad_x, pad_y, lh = 26, 16, int(size * 1.18)
    tw = max(text_width(f, ln) for ln in lines) / SS
    w, h = int(tw + 2 * pad_x), int(len(lines) * lh + 2 * pad_y + 4)
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    fill = C["green"] if who == "you" else C["cream"]
    ink = C["cream"] if who == "you" else OUTL
    hl = C["sun"] if who == "you" else C["primary"]
    d.rounded_rectangle((2 * SS, 2 * SS, (w - 2) * SS, (h - 2) * SS), 24 * SS, fill=fill + (255,), outline=OUTL + (255,), width=4 * SS)
    y = pad_y
    for ln in lines:
        draw_rich(d, (pad_x * SS, (y + 2) * SS), ln, f, ink, hl)
        y += lh
    return im.resize((w, h), Image.LANCZOS)


def red_flag_chip():
    f = anton(46 * SS)
    lab = "RED FLAG"
    w, h = int(f.getlength(lab) / SS + 96), 76
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((0, 0, w * SS - 1, h * SS - 1), 38 * SS, fill=TOK["primary_dark"] + (255,), outline=C["sun"] + (255,), width=3 * SS)
    # little flag on a pole (drawn: the fonts have no flag glyph)
    d.rectangle((24 * SS, 16 * SS, 29 * SS, 60 * SS), fill=C["cream"] + (255,))
    d.polygon([(29 * SS, 16 * SS), (58 * SS, 26 * SS), (29 * SS, 37 * SS)], fill=C["primary"] + (255,), outline=C["cream"] + (255,))
    d.text((72 * SS, 6 * SS), lab, font=f, fill=C["cream"] + (255,))
    return im.resize((w, h), Image.LANCZOS)


def blocked_stamp():
    f = anton(120 * SS)
    lab = "BLOCKED."
    w, h = int(f.getlength(lab) / SS + 70), 170
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    d.rounded_rectangle((6 * SS, 6 * SS, (w - 6) * SS, (h - 6) * SS), 24 * SS, fill=C["bg"] + (215,), outline=C["primary"] + (255,), width=9 * SS)
    d.text((35 * SS, 6 * SS), lab, font=f, fill=C["primary"] + (255,))
    im = im.resize((w, h), Image.LANCZOS)
    return im.rotate(-8, expand=True, resample=Image.BICUBIC)


def make_cta_save(lines, y_icon, size=52, x=80, max_w=860):
    """Same layout as pov_kit.make_cta, with a bookmark icon (objective: saves)."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    icon_bookmark(d, x + 36, y_icon, 36, C["orange"], 255)
    f = fit_font(lines, size, max_w)
    y = y_icon + 56
    for ln in lines:
        assert x + text_width(f, ln, 1) <= SAFE[2] + 1, f"CTA leaves the safe area: {ln}"
        draw_rich(d, (x, y), ln, f, C["cream"], C["orange"], tracking=1)
        y += int(f.size * 1.12)
    return im, y


def source_line(y):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = BlendDraw(im, "RGBA")
    f = jakarta(28, "SemiBold")
    tw = f.getlength(SOURCE)
    x0 = (W - tw) / 2 - 22
    d.rounded_rectangle((x0, y, x0 + tw + 44, y + 50), 25, fill=C["bg"] + (230,))
    d.text((x0 + 22, y + 9), SOURCE, font=f, fill=C["muted"] + (255,))
    return im


def shout(txt, size, col, angle):
    f = anton(int(size))
    tile = Image.new("RGBA", (int(f.getlength(txt) + 40), int(f.size * 1.5)), (0, 0, 0, 0))
    td = BlendDraw(tile, "RGBA")
    for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4), (-3, -3), (3, 3), (-3, 3), (3, -3)):
        td.text((20 + ox, 8 + oy), txt, font=f, fill=C["bg"] + (255,))
    td.text((20, 8), txt, font=f, fill=col + (255,))
    return tile.rotate(angle, expand=True, resample=Image.BICUBIC)


# ---------------------------------------------------------------- sound
def make_music():
    sy = Synth(22)
    put = sy.put
    n = int(DUR * SR)
    m = np.zeros(n)
    beat, t, k = 0.25, 0.0, 0   # light, curious groove while you chat
    mel = [659.25, 783.99, 880.0, 783.99, 659.25, 587.33, 659.25, 523.25]
    while t < T_REV - 0.05:
        put(m, sy.pluck(mel[k % 8], 0.22, 0.08, decay=0.99), t)
        if k % 2 == 0:
            for j, f in enumerate((329.63, 392.0, 493.88)):
                put(m, sy.pluck(f, 0.3, 0.04, decay=0.99), t + j * 0.01)
        put(m, sy.tick(0.03, 6500.0), t)
        t += beat
        k += 1
    for tb, who, _, tf in MSGS:   # message lands: soft pop; red flag: two-note alarm
        put(m, sy.bell(1318.5 if who == "you" else 987.77, 0.07, 0.4), tb)
        if tf:
            for q, f in enumerate((622.25, 466.16)):
                put(m, sy.tone(f, 0.12, 0.11, a=0.004, r=0.04, nh=10, tilt=1.0, detune=(-3, 3)), tf + q * 0.13)
    put(m, sy.whoosh(0.5, 0.08), T_REV - 0.15)
    for j, f in enumerate((523.25, 659.25, 783.99, 1046.5)):   # the tip lands: a clear rising arpeggio
        put(m, sy.pluck(f, 0.5, 0.09, decay=0.993), T_PUNCH + j * 0.06)
    put(m, sy.slap(0.22), T_BLOCK)       # stamp
    put(m, sy.clap(0.12), T_BLOCK + 0.01)
    prog = [(523.25, 659.25, 783.99), (440.0, 523.25, 659.25), (349.23, 440.0, 523.25), (392.0, 493.88, 587.33)]
    t, k = 5.6, 0
    while t < DUR - 0.3:
        for j, f in enumerate(prog[k % 4]):
            put(m, sy.pluck(f, 0.4, 0.065, decay=0.992), t + j * 0.012)
        t += 0.6
        k += 1
    for f in (1046.5, 1318.5, 1567.98):
        put(m, sy.bell(f, 0.05), DUR - 0.9)
    return sy.master(m, reverb=0.2, fade=0.3, sub=0.4)



def main():
    os.makedirs(OUT, exist_ok=True)
    tmp = os.path.join(OUT, "_tmp")
    os.makedirs(tmp, exist_ok=True)
    bg = make_background().convert("RGBA")
    static = make_static(HEADER, LABEL)
    title_im, title_bottom, title_size = text_block(TITLE, 120, 860, 80, 318)
    punch_im, punch_bottom, punch_size = text_block(PUNCH, 120, 860, 80, 318)
    cta_im, cta_bottom = make_cta_save(CTA, punch_bottom + 64, size=50)
    sig_im, _ = make_signature(1314)
    src_im = source_line(1256)
    assert title_bottom <= R_TOP_A and cta_bottom <= R_TOP_B, (title_bottom, cta_bottom)

    card = listing_card()
    flag = red_flag_chip()
    stamp = blocked_stamp()
    items = [("card", card, 80, 0, -1.0)]      # (kind, image, x, y in stack, time it appears)
    y = card.height + 20
    for tb, who, lines, tf in MSGS:
        b = bubble(lines, who)
        x = 940 - b.width if who == "you" else 80
        items.append((who, b, x, y, tb))
        y += b.height + 16
    flags = []
    for (kind, b, x, yy, tb), msg in zip(items[1:], MSGS):
        if msg[3]:
            flags.append((msg[3], 940 - flag.width, yy + (b.height - flag.height) / 2))
    for kind, b, x, yy, tb in items:
        assert x >= 80 and x + b.width <= 940, (kind, x, b.width)

    scroll, vel = 0.0, 0.0
    enc = Encoder(os.path.join(tmp, "video.mp4"))
    nframes = int(round(DUR * FPS))
    for fi in range(nframes):
        t = fi / FPS
        e = smooth((t - T_REV) / REV_D) if t >= T_REV else 0.0
        top = lerp(R_TOP_A, R_TOP_B, e)
        # chat scroll: keep the newest bubble above the target line (like a real chat), lower target after the tip
        target_line = lerp(1350, 1244, e)
        need = 0.0
        for kind, b, x, yy, tb in items:
            if t >= tb:
                need = max(need, Y0 + yy + b.height - target_line)
        # critically damped follow (pov_kit.spring inlined so the scroll can only move up)
        for _ in range(4):
            vel += (14.0 ** 2 * (need - scroll) - 2 * 14.0 * vel) / (FPS * 4)
            scroll += vel / (FPS * 4)
        oy = Y0 - scroll

        scene = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for kind, b, x, yy, tb in items:
            if t < tb or oy + yy + b.height < top + 40:   # not sent yet, or scrolled away (no edge left in the fade)
                continue
            k = 0.55 + 0.45 * ease_out_back(clamp((t - tb) / 0.22)) if tb >= 0 else 1.0
            im = b if k == 1.0 else b.resize((max(1, int(b.width * k)), max(1, int(b.height * k))), Image.BICUBIC)
            ax = x + (b.width - im.width) * (1.0 if kind == "you" else 0.0)
            comp(scene, faded(im, clamp((t - tb) / 0.1) if tb >= 0 else 1.0), ax, oy + yy + (b.height - im.height) / 2)
        for tf, fx, fy in flags:
            if t >= tf:
                k = 0.5 + 0.5 * ease_out_back(clamp((t - tf) / 0.25), 2.4)
                im = flag.resize((max(1, int(flag.width * k)), max(1, int(flag.height * k))), Image.BICUBIC)
                wob = 4 * math.sin((t - tf) * 30) * math.exp(-(t - tf) * 6)
                comp(scene, im, fx + flag.width - im.width + wob, oy + fy + (flag.height - im.height) / 2)
        if T_YOU <= t < T_YOU + 0.5:   # first action: your excitement, written
            sh = shout("WOW.", 70 * (1 + 0.25 * math.exp(-(t - T_YOU) * 9)), C["sun"], 6)
            comp(scene, faded(sh, 1 - clamp((t - T_YOU - 0.35) / 0.15)), 940 - sh.width - 14, oy + 6)
        if t >= T_BLOCK:
            dt = t - T_BLOCK
            k = 1 + 0.6 * math.exp(-dt * 12)
            st = stamp.resize((int(stamp.width * k), int(stamp.height * k)), Image.BICUBIC)
            comp(scene, faded(st, clamp(dt / 0.08)), 540 - st.width / 2, 1050 - st.height / 2)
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
            frame.alpha_composite(faded(src_im, pa))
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
    times = [0.03, 0.4, 0.8, 1.2, 1.5, 2.1, 2.5, 3.1, 3.5, 3.9, 4.3, 4.7, 5.1, 5.6, 6.2, 7.0, 8.0, 9.2]
    contact_sheet(mp4, times, os.path.join(OUT, "contact_sheet.png"), tmp)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "title_px": title_size, "punch_px": punch_size,
          "loudness_fix_db": loud_fix_db, "title_bottom": title_bottom, "punch_bottom": punch_bottom,
          "cta_bottom": cta_bottom,
          "timeline": {"first_action": T_YOU, "messages": [m[0] for m in MSGS], "red_flags": [m[3] for m in MSGS if m[3]],
                       "reveal": [T_REV, T_REV + REV_D], "punch_tip": T_PUNCH, "blocked": T_BLOCK, "cta": T_CTA,
                       "signature": T_SIG, "end": DUR}}
    json.dump(qc, open(os.path.join(OUT, "qc.json"), "w"), indent=1)
    print(json.dumps(qc))


if __name__ == "__main__":
    main()
