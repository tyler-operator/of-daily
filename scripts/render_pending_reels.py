#!/usr/bin/env python3
"""Render every queue entry with media_type REELS and status "script",
then set it to "ready" with its video path. Run by the render-reels Action."""
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
QUEUE = os.path.join(ROOT, "queue.json")

with open(QUEUE) as f:
    queue = json.load(f)

done = 0
for e in queue["posts"]:
    if e.get("media_type") != "REELS" or e.get("status") != "script":
        continue
    rdir = os.path.join("reels", e["slug"])
    print(f"rendering {e['slug']}")
    _sc = json.load(open(os.path.join(ROOT, rdir, "script.json")))
    script = "film_scenes.py" if _sc.get("renderer") == "film_scenes" else "film_ladder.py" if _sc.get("renderer") == "film_ladder" else ("film_reel.py" if any(b.get("hero") or b.get("scene") for b in _sc["beats"]) else "render_reel.py")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", script), rdir])
    if r.returncode != 0:
        print(f"::error::render failed for {e['slug']}")
        continue
    with open(os.path.join(ROOT, rdir, "render.json")) as f:
        info = json.load(f)
    e["video"] = info["video"]
    e["seconds"] = info["seconds"]
    e["voice"] = info["voice"]
    e["status"] = "ready"
    done += 1

with open(QUEUE, "w") as f:
    json.dump(queue, f, indent=2)
    f.write("\n")
print(f"rendered {done} reel(s)")
