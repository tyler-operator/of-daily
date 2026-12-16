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

import re
def _t(x):
    h=int(x//3600); m=int(x%3600//60); sec=x%60; return f"{h}:{m:02d}:{sec:05.2f}"
def write_ladder_captions(words, path, late_from=None, top=False):
    # chunks of up to 4 words, shown together; active word mint; numbers big. Sits under the chart.
    head=("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\n"
      "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
      "Style: Cap,Space Grotesk,64,&H00ECF0F1,&H00ECF0F1,&H00222A0C,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,5,80,80,0,1\n\n"
      "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur)==4 or w[0].rstrip().endswith(('.', ',', '?', '!')): chunks.append(cur); cur=[]
    if cur: chunks.append(cur)
    lines=[]
    for ch in chunks:
        for k,(w,s,e) in enumerate(ch):
            parts=[]
            for j,(w2,_,_) in enumerate(ch):
                big=bool(re.search(r"[\d$%]", w2))
                col="&H00A0F04F&" if j==k else "&H00ECF0F1&"
                parts.append("{\\c"+col+(("\\fs72" if big else "\\fs48") if top else ("\\fs96" if big else "\\fs64"))+"}"+w2.upper())
            end = e
            py = 150 if top else (1250 if (late_from is not None and s >= late_from) else 1560)
            lines.append(f"Dialogue: 0,{_t(s)},{_t(end)},Cap,,0,0,0,,{{\\pos(540,{py})}}"+" ".join(parts))
    open(path,"w").write(head+"\n".join(lines)+"\n")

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
        dur = CHART * 0.4 + vo_len + 0.4
        words_all += [(w, t + CHART * 0.4 + s, t + CHART * 0.4 + e) for w, s, e in words]
        cues = {}
        norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
        wn = [norm(w) for w, _, _ in words]
        for c in b.get("cues", []):
            tgt = [norm(x) for x in c["on"].split()]
            idx = next((k for k in range(len(wn)) if wn[k:k+len(tgt)] == tgt), None)
            if idx is None: print("cue not found:", c["on"]); idx = 0
            cues[c["id"]] = round(t + CHART * 0.4 + words[idx][1], 3)
        tl.append({"start": round(t, 3), "dur": round(dur, 3), "vo": round(vo_len, 3), "cues": cues}); t += dur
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
    ass = os.path.join(work, "captions.ass"); write_ladder_captions(words_all, ass, late_from=tl[-1]["start"])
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
