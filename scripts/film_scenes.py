#!/usr/bin/env python3
"""
Film a scene reel from render/film.html.

  python scripts/film_scenes.py reels/<slug> [--fps 30] [--review]

script.json beats: [{"vo": "...", "phrases": [{"on": "<first words>", "id": "p1"}]}]
Each phrase starts on the word named in "on". The player (render/film.html) holds the
shot for every phrase id. --review films at 10 fps with no captions for a quick look.
"""
import json, os, sys, subprocess, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_reel import tts, fake_words, EL_KEY, EL_VOICE, ROOT, W, H
from film_ladder import write_ladder_captions

PAGE = os.path.join(ROOT, "render", "film.html")
LEAD, TAIL = 0.25, 0.3


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    fps = 10 if "--review" in sys.argv else 30
    if "--fps" in sys.argv: fps = int(sys.argv[sys.argv.index("--fps") + 1])
    rdir = os.path.join(ROOT, args[0]); slug = os.path.basename(rdir.rstrip("/"))
    script = json.load(open(os.path.join(rdir, "script.json")))
    beats = script["beats"]; work = os.path.join(rdir, "_work"); os.makedirs(work, exist_ok=True)
    use_vo = bool(EL_KEY and EL_VOICE)
    norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
    phrases, words_all, vo_files, t = [], [], [], 0.0
    for i, b in enumerate(beats, 1):
        if use_vo:
            mp3 = os.path.join(work, f"vo_{i:02d}.mp3"); words = tts(b["vo"], mp3); vo_files.append((t + LEAD, mp3)); vo_len = words[-1][2]
        else:
            words, vo_len = fake_words(b["vo"])
        words_all += [(w, t + LEAD + s, t + LEAD + e) for w, s, e in words]
        wn = [norm(w) for w, _, _ in words]
        for k, p in enumerate(b.get("phrases", [])):
            tgt = [norm(x) for x in p["on"].split()]
            idx = next((j for j in range(len(wn)) if wn[j:j+len(tgt)] == tgt), None)
            if idx is None: print("phrase word not found:", p["on"]); idx = 0
            phrases.append({"id": p["id"], "beat": i, "start": round((t if k == 0 else t + LEAD + words[idx][1]), 3)})
        t += LEAD + vo_len + TAIL
    total = t
    for k, p in enumerate(phrases):
        p["end"] = phrases[k + 1]["start"] if k + 1 < len(phrases) else round(total, 3)
        p["last_in_beat"] = (k + 1 == len(phrases)) or phrases[k + 1]["beat"] != p["beat"]
    from playwright.sync_api import sync_playwright
    fdir = os.path.join(work, "frames"); os.makedirs(fdir, exist_ok=True)
    for f in os.listdir(fdir): os.remove(os.path.join(fdir, f))
    n = int(total * fps)
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={"width": W, "height": H})
        pg.goto("file://" + PAGE); pg.wait_for_timeout(600)
        pg.evaluate("ph => window.setPhrases(ph)", phrases)
        for k in range(n):
            pg.evaluate("t => window.setT(t)", k / fps)
            pg.screenshot(path=os.path.join(fdir, f"f{k:05d}.jpg"), type="jpeg", quality=88)
        br.close()
    out = os.path.join(rdir, f"{slug}.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", os.path.join(fdir, "f%05d.jpg")]
    vf = []
    if "--review" not in sys.argv:
        ass = os.path.join(work, "captions.ass"); write_ladder_captions(words_all, ass, top=True); vf.append(f"ass={ass}")
    fc = []
    for i, (st, mp3) in enumerate(vo_files, 1):
        cmd += ["-i", mp3]; fc.append(f"[{i}:a]adelay={int(st*1000)}|{int(st*1000)}[a{i}]")
    if vo_files:
        fc.append("".join(f"[a{i}]" for i in range(1, len(vo_files)+1)) + f"amix=inputs={len(vo_files)}:normalize=0[aout]")
        cmd += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[aout]", "-c:a", "aac"]
    else:
        cmd += ["-an"]
    if vf: cmd += ["-vf", ",".join(vf)]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "23", "-pix_fmt", "yuv420p", "-r", "30", "-t", f"{total:.3f}", out]
    subprocess.run(cmd, check=True)
    json.dump({"seconds": round(total, 2), "phrases": phrases, "voice": use_vo}, open(os.path.join(rdir, "render.json"), "w"), indent=2)
    print(f"filmed {out} ({total:.1f}s, {len(phrases)} phrases, fps={fps}, voice={'yes' if use_vo else 'no'})")


if __name__ == "__main__":
    main()
