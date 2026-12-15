#!/usr/bin/env python3
"""
Render one reel from reels/<slug>/script.json.

  python scripts/render_reel.py reels/011-wire-rope-cost

Pipeline, per beat:
  still  : render/reel_still.html filled from the beat -> PNG 1080x1920 (Chromium)
  voice  : ElevenLabs text-to-speech with timestamps (skipped without a key;
           beat length then comes from word count at 2.6 words/sec)
  video  : ffmpeg, slow push-in on each still, crossfades, word-timed captions,
           optional music bed, H.264 1080x1920 30fps AAC

Writes reels/<slug>/<slug>.mp4 and reels/<slug>/render.json (durations, words).

script.json:
{
  "title": "What a bucket tooth costs per hour",
  "caption": "reels/011-x/caption.txt",
  "music": "assets/music/bed-01.mp3",          optional
  "theme": "dark",                            dark | light
  "beats": [
    {"vo": "A bucket tooth on a 50 tonne excavator lasts about 300 hours.",
     "kicker": "Ground engaging tools",
     "number": "300", "unit": "hrs",
     "headline": "One tooth. 300 hours.",
     "body": "",
     "source": "Operators Fund model, ISED 2025"}
  ]
}
Any still field may be omitted. Each beat is one still.

Env: ELEVENLABS_API_KEY, ELEVENLABS_VOICE_ID (optional, no VO without them)
"""
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "render", "reel_still.html")
W, H, FPS = 1080, 1920, 30
PAD_BEFORE, PAD_AFTER, XFADE = 0.25, 0.55, 0.35
WPS = 2.6                                    # words per second without VO
EL_KEY = os.environ.get("ELEVENLABS_API_KEY", "")
EL_VOICE = os.environ.get("ELEVENLABS_VOICE_ID", "")


def esc(s):
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def still_html(beat, theme):
    art, label = "", ""
    if beat.get("scene"):
        theme = theme + " scene"
        art = (f'<div class="art" style="background-image:url(file://{os.path.join(ROOT, beat["scene"])})"></div>'
               '<div class="shade"></div>')
    if beat.get("label"):
        label = f'<div class="label">{esc(beat["label"])}</div>'
    kicker = f'<div class="kicker">{esc(beat.get("kicker"))}</div>' if beat.get("kicker") else ""
    number = ""
    if beat.get("number"):
        unit = f' <small>{esc(beat.get("unit"))}</small>' if beat.get("unit") else ""
        number = f'<div class="number">{esc(beat["number"])}{unit}</div>'
    headline = f'<div class="headline">{esc(beat.get("headline"))}</div>' if beat.get("headline") else ""
    body = f'<div class="body">{esc(beat.get("body"))}</div>' if beat.get("body") else ""
    with open(TEMPLATE) as f:
        html = f.read()
    return (html.replace("{{theme}}", theme).replace("{{kicker}}", kicker)
            .replace("{{number}}", number).replace("{{headline}}", headline)
            .replace("{{body}}", body).replace("{{source}}", esc(beat.get("source")))
            .replace("{{art}}", art).replace("{{label}}", label))


def render_stills(beats, theme, outdir):
    from playwright.sync_api import sync_playwright
    paths = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        for i, beat in enumerate(beats, 1):
            if beat.get("still"):                 # pre-made still (e.g. a carousel slide padded to 9:16)
                paths.append(os.path.join(ROOT, beat["still"])); continue
            hp = os.path.join(outdir, f"still_{i:02d}.html")
            png = os.path.join(outdir, f"still_{i:02d}.png")
            with open(hp, "w") as f:
                f.write(still_html(beat, theme))
            pg.goto("file://" + hp)
            pg.wait_for_timeout(600)              # fonts
            pg.screenshot(path=png)
            os.remove(hp)
            paths.append(png)
        b.close()
    return paths


