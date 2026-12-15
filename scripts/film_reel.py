#!/usr/bin/env python3
"""
Film a reel with continuity: one hero object carried across scenes, backgrounds
that dissolve behind it, a camera that zooms to the hero for stats.

  python scripts/film_reel.py reels/<slug>

script.json beats, in addition to render_reel.py fields:
  scene   background image (1080x1920)
  hero    {"id","src","w","h","x","y","s"}  cutout PNG with transparent background;
          x,y = centre on the 1080x1920 stage at this beat's start; s = scale.
          The same id in the next beat keeps the hero on screen and moves it there.
  camera  {"z": 2.0}  zoom toward the hero for this beat (stat on the object)
  pin     {"text": "$1,080", "sub": "a day"}  text riding on the hero
  headline, label, source  as before

Frames are filmed from render/player.html with Chromium, then ffmpeg adds the
voice, captions and music exactly as render_reel.py does.
"""
import json
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_reel as rr                                   # noqa: E402

ROOT = rr.ROOT
FPS = 30
PLAYER = os.path.join(ROOT, "render", "player.html")


def build_timeline(beats, starts, durations):
    tl = {"duration": starts[-1] + durations[-1], "bgs": [], "heroes": [], "cams": [], "texts": [], "pins": [], "diagrams": []}
    hero_idx = {}
    cam_prev = {"z": 1, "fx": 540, "fy": 960}
    for i, b in enumerate(beats):
        t0, t1 = starts[i], starts[i] + durations[i]
        if b.get("scene"):
            tl["bgs"].append({"src": "file://" + os.path.join(ROOT, b["scene"]), "t0": t0 - (0.6 if i else 0), "t1": t1 + 0.6})
        h = b.get("hero")
        if h:
            if h["id"] not in hero_idx:
                hero_idx[h["id"]] = len(tl["heroes"])
                tl["heroes"].append({"src": "file://" + os.path.join(ROOT, h["src"]), "w": h["w"], "hh": h["h"],
                                     "sway": h.get("sway", 1.5), "bob": h.get("bob", 8), "keys": []})
            H = tl["heroes"][hero_idx[h["id"]]]
            k = {"t": t0, "x": h["x"], "y": h["y"], "s": h.get("s", 1), "r": h.get("r", 0)}
            if H["keys"] and H["keys"][-1]["t"] < t0 - 0.05:         # arrive over the cut
                H["keys"].append(dict(H["keys"][-1], t=t0 - 0.9))
            H["keys"].append(k)
            H["keys"].append(dict(k, t=t1, x=h.get("x2", h["x"]), y=h.get("y2", h["y"]), s=h.get("s2", h.get("s", 1))))
            cam = b.get("camera")
            if cam:
                fx, fy = h.get("x2", h["x"]), h.get("y2", h["y"])
                target = {"z": cam.get("z", 2.0), "fx": fx, "fy": fy}
            else:
                target = {"z": 1, "fx": 540, "fy": 960}
        else:
            target = {"z": 1, "fx": 540, "fy": 960}
        if b.get("camera") and "fx" in b["camera"]:
            target = {"z": b["camera"].get("z", 1), "fx": b["camera"]["fx"], "fy": b["camera"]["fy"]}
        tl["cams"].append(dict(cam_prev, t=t0))
        tl["cams"].append(dict(target, t=t0 + 0.9))
        c = b.get("camera") or {}
        end = {"z": c.get("z2", target["z"]), "fx": c.get("fx2", target["fx"]), "fy": c.get("fy2", target["fy"])}
        tl["cams"].append(dict(end, t=t1))
        cam_prev = end
        if b.get("diagram"):
            tl["diagrams"].append(dict(b["diagram"], t0=t0, t1=t1))
        if b.get("pin") and h:
            tl["pins"].append({"hero": hero_idx[h["id"]], "text": b["pin"]["text"], "sub": b["pin"].get("sub", ""),
                               "t0": t0 + 0.6, "t1": t1})
        if b.get("headline"):
            tl["texts"].append({"cls": "headline", "text": b["headline"], "t0": t0 + 0.2, "t1": t1})
        if b.get("label"):
            tl["texts"].append({"cls": "label", "text": b["label"], "t0": t0 + 0.9, "t1": t1})
        if b.get("source"):
            tl["texts"].append({"cls": "source", "text": b["source"], "t0": t0, "t1": t1})
    return tl


