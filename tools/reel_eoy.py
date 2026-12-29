"""JOMO end-of-year hangout reel (Video Producer + Designer). 9:16, 30 fps.
Run: python3 reel_eoy.py <photos_dir> && node render_video.js html/reel-eoy.html <out.mp4> <seconds>
One HTML page with CSS animations; render_video.js steps the animation clock frame by frame."""
import sys
from build import *
from dec_options import FONTS, NOISE

PH = sys.argv[1]
LOGO = f"file://{ROOT.parent}/assets/logos/jomo-logo-light.png"
LOGO_D = f"file://{ROOT.parent}/assets/logos/jomo-logo.png"
W, H = 1080, 1920

# (kind, seconds, payload)
SCENES = [
    ("title", 2.6, None),
    ("photo", 2.6, ("p3-bench-s.jpg", "38% 50%", 1.06, 1.18, "50% 45%", "Good", "people.")),
    ("photo", 2.6, ("p4-food-s.jpg", "45% 0%", 1.22, 1.10, "45% 30%", "Good", "food.")),
    ("photo", 2.6, ("p1-table-s.jpg", "55% 0%", 1.68, 1.80, "55% 18%", "Good", "energy.")),
    ("flash", 1.8, ["p3-bench-s.jpg", "p4-food-s.jpg", "p1-table-s.jpg"]),
    ("end", 3.4, None),
]
D = sum(s[1] for s in SCENES)
css, body, t = "", "", 0.0
def pct(x): return f"{max(0, min(100, x / D * 100)):.3f}%"
for i, (kind, dur, p) in enumerate(SCENES):
    s, e = t, t + dur
    css += f"@keyframes v{i}{{0%,{pct(s-.001)}{{opacity:0}}{pct(s)},{pct(e-.001)}{{opacity:1}}{pct(e)},100%{{opacity:0}}}}\n"
    css += f".sc{i}{{animation:v{i} {D}s linear both}}\n"
    def anim(name, delay, d=.55, ease="cubic-bezier(.2,.9,.2,1)"):
        return f"animation:{name} {d}s {ease} {s+delay:.2f}s both"
    if kind == "title":
        inner = f"""<div class="grain"></div>
 <img src="{LOGO}" style="position:absolute;left:90px;top:260px;height:96px;{anim('up', .1)}">
 <div style="position:absolute;left:90px;right:90px;top:620px">
  <div class="eyebrow" style="color:{LIME};font-size:30px;{anim('up', .25)}">End of year &middot; 2026</div>
  <div class="serif" style="font-size:230px;color:{OFF};margin-top:36px;{anim('up', .4)}">The JOMO</div>
  <div class="serif" style="font-size:230px;font-style:italic;color:{LIME};{anim('up', .6)}">hangout.</div>
  <div style="height:4px;background:{LIME};margin-top:50px;{anim('grow', .9, .8)}"></div>
 </div>"""
        bg = INK
    elif kind == "photo":
        f, pos, z0, z1, origin, w1, w2 = p
        css += f"@keyframes z{i}{{from{{transform:scale({z0})}}to{{transform:scale({z1})}}}}\n"
        inner = f"""<div style="position:absolute;inset:0;background:url('file://{PH}/{f}') {pos}/cover;transform-origin:{origin};animation:z{i} {dur}s linear {s:.2f}s both"></div>
 <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,24,22,.35) 0%,rgba(20,24,22,0) 22%,rgba(20,24,22,0) 58%,rgba(20,24,22,.92) 100%)"></div>
 <div style="position:absolute;inset:0;background:{LIME};{anim('flashout', 0, .35, 'ease-out')}"></div>
 <img src="{LOGO}" style="position:absolute;left:70px;top:230px;height:64px">
 <div style="position:absolute;right:70px;top:246px" class="eyebrow"><span style="color:{OFF};font-size:22px">EOY hangout &middot; 0{i}/03</span></div>
 <div style="position:absolute;left:70px;right:70px;bottom:290px">
  <div class="serif" style="font-size:180px;color:{OFF};{anim('up', .15)}">{w1}</div>
  <div class="serif" style="font-size:180px;font-style:italic;color:{LIME};{anim('up', .32)}">{w2}</div>
 </div>"""
        bg = INK
    elif kind == "flash":
        n = len(p) * 2; step = dur / n; inner = ""
        for k in range(n):
            f = p[k % len(p)]; a, b = s + k * step, s + (k + 1) * step
            css += f"@keyframes f{k}{{0%,{pct(a-.001)}{{opacity:0}}{pct(a)},{pct(b-.001)}{{opacity:1}}{pct(b)},100%{{opacity:0}}}}\n"
            pos = ["30% 20%", "60% 40%", "50% 10%", "55% 55%", "35% 60%", "60% 30%"][k]
            inner += f"""<div style="position:absolute;inset:0;background:url('file://{PH}/{f}') {pos}/cover;transform:scale({1.5 + .12*k});transform-origin:{pos};animation:f{k} {D}s linear both"></div>"""
        inner += f"""<div style="position:absolute;inset:0;background:rgba(20,24,22,.35)"></div>
 <div class="serif" style="position:absolute;left:0;right:0;top:760px;text-align:center;font-size:250px;font-style:italic;color:{LIME};{anim('pop', .05, .4)}">2026,</div>
 <div class="serif" style="position:absolute;left:0;right:0;top:990px;text-align:center;font-size:170px;color:{OFF};{anim('pop', .5, .4)}">that&rsquo;s a wrap.</div>"""
        bg = INK
    else:
        inner = f"""<div class="grain"></div>
 <div style="position:absolute;left:90px;right:90px;top:520px">
  <div class="eyebrow" style="color:{INK};font-size:30px;opacity:.75;{anim('up', .1)}">From all of us at JOMO</div>
  <div class="serif" style="font-size:220px;color:{INK};margin-top:36px;{anim('up', .25)}">Thank you,</div>
  <div class="serif" style="font-size:220px;font-style:italic;color:{INK};{anim('up', .42)}">team.</div>
  <div style="height:4px;background:{INK};margin-top:50px;{anim('grow', .7, .8)}"></div>
  <div class="sans" style="font-size:54px;font-weight:700;color:{INK};margin-top:50px;{anim('up', .9)}">See you in 2027. 🌱</div>
 </div>
 <img src="{LOGO_D}" style="position:absolute;left:90px;bottom:330px;height:110px;{anim('up', 1.1)}">
 <div class="eyebrow" style="position:absolute;right:90px;bottom:366px;color:{INK};{anim('up', 1.2)}">@jomoclimate</div>"""
        bg = LIME
    body += f'<div class="sc sc{i}" style="background:{bg}">{inner}</div>\n'
    t = e

html = f"""<!doctype html><html><head><meta charset="utf-8"><style>:root{{--w:{W}px;--h:{H}px}}{CSS}</style>{FONTS}<style>
html,body{{background:{INK}}}
.sc{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:hidden;opacity:0}}
.serif{{line-height:.9}}
@keyframes up{{from{{opacity:0;transform:translateY(70px)}}to{{opacity:1;transform:none}}}}
@keyframes pop{{from{{opacity:0;transform:scale(.7)}}to{{opacity:1;transform:none}}}}
@keyframes grow{{from{{width:0}}to{{width:240px}}}}
@keyframes flashout{{from{{opacity:.9}}to{{opacity:0}}}}
{css}</style></head><body data-duration="{D}">{body}</body></html>"""
write("reel-eoy", html)
print("reel written", D, "s")
