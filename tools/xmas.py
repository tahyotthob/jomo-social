"""Merry Christmas options (Designer). Run: python3 xmas.py && node render.js
Deep green and gold, after the operator's reference images (2026-12-25).
Options A and B sit on background images the operator supplied (REF); option C is drawn in code only."""
import sys
from build import *
from dec_options import FONTS, tree

REF = sys.argv[1] if len(sys.argv) > 1 else "/root/.claude/uploads/be86b83f-bdaa-50df-bdf9-76c2234f5e75"
LOGO = f"file://{ROOT.parent}/assets/logos/jomo-logo-light.png"
GOLD, CREAM, PINE = "#E3C078", "#F6F1E4", "#0E3626"

def X(body, bg, w=1080, h=1350):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>:root{{--w:{w}px;--h:{h}px}}{CSS}</style>{FONTS}
<style>.x{{position:relative;width:var(--w);height:var(--h);overflow:hidden;color:{CREAM};{bg}}}
.logo{{position:absolute;z-index:3;height:78px}}
.hand{{position:absolute;z-index:3;font-family:JSans;font-weight:700;font-size:24px;letter-spacing:.2em;text-transform:uppercase;color:{CREAM};opacity:.8}}
.merry{{font-family:JSerif;line-height:.9;letter-spacing:-.01em}}
.sub{{font-family:JSans;font-size:34px;line-height:1.4;color:{CREAM};opacity:.9}}
.eb{{font-family:JSans;font-weight:700;font-size:24px;letter-spacing:.28em;text-transform:uppercase;color:{GOLD}}}
</style></head><body><div class="s x" style="padding:0">{body}<div class="foot" style="height:0;border:0;bottom:0"></div></div></body></html>"""

def img(name, pos="50% 100%"):
    return f"background:{PINE} url('file://{REF}/{name}') {pos}/cover no-repeat;"

# ---- A: gold ribbon and baubles (reference 1), text in the open space above ----
def a(w, h):
    story = h > 1500
    return X(f"""
 <div style="position:absolute;inset:0;z-index:1;background:linear-gradient(180deg,rgba(8,34,24,.7) 0%,rgba(8,34,24,.45) 40%,rgba(8,34,24,0) 60%)"></div>
 <img class="logo" src="{LOGO}" style="left:50%;transform:translateX(-50%);top:{250 if story else 56}px;height:{78 if story else 66}px">
 <div style="position:absolute;z-index:3;left:0;right:0;top:{440 if story else 160}px;text-align:center">
  <div class="eb">Season&rsquo;s greetings</div>
  <div class="merry" style="font-size:{190 if story else 150}px;margin-top:{26 if story else 16}px">Merry<br><i style="color:{GOLD}">Christmas</i></div>
  <div style="height:2px;width:90px;background:{GOLD};margin:{36 if story else 24}px auto {30 if story else 20}px"></div>
  <div class="sub" style="font-size:{34 if story else 30}px">From all of us at JOMO.<br>Here&rsquo;s to a greener, kinder season.</div>
 </div>""", img("c2cb059f-image.jpg"), w, h)
write("xmas-a-gold", a(1080, 1350))
write("xmas-a-gold-story-9x16", a(1080, 1920))

# ---- B: the tree on the right (reference 2), text left ----
write("xmas-b-tree", X(f"""
 <div style="position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,rgba(8,34,24,.6) 0%,rgba(8,34,24,0) 62%)"></div>
 <img class="logo" src="{LOGO}" style="left:80px;top:80px">
 <div style="position:absolute;z-index:3;left:80px;top:380px;width:560px">
  <div class="eb">From all of us at JOMO</div>
  <div class="merry" style="font-size:168px;margin-top:30px">Merry<br><i style="color:{GOLD}">Green</i><br>Christmas</div>
  <div style="height:2px;width:90px;background:{GOLD};margin:40px 0 30px"></div>
  <div class="sub" style="max-width:470px">Celebrate well. Waste less. See you in 2027.</div>
 </div>
 <div class="hand" style="left:80px;bottom:70px">@jomoclimate</div>""", img("c5e66290-image.jpg", "100% 50%")))

# ---- C: drawn in code only: the tree sketch in gold, warm lights ----
import random
random.seed(7)
def lights(n, w, h, ymin, ymax):
    out = ""
    for _ in range(n):
        x, y, r = random.randint(0, w), random.randint(ymin, ymax), random.randint(10, 46)
        out += f'<div style="position:absolute;z-index:1;left:{x}px;top:{y}px;width:{r*2}px;height:{r*2}px;border-radius:50%;background:radial-gradient(circle,rgba(240,200,120,{random.uniform(.25,.6):.2f}) 0%,rgba(240,200,120,0) 70%);filter:blur({random.randint(1,5)}px)"></div>'
    return out
def c(w, h):
    story = h > 1500
    return X(f"""<div class="grain"></div>{lights(34, w, h, int(h*.52), h)}{lights(8, w, h, 0, int(h*.3))}
 <img class="logo" src="{LOGO}" style="left:80px;top:{250 if story else 80}px">
 <div style="position:absolute;z-index:3;left:80px;top:{480 if story else 270}px">
  <div class="eb">Season&rsquo;s greetings</div>
  <div class="merry" style="font-size:{210 if story else 190}px;margin-top:28px">Merry<br><i style="color:{GOLD}">Christmas.</i></div>
  <div style="height:2px;width:90px;background:{GOLD};margin:40px 0 30px"></div>
  <div class="sub" style="max-width:560px">From all of us at JOMO.<br>Here&rsquo;s to a greener, kinder season.</div>
 </div>
 {tree(430 if story else 380, CREAM, GOLD, f"right:60px;bottom:{330 if story else 110}px;transform:rotate(-3deg)")}
 <div class="hand" style="left:80px;bottom:{280 if story else 70}px">@jomoclimate</div>""",
    f"background:radial-gradient(120% 80% at 70% 80%,#1B5A3E 0%,{PINE} 55%,#082218 100%);", w, h)
write("xmas-c-sketch", c(1080, 1350))
write("xmas-c-sketch-story-9x16", c(1080, 1920))
write("xmas-c-sketch-x-16x9", X(f"""<div class="grain"></div>{lights(26, 1600, 900, 430, 900)}
 <img class="logo" src="{LOGO}" style="left:90px;top:70px">
 <div style="position:absolute;z-index:3;left:90px;top:230px">
  <div class="eb">Season&rsquo;s greetings</div>
  <div class="merry" style="font-size:170px;margin-top:22px">Merry <i style="color:{GOLD}">Christmas.</i></div>
  <div style="height:2px;width:90px;background:{GOLD};margin:34px 0 26px"></div>
  <div class="sub">From all of us at JOMO. Here&rsquo;s to a greener, kinder season.</div>
 </div>
 {tree(300, CREAM, GOLD, "right:110px;bottom:70px;transform:rotate(-3deg)")}""",
    f"background:radial-gradient(120% 90% at 80% 90%,#1B5A3E 0%,{PINE} 55%,#082218 100%);", 1600, 900))
print("xmas written")
