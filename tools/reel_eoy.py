"""JOMO end-of-year hangout reel, v2 (Video Producer + Designer). 9:16, 30 fps, footage-led.
Run: python3 reel_eoy.py <media_dir> <out.mp4>
<media_dir> holds videos/ and photos/ (kept out of the repo until consent is on record).
Steps: 1) cut and grade each clip with ffmpeg, 2) write one HTML page with the titles, photo scenes and end card,
3) render_video.js turns that page into a transparent overlay, 4) ffmpeg lays it over the footage."""
import subprocess, sys, os, glob
from build import *
from dec_options import FONTS

M, OUTV = sys.argv[1], sys.argv[2]
V, PH, WK = f"{M}/videos", f"{M}/photos", f"{M}/work"
os.makedirs(WK, exist_ok=True)
LOGO = f"file://{ROOT.parent}/assets/logos/jomo-logo-light.png"
LOGO_D = f"file://{ROOT.parent}/assets/logos/jomo-logo.png"
W, H, FPS = 1080, 1920, 30

# kind, source, start (s), length (s), text (line 1, line 2) or None, extra
T = [
 ("clip",  "v-135415.mp4", 16.6, 2.6, ("title",), None),
 ("clip",  "hangout-main.mov", 4.0, 1.3, None, None),
 ("clip",  "v-135415.mp4", 0.3, 1.3, None, None),
 ("clip",  "v-135415.mp4", 27.2, 1.7, ("Good", "people."), None),
 ("clip",  "hangout-main.mov", 10.0, 1.3, None, None),
 ("photo", "p3-bench-s.jpg", 0, 0.9, None, ("38% 50%", 1.08, 1.16, "50% 45%")),
 ("clip",  "v-152136.mp4", 0.4, 1.8, ("Good", "food."), None),
 ("photo", "p4-food-s.jpg", 0, 0.9, None, ("45% 0%", 1.22, 1.12, "45% 30%")),
 ("wide",  "v-151456.mp4", 1.6, 1.9, ("Good", "energy."), 700),
 ("clip",  "v-143901.mp4", 68.4, 1.3, None, None),
 ("clip",  "v-143901.mp4", 28.0, 1.2, None, None),
 ("wide",  "v-151456.mp4", 21.6, 1.4, None, 620),
 ("clip",  "hangout-main.mov", 54.4, 1.8, ("2026,", "that&rsquo;s a wrap."), None),
 ("clip",  "hangout-main.mov", 36.0, 1.2, None, None),
 ("end",   None, 0, 3.2, None, None),
]
D = sum(x[3] for x in T)
GRADE = "eq=contrast=1.06:saturation=1.14"