def film(tl, frames_dir):
    from playwright.sync_api import sync_playwright
    os.makedirs(frames_dir, exist_ok=True)
    n = int(tl["duration"] * FPS)
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto("file://" + PLAYER)
        pg.evaluate("tl => window.load(tl)", tl)
        pg.wait_for_function("window.READY === true", timeout=15000)
        pg.wait_for_timeout(400)
        for i in range(n):
            pg.evaluate(f"window.setT({i / FPS})")
            pg.screenshot(path=os.path.join(frames_dir, f"f{i:05d}.jpg"), type="jpeg", quality=88)
        b.close()
    return n


def main():
    rdir = os.path.join(ROOT, sys.argv[1])
    slug = os.path.basename(rdir.rstrip("/"))
    with open(os.path.join(rdir, "script.json")) as f:
        script = json.load(f)
    beats = script["beats"]
    work = os.path.join(rdir, "_work")
    os.makedirs(work, exist_ok=True)

    use_vo = bool(rr.EL_KEY and rr.EL_VOICE)
    beat_words, durations, vo_files = [], [], []
    for i, beat in enumerate(beats, 1):
        if use_vo:
            mp3 = os.path.join(work, f"vo_{i:02d}.mp3")
            words = rr.tts(beat["vo"], mp3)
            vo_len = words[-1][2] if words else 1.0
            vo_files.append(mp3)
        else:
            words, vo_len = rr.fake_words(beat["vo"])
            vo_files.append(None)
        beat_words.append(words)
        durations.append(rr.PAD_BEFORE + vo_len + rr.PAD_AFTER + float(beat.get("hold", 0)))
    starts, acc = [], 0.0
    for d in durations:
        starts.append(acc); acc += d
    total = acc
    all_words = [(w, st + rr.PAD_BEFORE + s, st + rr.PAD_BEFORE + e)
                 for st, words in zip(starts, beat_words) for w, s, e in words]

    tl = build_timeline(beats, starts, durations)
    frames = os.path.join(work, "frames")
    n = film(tl, frames)
    print(f"filmed {n} frames")

    silent = os.path.join(work, "silent.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(frames, "f%05d.jpg"),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", silent], check=True)
    shutil.rmtree(frames, ignore_errors=True)

    ass = os.path.join(work, "captions.ass")
    rr.write_captions(all_words, ass)
    out = os.path.join(rdir, f"{slug}.mp4")
    music = script.get("music")
    music = os.path.join(ROOT, music) if music and os.path.exists(os.path.join(ROOT, music)) else None
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", silent]
    fc, amix_in, k = [], [], 1
    for st, mp3 in zip(starts, vo_files):
        if not mp3:
            continue
        cmd += ["-i", mp3]
        ms = int((st + rr.PAD_BEFORE) * 1000)
        fc.append(f"[{k}:a]adelay={ms}|{ms}[a{k}]"); amix_in.append(f"[a{k}]"); k += 1
    if music:
        cmd += ["-stream_loop", "-1", "-i", music]
        fc.append(f"[{k}:a]volume={'0.12' if use_vo else '0.35'},afade=t=out:st={max(0, total - 1.5):.2f}:d=1.5[m]")
        amix_in.append("[m]"); k += 1
    if not amix_in:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
        fc.append(f"[{k}:a]anull[aout]")
    else:
        fc.append(f"{''.join(amix_in)}amix=inputs={len(amix_in)}:normalize=0:duration=first[aout]")
    fc.append(f"[0:v]ass={ass}[vout]")
    cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]", "-t", f"{total:.3f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", "24", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    with open(os.path.join(rdir, "render.json"), "w") as f:
        json.dump({"slug": slug, "seconds": round(total, 2), "beats": len(beats), "voice": use_vo,
                   "words": len(all_words), "video": os.path.relpath(out, ROOT), "mode": "film"}, f, indent=2)
    shutil.rmtree(work, ignore_errors=True)
    print(f"filmed {out} ({total:.1f}s, {len(beats)} beats, voice={'yes' if use_vo else 'no'})")


if __name__ == "__main__":
    main()
