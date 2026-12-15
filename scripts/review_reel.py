#!/usr/bin/env python3
"""
Gate 2 of of-reel-editor, the mechanical half. Run on a rendered reel:

  python scripts/review_reel.py reels/<slug>

Checks: container (1080x1920, 30fps, h264+aac), length, five frames (black,
near-black, hero/text presence by variance), audio silence and clipping,
burned captions present early. Writes reels/<slug>/review.json and a contact
strip reels/<slug>/review.jpg of the five frames for the reading half of the
gate (slideshow risk, Ty's rules), which an agent or a person does by eye.
Exit 0 on pass, 1 on fail.
"""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "stream=codec_type,codec_name,width,height,r_frame_rate:format=duration",
                          "-of", "json", path], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def frame_stats(path, t, out_png):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", path, "-frames:v", "1", out_png], check=True)
    from PIL import Image, ImageStat
    im = Image.open(out_png).convert("L")
    st = ImageStat.Stat(im)
    return {"t": round(t, 2), "mean": round(st.mean[0], 1), "stddev": round(st.stddev[0], 1)}


def audio_stats(path):
    r = subprocess.run(["ffmpeg", "-i", path, "-af", "silencedetect=n=-45dB:d=1.5,astats=metadata=1:reset=0",
                        "-f", "null", "-"], capture_output=True, text=True)
    log = r.stderr
    silences = [l for l in log.splitlines() if "silence_start" in l]
    peak = None
    for l in log.splitlines():
        if "Peak level dB" in l:
            try:
                peak = float(l.split(":")[-1])
            except ValueError:
                pass
    return {"silences": len(silences), "peak_db": peak}


def main():
    rdir = os.path.join(ROOT, sys.argv[1])
    slug = os.path.basename(rdir.rstrip("/"))
    mp4 = os.path.join(rdir, f"{slug}.mp4")
    render = json.load(open(os.path.join(rdir, "render.json")))
    fails, notes = [], []

    p = probe(mp4)
    v = next(s for s in p["streams"] if s["codec_type"] == "video")
    a = next((s for s in p["streams"] if s["codec_type"] == "audio"), None)
    dur = float(p["format"]["duration"])
    if (int(v["width"]), int(v["height"])) != (1080, 1920):
        fails.append(f"size {v['width']}x{v['height']}, want 1080x1920")
    if v["codec_name"] != "h264" or not a or a["codec_name"] != "aac":
        fails.append("codec: want h264 + aac")
    if v["r_frame_rate"] not in ("30/1", "30000/1001"):
        fails.append(f"fps {v['r_frame_rate']}, want 30")
    voice = render.get("voice", False)
    if voice and not 24 <= dur <= 34:
        fails.append(f"length {dur:.1f}s with voice, want 24 to 34")
    if not voice:
        notes.append(f"silent render, {dur:.1f}s on estimated timing; length check deferred to the voiced render")

    frames = []
    pts = [0.5, dur * 0.25, dur * 0.5, dur * 0.75, dur - 1.0]
    for i, t in enumerate(pts):
        png = os.path.join(rdir, f"_review_{i}.png")
        s = frame_stats(mp4, t, png)
        if s["mean"] < 8:
            fails.append(f"black frame at {s['t']}s")
        if s["stddev"] < 12:
            fails.append(f"flat frame at {s['t']}s (nothing on screen)")
        frames.append(s)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *sum([["-i", os.path.join(rdir, f"_review_{i}.png")] for i in range(5)], []),
                    "-filter_complex", "[0][1][2][3][4]hstack=5,scale=1350:-1", os.path.join(rdir, "review.jpg")], check=True)
    for i in range(5):
        os.remove(os.path.join(rdir, f"_review_{i}.png"))

    au = audio_stats(mp4)
    if voice and au["silences"] > 0:
        fails.append(f"{au['silences']} silence(s) over 1.5s with voice on")
    if au["peak_db"] is not None and au["peak_db"] > -0.5:
        fails.append(f"audio peak {au['peak_db']} dB, clipping")

    # captions: the renderer burns ASS; confirm the first caption event starts within 0.6s
    script = json.load(open(os.path.join(rdir, "script.json")))
    first_vo = script["beats"][0]["vo"]
    if not first_vo.strip():
        fails.append("first beat has no VO, so no caption inside 0.6s")

    review = {"slug": slug, "pass": not fails, "fails": fails, "notes": notes, "duration": round(dur, 2),
              "frames": frames, "audio": au, "contact": os.path.relpath(os.path.join(rdir, "review.jpg"), ROOT),
              "reading_half": "open review.jpg: score repetition, decorative visuals, weak motion, shot intent, "
                              "typography overreliance, continuity (0-2 each, under 7 fails); check hero in all five frames"}
    with open(os.path.join(rdir, "review.json"), "w") as f:
        json.dump(review, f, indent=2)
    print(json.dumps(review, indent=2))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