# ---- 1. footage base ----
parts = []
for i, (kind, src, ss, dur, txt, ex) in enumerate(T):
    out = f"{WK}/c{i:02d}.mp4"; parts.append(out)
    n = round(dur * FPS)
    if kind == "clip":
        vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},{GRADE}"
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-ss", str(ss), "-i", f"{V}/{src}", "-frames:v", str(n), "-vf", vf]
    elif kind == "wide":  # landscape clip: 4:5 crop over a blurred fill of itself
        vf = (f"fps={FPS},{GRADE},split[a][b];[a]scale=-2:{H},crop={W}:{H},gblur=sigma=28,eq=brightness=-0.12[bg];"
              f"[b]crop=864:1080:{ex}:0,scale={W}:1350[fg];[bg][fg]overlay=0:285")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-ss", str(ss), "-i", f"{V}/{src}", "-frames:v", str(n), "-filter_complex", vf]
    else:  # photo and end scenes are drawn in the overlay; the base is black
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"color=c=black:s={W}x{H}:r={FPS}", "-frames:v", str(n)]
    subprocess.run(cmd + ["-an", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", out], check=True)
open(f"{WK}/list.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{WK}/list.txt", "-c", "copy", f"{WK}/base.mp4"], check=True)

# ---- 2. overlay page ----
css, body, t = "", "", 0.0
def pct(x): return f"{max(0, min(100, x / D * 100)):.3f}%"
for i, (kind, src, ss, dur, txt, ex) in enumerate(T):
    s, e = t, t + dur
    css += f"@keyframes v{i}{{0%,{pct(s-.001)}{{opacity:0}}{pct(s)},{pct(e-.001)}{{opacity:1}}{pct(e)},100%{{opacity:0}}}}\n.sc{i}{{animation:v{i} {D}s linear both}}\n"
    def anim(name, delay, d=.45, ease="cubic-bezier(.2,.9,.2,1)"):
        return f"animation:{name} {d}s {ease} {s+delay:.2f}s both"
    chrome = f"""<img src="{LOGO}" style="position:absolute;left:70px;top:230px;height:64px">
 <div style="position:absolute;right:70px;top:250px" class="eyebrow"><span style="color:{OFF};font-size:22px">EOY hangout &middot; 2026</span></div>"""
    shade = f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,24,22,.45) 0%,rgba(20,24,22,0) 22%,rgba(20,24,22,0) 55%,rgba(20,24,22,.85) 100%)"></div>'
    inner, bg = "", "transparent"
    if kind == "photo":
        pos, z0, z1, origin = ex
        css += f"@keyframes z{i}{{from{{transform:scale({z0})}}to{{transform:scale({z1})}}}}\n"
        inner = f"""<div style="position:absolute;inset:0;background:url('file://{PH}/{src}') {pos}/cover;transform-origin:{origin};animation:z{i} {dur}s linear {s:.2f}s both"></div>
 <div style="position:absolute;inset:0;border:26px solid {OFF}"></div>{chrome}"""
        bg = INK
    elif kind == "end":
        inner = f"""<div class="grain"></div>
 <div style="position:absolute;left:90px;right:90px;top:520px">
  <div class="eyebrow" style="color:{INK};font-size:30px;opacity:.75;{anim('up', .1)}">From all of us at JOMO</div>
  <div class="serif" style="font-size:220px;color:{INK};margin-top:36px;{anim('up', .2)}">Thank you,</div>
  <div class="serif" style="font-size:220px;font-style:italic;color:{INK};{anim('up', .35)}">team.</div>
  <div style="height:4px;background:{INK};margin-top:50px;{anim('grow', .6, .7)}"></div>
  <div class="sans" style="font-size:54px;font-weight:700;color:{INK};margin-top:50px;{anim('up', .8)}">See you in 2027. 🌱</div>
 </div>
 <img src="{LOGO_D}" style="position:absolute;left:90px;bottom:330px;height:110px;{anim('up', 1.0)}">
 <div class="eyebrow" style="position:absolute;right:90px;bottom:366px;color:{INK};{anim('up', 1.1)}">@jomoclimate</div>"""
        bg = LIME
    elif txt and txt[0] == "title":
        inner = f"""{shade}<div style="position:absolute;inset:0;background:rgba(20,24,22,.25)"></div>
 <img src="{LOGO}" style="position:absolute;left:70px;top:230px;height:84px;{anim('up', .05)}">
 <div style="position:absolute;left:70px;right:70px;bottom:300px">
  <div class="eyebrow" style="color:{LIME};font-size:30px;{anim('up', .15)}">End of year &middot; 2026</div>
  <div class="serif" style="font-size:215px;color:{OFF};margin-top:30px;{anim('up', .25)}">The JOMO</div>
  <div class="serif" style="font-size:215px;font-style:italic;color:{LIME};{anim('up', .4)}">hangout.</div>
 </div>"""
    elif txt:
        big = 200 if len(txt[1]) < 12 else 150
        inner = f"""{shade}<div style="position:absolute;inset:0;background:{LIME};{anim('flashout', 0, .3, 'ease-out')}"></div>{chrome}
 <div style="position:absolute;left:70px;right:70px;bottom:290px">
  <div class="serif" style="font-size:{big}px;color:{OFF};{anim('up', .08)}">{txt[0]}</div>
  <div class="serif" style="font-size:{big}px;font-style:italic;color:{LIME};{anim('up', .2)}">{txt[1]}</div>
 </div>"""
    else:
        inner = f"""<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,24,22,.45) 0%,rgba(20,24,22,0) 22%)"></div>{chrome}"""
    body += f'<div class="sc sc{i}" style="background:{bg}">{inner}</div>\n'
    t = e

html = f"""<!doctype html><html><head><meta charset="utf-8"><style>:root{{--w:{W}px;--h:{H}px}}{CSS}</style>{FONTS}<style>
html,body{{background:transparent}}
.sc{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:hidden;opacity:0}}
.serif{{line-height:.9;text-shadow:0 4px 30px rgba(0,0,0,.35)}}
@keyframes up{{from{{opacity:0;transform:translateY(70px)}}to{{opacity:1;transform:none}}}}
@keyframes grow{{from{{width:0}}to{{width:240px}}}}
@keyframes flashout{{from{{opacity:.85}}to{{opacity:0}}}}
{css}</style></head><body data-duration="{D}">{body}</body></html>"""
write("reel-eoy", html)

# ---- 3 and 4. overlay, then composite ----
subprocess.run(["node", str(ROOT / "render_video.js"), str(OUT / "reel-eoy.html"), f"{WK}/overlay.mov", str(D), str(FPS)], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{WK}/base.mp4", "-i", f"{WK}/overlay.mov", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
    "-filter_complex", "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]", "-map", "[v]", "-map", "2:a", "-shortest",
    "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", OUTV], check=True)
print("reel written", round(D, 1), "s ->", OUTV)
