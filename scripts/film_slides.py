#!/usr/bin/env python3
"""Film a voiced reel from rendered carousel slides, every visual on its word.

  python scripts/film_slides.py reels/<slug> <slides_dir> [--review]

reels/<slug>/vo_script.json  beats: {"vo", "cues": [{"on": "<first words>", "slide": n,
                                     "show": [ymin, ymax], "xmin"?, "xmax"?}]}
reels/<slug>/words.json      [[word, start, end]] from scripts/voice.py (ElevenLabs).
                              Missing -> estimated at 2.7 words/sec, video marked voice:false.
reels/<slug>/vo.mp3          muxed at LEAD seconds.
<slides_dir>/r<n>.html       the carousel slides (1080x1350), from of-industry-carousel.

On a cue, every slide element whose top falls in [ymin, ymax) (and left in [xmin, xmax))
builds in: fade and rise, lines draw, big numbers count up. Kicker, page number and
header build when the slide arrives. Slides change with a 0.4s slide-up that starts on
the cue word. Captions sit in the top band, 3 to 4 words, current word mint.
Mastering: 1080x1920, 30 fps, H.264 crf 21, voice loudnorm to -14 LUFS, AAC 160k.
"""
import json, os, re, sys, subprocess, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS, W, H, TOP, LEAD, TAIL, X = 30, 1080, 1920, 285, 0.35, 1.2, 0.4
norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())

JS = r"""
window.prep=function(top){
  document.documentElement.style.background='#0c2a22';
  document.documentElement.style.height='1920px';
  document.body.style.transform=`translateY(${top}px)`;
  const keep=e=>!['SCRIPT','STYLE'].includes(e.tagName)&&getComputedStyle(e).display!='none';
  window.EL=[...document.body.children].filter(keep);
  EL.forEach(e=>{const r=e.getBoundingClientRect();e._y=r.top-top;e._x=r.left;e._t0=1e9;e._b=e.style.transform||''});
  window.LN=[...document.querySelectorAll('svg path,svg line,svg polyline')].filter(p=>{const s=getComputedStyle(p).stroke;return s&&s!='none'}).map(p=>{let L=0;try{L=p.getTotalLength()}catch(e){};p.style.strokeDasharray=L;p._L=L;let a=p;while(a.parentElement!=document.body)a=a.parentElement;p._own=a;return p});
  const re=/^([+$~]*)([\d,]+(?:\.\d+)?)([KMBx%+]*)$/;const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let t;window.CU=[];
  while(t=w.nextNode()){const s=t.textContent.trim(),m=s.match(re);if(!m)continue;if(parseFloat(getComputedStyle(t.parentElement).fontSize)<46)continue;
    let a=t.parentElement;while(a.parentElement!=document.body)a=a.parentElement;
    CU.push({t,a,pre:m[1],v:parseFloat(m[2].replace(/,/g,'')),suf:m[3],dec:(m[2].split('.')[1]||'').length,comma:m[2].includes(',')})}
  const cap=document.createElement('div');cap.id='cap';cap.style.cssText='position:absolute;left:60px;right:60px;top:95px;height:170px;display:flex;align-items:center;justify-content:center;text-align:center;font-family:SG;font-weight:500;font-size:54px;line-height:1.1;color:#f4f1ea;letter-spacing:-0.5px';
  document.documentElement.appendChild(cap);
};
window.pulse=function(t0,band){EL.filter(e=>e._y>=band[0]&&e._y<band[1]&&e._x>=band[2]&&e._x<band[3]).forEach(e=>{(e._pl=e._pl||[]).push(t0)})};
window.cue=function(t0,band,always){ // schedule a build
  const pick=EL.filter(e=>always?e._y<330:(e._y>=band[0]&&e._y<band[1]&&e._x>=(band[2]??-1)&&e._x<(band[3]??1e4))).filter(e=>e._t0>1e8);
  pick.sort((a,b)=>(a._y-b._y)||(a._x-b._x));
  const step=Math.min(0.06,0.9/Math.max(pick.length,1));pick.forEach((e,i)=>e._t0=t0+i*step);
};
const ease=p=>p<0?0:p>1?1:1-Math.pow(1-p,3);
window.setT=function(t,capHtml){
  EL.forEach(e=>{const p=ease((t-e._t0)/0.4);e.style.opacity=p;let sc=1;(e._pl||[]).forEach(p0=>{const q=(t-p0)/0.7;if(q>0&&q<1)sc=Math.max(sc,1+0.12*Math.sin(Math.PI*q))});e.style.transform=e._b+` translateY(${(1-p)*24}px) scale(${sc})`;e.style.transformOrigin='left center'});
  LN.forEach(l=>{const p=ease((t-l._own._t0-0.05)/0.8);l.style.strokeDashoffset=l._L*(1-p)});
  CU.forEach(c=>{const p=ease((t-c.a._t0)/0.9);let s=(c.v*p).toFixed(c.dec);if(c.comma)s=Number(s).toLocaleString('en-US',{minimumFractionDigits:c.dec,maximumFractionDigits:c.dec});c.t.textContent=c.pre+s+c.suf});
  document.getElementById('cap').innerHTML='<div>'+capHtml+'</div>';
};
"""

