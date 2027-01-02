"""Build one short from its draft folder (short_kit).
  python3 templates/tools/short_kit/build.py <draft_dir> <Name> <out_dir> <work_dir> [vo_dir] [--audio | --cues]
  --audio  rebuild the sound only (keeps work_dir/video.mp4) · --cues  write cues.js and print the voice cues
draft_dir/scene.js  picture (DUR, frame(t)) · draft_dir/audio.py  music(sy, dur, vo) -> mono float array (48 kHz)
vo_dir              wav clips + vo_timings.json from make_voiceover.py ; gaps in draft_dir/vo_gaps.json {key: seconds before}
"""
import importlib.util
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from pov_kit import SR, Synth, audio_report, contact_sheet, finish, match_loudness, probe  # noqa: E402
from render_reel import load48, srt_time  # noqa: E402


def groove(sy, m, t0, t1, bpm, chords, amp=1.0, bass=True, perc=True, lead=None, swing=0.0, pl=0.055):
    """Light plucked groove: off-beat chords, soft bass, shaker, optional lead riff (one note per half-beat)."""
    b = 60 / bpm
    k = 0
    while t0 + k * b / 2 < t1 - 0.05:
        t = t0 + k * b / 2 + (swing * b / 2 if k % 2 else 0)
        ch = chords[(k // 8) % len(chords)]
        if k % 2 == 1:
            for j, f in enumerate(ch):
                sy.put(m, sy.pluck(f, 0.32, pl * amp, decay=0.99), t + j * 0.008)
        elif bass:
            sy.put(m, sy.tone(ch[0] / 2 * (1 if k % 4 == 0 else 1.5), b * 0.4, 0.10 * amp, a=0.005, r=0.08, nh=6, tilt=1.3, detune=(0,)), t)
        if perc:
            sy.put(m, sy.snare(0.018 * amp), t)
            if k % 4 == 2:
                sy.put(m, sy.clap(0.05 * amp), t)
        if lead:
            f = lead[k % len(lead)]
            if f:
                sy.put(m, sy.pluck(f, 0.28, 0.075 * amp, decay=0.992), t)
        k += 1


def pop_fx(sy, m, t, f=620, amp=0.10):
    sy.put(m, sy.tone(f, 0.07, amp, a=0.003, r=0.05, nh=3, tilt=1.6, detune=(0,), glide=(f * 1.7, 0.0)), t)


def ding(sy, m, t, amp=0.07, fs=(1318.5, 1975.5)):
    for j, f in enumerate(fs):
        sy.put(m, sy.bell(f, amp, 0.7), t + j * 0.07)


def stamp(sy, m, t, amp=0.3):
    sy.put(m, sy.slap(amp), t)
    sy.put(m, sy.timp(150, amp * 0.5, 0.35, 12), t)


def buzz(sy, m, t, amp=0.10):
    for j, f in enumerate((233.1, 207.7)):
        sy.put(m, sy.tone(f, 0.16, amp, a=0.01, r=0.06, nh=16, tilt=0.8, detune=(-4, 4)), t + j * 0.18)


def plop(sy, m, t, amp=0.12, f=900):
    sy.put(m, sy.tone(f, 0.09, amp, a=0.002, r=0.04, nh=2, tilt=2, detune=(0,), glide=(f * 0.42, 0.0)), t)


def cta_fx(sy, m, t):
    """Shared sound of the end card: whoosh, icon pop, typing ticks, final chime."""
    sy.put(m, sy.whoosh(0.45, 0.10), t - 0.12)
    pop_fx(sy, m, t + 0.14, 520, 0.12)
    for j in range(6):
        sy.put(m, sy.tick(0.05, 1500 + 90 * (j % 3)), t + 0.86 + j * 0.115)
    ding(sy, m, t + 1.62, 0.07, (1046.5, 1318.5, 1568.0))


def tame_lows(m, limit=0.075, fc=170):
    """Phone speakers drop the bass: shelve everything under ~150 Hz until it holds less than `limit` of the energy."""
    F, fr = np.fft.rfft(m), np.fft.rfftfreq(len(m), 1 / SR)
    P, low = np.abs(F) ** 2, fr < 150
    cut = 1 / (1 + (fc / np.maximum(fr, 1e-3)) ** 6)
    for g in np.linspace(1, 0, 41):
        gain = g + (1 - g) * cut
        Q = P * gain ** 2
        if Q[low].sum() / Q.sum() <= limit:
            break
    return np.fft.irfft(F * gain, len(m))


def box_mean(x, n):
    """Same result as np.convolve(x, np.ones(n) / n, "same"), by cumulative sum (a 30 s voice took minutes the direct way)."""
    c = np.concatenate([[0.0], np.cumsum(x)])
    k = np.arange(len(x)) + (n - 1) // 2
    return (c[np.minimum(k, len(x) - 1) + 1] - c[np.maximum(k - n + 1, 0)]) / n


def main():
    draft, name, out, work = sys.argv[1:5]
    vo_dir = next((a for a in sys.argv[5:] if not a.startswith("--")), None)
    audio_only = "--audio" in sys.argv
    os.makedirs(out, exist_ok=True)
    os.makedirs(work, exist_ok=True)
    base = f"Eazy88_TikTok_{name}"
    vo, clips = {}, {}
    if vo_dir:
        gaps = json.load(open(os.path.join(draft, "vo_gaps.json")))
        t = gaps.get("start", 0.12)
        for key, text, _ in json.load(open(os.path.join(draft, "vo_lines.json"))):
            t += gaps.get(key, 0.16)
            clips[key] = load48(os.path.join(vo_dir, f"{key}.wav"), work)
            d = len(clips[key]) / SR
            vo[key] = [round(t, 3), round(t + d, 3), text]
            t += d
        open(os.path.join(work, "cues.js"), "w").write(f"const VO={json.dumps(vo)}, VO_END={t:.3f};")
    if "--cues" in sys.argv:
        print(json.dumps(vo)); return
    silent = os.path.join(work, "video.mp4")
    if not audio_only:
        for f in os.listdir(work):
            if f.startswith("f_") and f.endswith((".jpg", ".png")):
                os.remove(os.path.join(work, f))
        r = subprocess.run(["node", os.path.join(HERE, "render.cjs"), os.path.join(draft, "scene.js"), work, "3"], capture_output=True, text=True)
        assert r.returncode == 0, r.stderr[-1500:]
        print(r.stdout.strip())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", os.path.join(work, "f_%05d.jpg"), "-c:v", "libx264",
                        "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-vf", "scale=out_range=tv:out_color_matrix=bt709",
                        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-profile:v", "high", "-level", "4.2", silent], check=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", silent], capture_output=True, text=True, check=True).stdout)
    dur = round(dur * 30) / 30
    spec = importlib.util.spec_from_file_location("audio", os.path.join(draft, "audio.py"))
    mod = importlib.util.module_from_spec(spec)
    mod.__dict__.update({k: globals()[k] for k in ("groove", "pop_fx", "ding", "stamp", "buzz", "plop", "cta_fx", "SR", "np")})
    spec.loader.exec_module(mod)
    m = mod.music(Synth(getattr(mod, "SEED", 88)), dur, vo)[: int(dur * SR)]
    m = tame_lows(m)
    if vo:
        voice = np.zeros(int(dur * SR))
        for k, a in clips.items():
            i = int(vo[k][0] * SR)
            voice[i:i + len(a)] += a[: len(voice) - i]
        voice *= 0.9 / np.abs(voice).max()
        env = box_mean((np.abs(voice) > 0.02).astype(float), SR // 4)
        bed = m * (1 - 0.55 * np.clip(env * 1.6, 0, 1)) * getattr(mod, "BED", 0.30)
        m = voice + bed
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-",
                        os.path.join(out, f"{base}_Voiceover.wav")], input=voice.tobytes(), check=True)
        srt = "".join(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{tx}\n\n" for i, (a, b, tx) in enumerate(vo.values(), 1))
        open(os.path.join(out, f"{base}.srt"), "w").write(srt)
    mp4 = finish(out, base, silent, m, work)
    fixdb = match_loudness(mp4, work)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{getattr(mod, 'COVER', 0.03):.2f}", "-i", mp4, "-frames:v", "1",
                    os.path.join(out, f"{base}_Cover.png")], check=True)
    ts = [0.03] + [round(dur * i / 17, 2) for i in range(1, 17)] + [round(dur - 0.1, 2)]
    contact_sheet(mp4, ts, os.path.join(draft, "qc_contact_sheet.png"), work)
    qc = {"probe": probe(mp4), "audio": audio_report(mp4), "loudness_fix_db": fixdb, "text_outside_safe": json.load(open(os.path.join(work, "safe.json"))),
          "vo": vo}
    json.dump(qc, open(os.path.join(draft, "qc.json"), "w"), indent=1, ensure_ascii=False)
    print(json.dumps({k: qc[k] for k in ("probe", "audio", "text_outside_safe")}))


if __name__ == "__main__":
    main()
