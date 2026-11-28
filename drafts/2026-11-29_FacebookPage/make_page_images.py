"""Eazy88 Facebook Page images: profile picture (official icon, untouched, on the brand background) and cover.

Cover: 1640x924 (16:9 like the phone view). Computers show only the middle 1640x624 band, so everything
important sits between y 150 and 774. Illustration drawn in code (sunset road + the orange van of our videos).
Usage (from the repository root):
  python3 -I drafts/2026-11-29_FacebookPage/make_page_images.py <out_dir>
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "templates", "tools"))
from pov_kit import C, TOK, BlendDraw, anton, brand_icon, draw_rich, jakarta, text_width  # noqa: E402
from van_kit import van_art, col_mix  # noqa: E402

OUT = sys.argv[1]
CW, CH = 1640, 924
BAND = (150, 774)            # what a computer shows


def profile_picture():
    im = Image.new("RGBA", (1080, 1080), C["bg"] + (255,))
    icon = brand_icon(740)    # official icon, only resampled; fits inside the round crop
    im.alpha_composite(icon, ((1080 - 740) // 2, (1080 - 740) // 2))
    return im.convert("RGB")


def scene_card(w, h):
    """Sunset road with the van, in a rounded card."""
    ss = 2
    W2, H2 = w * ss, h * ss
    hz = int(H2 * 0.62)
    ys = np.arange(H2)[:, None]
    e = np.clip(ys / hz, 0, 1)
    sky = (1 - e) * np.array(C["primary"]) + e * np.array(C["sun"])
    road_e = np.clip((ys - hz) / (H2 - hz), 0, 1)
    ground = (1 - road_e) * np.array(col_mix(C["sunset"], TOK["primary_dark"], 0.45)) + road_e * np.array(TOK["primary_dark"])
    col = np.where(ys < hz, sky, ground)
    im = Image.fromarray(np.repeat(col[:, None, :], W2, axis=1).astype(np.uint8), "RGB").convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    # sun setting behind the hills
    sx, sy, r = int(W2 * 0.68), hz - 30 * ss, 120 * ss
    d.ellipse((sx - r * 1.35, sy - r * 1.35, sx + r * 1.35, sy + r * 1.35), fill=C["cream"] + (60,))
    d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=C["cream"] + (255,))
    # two rows of hills
    for base, amp, col_h, ph in ((hz + 4 * ss, 70 * ss, TOK["secondary_dark"], 0.4), (hz + 6 * ss, 38 * ss, C["green"], 1.7)):
        xs = np.arange(0, W2 + 8, 8)
        top = base - amp * (0.55 + 0.45 * np.sin(xs / (W2 / 2.3) + ph)) * (0.7 + 0.3 * np.sin(xs / (W2 / 7.1) + 2 * ph))
        d.polygon([(0, H2)] + [(int(x), int(y)) for x, y in zip(xs, top)] + [(W2, H2)], fill=col_h + (255,))
    # road
    ry0 = hz + 70 * ss
    d.rectangle((0, ry0, W2, H2), fill=TOK["n800"] + (255,))
    d.rectangle((0, ry0, W2, ry0 + 6 * ss), fill=C["muted"] + (255,))
    for x in range(-40 * ss, W2, 120 * ss):
        d.rounded_rectangle((x, ry0 + 62 * ss, x + 64 * ss, ry0 + 72 * ss), 5 * ss, fill=C["cream"] + (255,))
    # the van of our videos
    van = van_art(ss=3)
    vw = int(W2 * 0.62)
    van = van.resize((vw, int(van.height * vw / van.width)), Image.LANCZOS)
    im.alpha_composite(van, (int(W2 * 0.2), ry0 + 52 * ss - van.height))
    im = im.resize((w, h), Image.LANCZOS)
    mask = Image.new("L", (w * 4, h * 4), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w * 4 - 1, h * 4 - 1), 40 * 4, fill=255)
    im.putalpha(mask.resize((w, h), Image.LANCZOS))
    return im


def cover():
    """Illustration on the left (Facebook puts the round profile picture over the bottom-left corner),
    text on the right."""
    im = Image.new("RGBA", (CW, CH), C["bg"] + (255,))
    d = BlendDraw(im, "RGBA")
    card = scene_card(600, 560)
    im.alpha_composite(card, (90, 182))
    x = 790
    d.text((x, 212), "EAZY88 · WORKING HOLIDAY AUSTRALIA", font=jakarta(30, "Bold"), fill=C["muted"] + (255,))
    ft = anton(150)
    y = 262
    for ln in ("TRACK YOUR", "*88 DAYS.*"):
        draw_rich(d, (x, y), ln, ft, C["cream"], C["orange"], tracking=2)
        y += 158
    fs = jakarta(46, "SemiBold")
    d.text((x, y + 30), "Keep every payslip in one place.", font=fs, fill=C["cream"] + (255,))
    fp = jakarta(32, "Bold")
    pill = "Free on the App Store  ·  No subscription"
    pw = text_width(fp, pill) + 56
    py = y + 110
    d.rounded_rectangle((x, py, x + pw, py + 64), 32, fill=C["surface"] + (255,), outline=C["line2"] + (255,), width=2)
    d.text((x + 28, py + 12), pill, font=fp, fill=C["green_l"] + (255,))
    widest = max(text_width(ft, "TRACK YOUR", 2), text_width(fs, "Keep every payslip in one place."), pw)
    assert py + 64 <= BAND[1] - 20 and x + widest <= CW - 60, (py, widest)
    return im.convert("RGB"), py + 64


def main():
    os.makedirs(OUT, exist_ok=True)
    profile_picture().save(os.path.join(OUT, "Eazy88_FacebookPage_ProfilePicture.png"))
    cov, bottom = cover()
    cov.save(os.path.join(OUT, "Eazy88_FacebookPage_Cover.png"))
    # previews: what a computer shows (middle band) and the round profile crop
    cov.crop((0, BAND[0], CW, BAND[1])).save(os.path.join(OUT, "preview_cover_desktop.png"))
    prof = Image.open(os.path.join(OUT, "Eazy88_FacebookPage_ProfilePicture.png")).convert("RGBA")
    m = Image.new("L", prof.size, 0)
    ImageDraw.Draw(m).ellipse((0, 0, 1079, 1079), fill=255)
    circ = Image.new("RGBA", prof.size, (255, 255, 255, 255))
    circ.paste(prof, (0, 0), m)
    circ.convert("RGB").save(os.path.join(OUT, "preview_profile_round.png"))
    print("text bottom", bottom)


if __name__ == "__main__":
    main()
