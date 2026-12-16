#!/usr/bin/env python3
"""Voice a reel script with ElevenLabs and save word timings.

  python scripts/voice.py reels/<slug>

Reads reels/<slug>/vo_script.json (beats with "vo"), writes vo.mp3 (one take of the
whole script, so the read flows) and words.json [[word, start, end], ...].
Needs ELEVENLABS_API_KEY and ELEVENLABS_VOICE_ID.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_reel import tts, EL_KEY, EL_VOICE, ROOT

d = os.path.join(ROOT, sys.argv[1])
if not (EL_KEY and EL_VOICE):
    sys.exit("ELEVENLABS_API_KEY / ELEVENLABS_VOICE_ID not set in repo secrets")
s = json.load(open(os.path.join(d, "vo_script.json")))
text = " ".join(b["vo"] for b in s["beats"])
words = tts(text, os.path.join(d, "vo.mp3"))
json.dump(words, open(os.path.join(d, "words.json"), "w"))
print(f"voiced {len(words)} words, {words[-1][2]:.1f}s")
