#!/usr/bin/env python3
"""
Film a carousel-ladder reel from render/ladder.html.

  python scripts/film_ladder.py reels/<slug>

script.json beats: [{"vo": "..."}] one per slide (10). Beat length = VO length
(ElevenLabs when keys exist, else 2.6 words/sec) + 1.2s chart time. Slides
travel upward between beats; charts draw in; captions are word-timed.
"""
import json, os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_reel import tts, fake_words, write_captions, EL_KEY, EL_VOICE, ROOT, W, H, FPS

PAGE = os.path.join(ROOT, "render", "ladder.html")
CHART = 1.2


def main():
    rdir = os.path.join(ROOT, sys.argv[1]); slug = os.path.basename(rdir.rstrip("/"))
    script = json.load(open(os.path.join(rdir, "script.json")))
    beats = script["beats"]; work = os.path.join(rdir, "_work"); os.makedirs(work, exist_ok=True)
    use_vo = bool(EL_KEY and EL_VOICE)
    tl, words_all, vo_files, t = [], [], [], 0.0
    for i, b in enumerate(beats, 1):
        if use_vo:
            mp3 = os.path.join(work, f"vo_{i:02d}.mp3"); words = tts(b["vo"], mp3); vo_files.append((t + CHART * 0.4, mp3))
            vo_len = words[-1][2]
        else:
            words, vo_len = fake_words(b["vo"])
        dur = CHART * 0.4 + vo_len + 0.6
        words_all += [(w, t + CHART * 0.4 + s, t + CHART * 0.4 + e) for w, s, e in words]
        tl.append({"start": round(t, 3), "dur": round(dur, 3)}); t += dur
    total = t
    from playwright.sync_api import sync_playwright
    fdir = os.path.join(work, "frames"); os.makedirs(fdir, exist_ok=True)
    for f in os.listdir(fdir): os.remove(os.path.join(fdir, f))
    n = int(total * FPS)
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={"width": W, "height": H})
        pg.goto("file://" + PAGE); pg.wait_for_timeout(500)
        pg.evaluate("tl => window.TL = tl", tl)
        for k in range(n):
            pg.evaluate("t => window.setT(t)", k / FPS)
            pg.screenshot(path=os.path.join(fdir, f"f{k:05d}.jpg"), type="jpeg", quality=88)
        br.close()
    ass = os.path.join(work, "captions.ass"); write_captions(words_all, ass)
    _a=open(ass).read(); open(ass,'w').write(_a.replace(',2,80,80,300,1',',2,80,80,150,1'))
    out = os.path.join(rdir, f"{slug}.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(fdir, "f%05d.jpg")]
    fc = []
    for i, (st, mp3) in enumerate(vo_files, 1):
        cmd += ["-i", mp3]; fc.append(f"[{i}:a]adelay={int(st*1000)}|{int(st*1000)}[a{i}]")
    vf = f"ass={ass}"
    if vo_files:
        fc.append("".join(f"[a{i}]" for i in range(1, len(vo_files)+1)) + f"amix=inputs={len(vo_files)}:normalize=0[aout]")
        cmd += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[aout]", "-vf", vf, "-c:a", "aac"]
    else:
        cmd += ["-vf", vf, "-an"]
    cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "23", "-pix_fmt", "yuv420p", "-t", f"{total:.3f}", out]
    subprocess.run(cmd, check=True)
    json.dump({"seconds": round(total, 2), "beats": tl, "voice": use_vo}, open(os.path.join(rdir, "render.json"), "w"), indent=2)
    print(f"filmed {out} ({total:.1f}s, {len(beats)} beats, voice={'yes' if use_vo else 'no'})")


if __name__ == "__main__":
    main()