def word_times(rdir, beats):
    wf = os.path.join(rdir, "words.json")
    if os.path.exists(wf):
        return [tuple(w) for w in json.load(open(wf))], True
    out, t = [], 0.0
    for b in beats:
        for w in b["vo"].split():
            d = 0.37 * (1.6 if w[-1] in ".?!" else 1.0); out.append((w, t, t + d * 0.85)); t += d
    return out, False

def main():
    rdir = os.path.join(ROOT, sys.argv[1]); sdir = sys.argv[2]; slug = os.path.basename(rdir.rstrip("/"))
    s = json.load(open(os.path.join(rdir, "vo_script.json"))); beats = s["beats"]
    words, voiced = word_times(rdir, beats)
    words = [(w, a + LEAD, b + LEAD) for w, a, b in words]
    total = words[-1][2] + TAIL
    # resolve cues to times, beat by beat
    cues, wi = [], 0
    for b in beats:
        n = len(b["vo"].split()); seg = words[wi:wi + n]; wn = [norm(w) for w, _, _ in seg]
        for c in b["cues"]:
            tgt = [norm(x) for x in c["on"].split()]
            k = next((j for j in range(len(wn)) if wn[j:j + len(tgt)] == tgt), None)
            if k is None: sys.exit(f"cue word not found: {c['on']}")
            cues.append(dict(c, t=seg[k][1]))
        wi += n
    cues[0]["t"] = 0.0
    # slide segments
    segs = []
    for c in cues:
        if not segs or segs[-1]["slide"] != c["slide"]: segs.append({"slide": c["slide"], "t0": c["t"], "cues": []})
        segs[-1]["cues"].append(c)
    for i, g in enumerate(segs): g["t1"] = segs[i + 1]["t0"] if i + 1 < len(segs) else total
    # captions: chunks of up to 4 words, break on punctuation
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 4 or w[0][-1] in ".,?!": chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    def cap_at(t):
        for ch in chunks:
            if ch[0][1] - 0.05 <= t < (ch[-1][2] + 0.25):
                out = []
                for w, a, b in ch:
                    col = "#52F5A0" if a <= t < b + 0.08 else "#f4f1ea"
                    big = "font-size:64px;" if re.search(r"[\d$%]", w) else ""
                    out.append(f'<span style="color:{col};{big}">{w}</span>')
                return " ".join(out)
        return ""
    from playwright.sync_api import sync_playwright
    work = os.path.join(rdir, "_work"); shutil.rmtree(work, ignore_errors=True); os.makedirs(work)
    clips = []
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={"width": W, "height": H})
        for i, g in enumerate(segs):
            pg.goto(f"file://{os.path.abspath(sdir)}/r{g['slide']}.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            pg.add_script_tag(content=JS); pg.evaluate(f"prep({TOP})")
            pg.evaluate(f"cue(0,null,true)")
            for c in g["cues"]:
                band = [c["show"][0], c["show"][1], c.get("xmin", -1), c.get("xmax", 10000)]
                fn = "pulse" if c.get("pulse") else "cue"
                pg.evaluate(f"{fn}({max(c['t'] - g['t0'], 0.15)},{json.dumps(band)}" + (")" if fn == "pulse" else ",false)"))
            L = (g["t1"] - g["t0"]) + (X if i + 1 < len(segs) else 0)
            fd = os.path.join(work, f"s{i:02d}"); os.makedirs(fd)
            for k in range(int(round(L * FPS))):
                lt = k / FPS
                pg.evaluate("([t,c])=>setT(t,c)", [lt, cap_at(g["t0"] + lt)])
                pg.screenshot(path=f"{fd}/f{k:04d}.jpg", type="jpeg", quality=90)
            c = os.path.join(work, f"s{i:02d}.mp4"); clips.append((c, g["t1"] - g["t0"]))
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{fd}/f%04d.jpg",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", c], check=True)
        br.close()
    out = os.path.join(rdir, f"{slug}.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for c, _ in clips: cmd += ["-i", c]
    fc, prev, off = [], "[0:v]", 0.0
    for j in range(1, len(clips)):
        off += clips[j - 1][1]
        fc.append(f"{prev}[{j}:v]xfade=transition=slideup:duration={X}:offset={off:.3f}[v{j}]"); prev = f"[v{j}]"
    mp3 = os.path.join(rdir, "vo.mp3")
    if voiced and os.path.exists(mp3):
        cmd += ["-i", mp3]; a = len(clips)
        fc.append(f"[{a}:a]adelay={int(LEAD*1000)}|{int(LEAD*1000)},loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
        maps = ["-map", prev, "-map", "[aout]", "-c:a", "aac", "-b:a", "160k"]
    else:
        maps = ["-map", prev, "-an"]
    cmd += ["-filter_complex", ";".join(fc)] + maps + ["-c:v", "libx264", "-preset", "medium", "-crf", "21",
            "-pix_fmt", "yuv420p", "-r", str(FPS), "-t", f"{total:.3f}", "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    json.dump({"seconds": round(total, 2), "voice": voiced, "cues": [{k: c[k] for k in ("on", "slide", "t")} for c in cues]},
              open(os.path.join(rdir, "render.json"), "w"), indent=1)
    print(f"filmed {out} ({total:.1f}s, {len(cues)} cues, {len(segs)} slides, voice={voiced})")

if __name__ == "__main__":
    main()