def tts(text, out_mp3):
    """ElevenLabs with character timestamps -> list of (word, start, end)."""
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{EL_VOICE}/with-timestamps"
    body = json.dumps({"text": text, "model_id": "eleven_multilingual_v2",
                       "voice_settings": {"stability": 0.5, "similarity_boost": 0.8}}).encode()
    req = urllib.request.Request(url, data=body, method="POST",
                                 headers={"xi-api-key": EL_KEY, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        res = json.loads(r.read())
    import base64
    with open(out_mp3, "wb") as f:
        f.write(base64.b64decode(res["audio_base64"]))
    al = res["alignment"]
    chars, starts, ends = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    words, cur, s0 = [], "", None
    for c, s, e in zip(chars, starts, ends):
        if c.isspace():
            if cur:
                words.append((cur, s0, prev_e)); cur, s0 = "", None
        else:
            if s0 is None: s0 = s
            cur += c; prev_e = e
    if cur:
        words.append((cur, s0, prev_e))
    return words


def fake_words(text, start=0.0):
    ws = text.split()
    dur = max(1.6, len(ws) / WPS)
    step = dur / max(1, len(ws))
    return [(w, start + i * step, start + (i + 1) * step) for i, w in enumerate(ws)], dur


def ass_time(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def write_captions(all_words, path):
    """Groups of up to 3 words, big centred captions near the lower third."""
    head = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n\n"
            "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
            "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
            "Style: Cap,Space Grotesk,78,&H00FFFFFF,&H00FFFFFF,&H00221C0C,&H80000000,-1,0,0,0,100,100,0,0,1,5,0,2,80,80,300,1\n\n"
            "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    lines = []
    i = 0
    while i < len(all_words):
        grp = all_words[i:i + 3]
        for k, (w, s, e) in enumerate(grp):
            end = grp[k + 1][1] if k + 1 < len(grp) else e
            parts = []
            for j, (w2, _, _) in enumerate(grp):
                t = w2.upper()
                parts.append("{\\c&HA0F04F&\\b1}" + t + "{\\c&HFFFFFF&\\b1}" if j == k else "{\\alpha&H40&}" + t + "{\\alpha&H00&}")
            lines.append(f"Dialogue: 0,{ass_time(s)},{ass_time(end)},Cap,,0,0,0,,{' '.join(parts)}")
        i += 3
    with open(path, "w") as f:
        f.write(head + "\n".join(lines) + "\n")


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: render_reel.py reels/<slug>")
    rdir = os.path.join(ROOT, sys.argv[1])
    slug = os.path.basename(rdir.rstrip("/"))
    with open(os.path.join(rdir, "script.json")) as f:
        script = json.load(f)
    beats = script["beats"]
    theme = script.get("theme", "dark")
    work = os.path.join(rdir, "_work")
    os.makedirs(work, exist_ok=True)

    stills = render_stills(beats, theme, work)

    # voice, per beat, then timing. A beat's start on the timeline is the sum of
    # the earlier beats minus one crossfade each.
    use_vo = bool(EL_KEY and EL_VOICE)
    beat_words, durations, vo_files = [], [], []
    for i, beat in enumerate(beats, 1):
        if use_vo:
            mp3 = os.path.join(work, f"vo_{i:02d}.mp3")
            words = tts(beat["vo"], mp3)
            vo_len = words[-1][2] if words else 1.0
            vo_files.append(mp3)
        else:
            words, vo_len = fake_words(beat["vo"])
            vo_files.append(None)
        beat_words.append(words)
        durations.append(PAD_BEFORE + vo_len + PAD_AFTER)
    starts, acc = [], 0.0
    for d in durations:
        starts.append(acc); acc += d - XFADE
    total = acc + XFADE
    all_words = [(w, st + PAD_BEFORE + s, st + PAD_BEFORE + e)
                 for st, words in zip(starts, beat_words) for w, s, e in words]

    # video: one push-in clip per still, then an xfade chain
    clips = []
    for i, (png, d) in enumerate(zip(stills, durations), 1):
        clip = os.path.join(work, f"clip_{i:02d}.mp4")
        frames = int(d * FPS)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png,
                        "-vf", f"scale=1188:2112,zoompan=z='1.0+0.0008*on':d={frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps={FPS},format=yuv420p",
                        "-t", f"{d:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", clip], check=True)
        clips.append(clip)
    if len(clips) == 1:
        joined = clips[0]
    else:
        joined = os.path.join(work, "joined.mp4")
        inputs = sum([["-i", c] for c in clips], [])
        fc, prev = [], "[0:v]"
        for i in range(1, len(clips)):
            out_lbl = f"[v{i}]" if i < len(clips) - 1 else "[vout]"
            fc.append(f"{prev}[{i}:v]xfade=transition=fade:duration={XFADE}:offset={starts[i]:.3f}{out_lbl}")
            prev = out_lbl
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(fc),
                        "-map", "[vout]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", joined], check=True)

    # audio and captions
    ass = os.path.join(work, "captions.ass")
    write_captions(all_words, ass)
    out = os.path.join(rdir, f"{slug}.mp4")
    music = script.get("music")
    music = os.path.join(ROOT, music) if music and os.path.exists(os.path.join(ROOT, music)) else None

    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", joined]
    fc, amix_in, n = [], [], 1
    for st, mp3 in zip(starts, vo_files):
        if not mp3:
            continue
        cmd += ["-i", mp3]
        ms = int((st + PAD_BEFORE) * 1000)
        fc.append(f"[{n}:a]adelay={ms}|{ms}[a{n}]"); amix_in.append(f"[a{n}]"); n += 1
    if music:
        cmd += ["-stream_loop", "-1", "-i", music]
        fc.append(f"[{n}:a]volume={'0.12' if use_vo else '0.35'},afade=t=out:st={max(0, total - 1.5):.2f}:d=1.5[m]")
        amix_in.append("[m]"); n += 1
    if not amix_in:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
        fc.append(f"[{n}:a]anull[aout]")
    else:
        fc.append(f"{''.join(amix_in)}amix=inputs={len(amix_in)}:normalize=0:duration=first[aout]")
    fc.append(f"[0:v]ass={ass}[vout]")
    cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]",
            "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)

    with open(os.path.join(rdir, "render.json"), "w") as f:
        json.dump({"slug": slug, "seconds": round(total, 2), "beats": len(beats), "voice": use_vo,
                   "words": len(all_words), "video": os.path.relpath(out, ROOT)}, f, indent=2)
    shutil.rmtree(work, ignore_errors=True)
    print(f"rendered {out} ({total:.1f}s, {len(beats)} beats, voice={'yes' if use_vo else 'no'})")


if __name__ == "__main__":
    main()
