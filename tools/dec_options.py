"""Two new-direction options for "Welcome to December" (Designer). Run: python3 dec_options.py && node render.js
A test of a fresher style: an editorial serif (Instrument Serif) with a clean grotesk (DM Sans),
warm paper and a single lime accent, typography doing the work instead of photos and stickers."""
from build import *

FS2 = ROOT / "node_modules/@fontsource"
NOISE = ("url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'>"
         "<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/>"
         "<feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .08 0'/></filter>"
         "<rect width='300' height='300' filter='url(%23n)'/></svg>\")")
FONTS = f"""<style>
@font-face {{ font-family:JSerif; src:url('file://{FS2}/instrument-serif/files/instrument-serif-latin-400-normal.woff2'); }}
@font-face {{ font-family:JSerif; font-style:italic; src:url('file://{FS2}/instrument-serif/files/instrument-serif-latin-400-italic.woff2'); }}
@font-face {{ font-family:JSans; font-weight:400; src:url('file://{FS2}/dm-sans/files/dm-sans-latin-400-normal.woff2'); }}
@font-face {{ font-family:JSans; font-weight:700; src:url('file://{FS2}/dm-sans/files/dm-sans-latin-700-normal.woff2'); }}
@font-face {{ font-family:JSans; font-weight:800; src:url('file://{FS2}/dm-sans/files/dm-sans-latin-800-normal.woff2'); }}
.serif {{ font-family:JSerif; font-weight:400; letter-spacing:-.01em; line-height:.92; }}
.sans {{ font-family:JSans; }}
.eyebrow {{ font-family:JSans; font-weight:700; font-size:24px; letter-spacing:.2em; text-transform:uppercase; }}
.grain {{ position:absolute; inset:0; z-index:0; background-image:{NOISE}; }}
.foot {{ font-family:JSans; }}
</style>"""

def wrap(body, theme, w=1080, h=1350):
    return page(FONTS + body, theme, 0, 0, w, h)

# ---------- Option A: the month as a calendar ----------
def cal():
    # 1 Dec 2026 is a Tuesday; Monday-first grid
    first, days = 1, 31
    cells = [""] * first + [str(d) for d in range(1, days + 1)]
    while len(cells) % 7: cells.append("")
    marks = {"1": ("today", LIME), "5": ("Volunteer Day", INK), "29": ("Challenge ends", OLIVE)}
    html = "".join(f'<div class="sans" style="font-size:22px;font-weight:700;letter-spacing:.14em;color:rgba(30,34,32,.45)">{d}</div>' for d in "MTWTFSS")
    for c in cells:
        if c in marks:
            lab, col = marks[c]
            fg = INK if col == LIME else OFF
            html += f'''<div style="position:relative;height:100px"><div class="sans" style="width:74px;height:74px;border-radius:50%;background:{col};color:{fg};display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:800">{c}</div></div>'''
        else:
            html += f'<div class="sans" style="height:100px;font-size:36px;font-weight:400;color:{INK};padding:18px 0 0 22px">{c}</div>'
    legend = "".join(f'<span style="display:inline-flex;align-items:center;gap:12px;margin-right:34px"><span style="width:18px;height:18px;border-radius:50%;background:{col}"></span>{lab if d != "1" else "Happy new month"}</span>' for d, (lab, col) in marks.items())
    return wrap(f"""
 <div class="grain"></div>
 <div style="position:relative;z-index:1">
  <div class="eyebrow" style="color:{OLIVE}">Happy new month &middot; 2026</div>
  <div class="serif" style="font-size:236px;margin-top:20px;color:{INK}">Decem<span style="font-style:italic;color:{OLIVE}">ber.</span></div>
  <div style="display:grid;grid-template-columns:repeat(7,1fr);row-gap:10px;margin-top:50px">{html}</div>
  <div class="sans" style="margin-top:22px;font-size:24px;font-weight:700;color:rgba(30,34,32,.75)">{legend}</div>
 </div>""", "off")

# ---------- Option B: 31 days left ----------
def countdown():
    return wrap(f"""
 <div style="position:relative;z-index:1">
  <div class="eyebrow" style="color:{LIME}">Happy new month</div>
  <div class="serif" style="font-size:118px;margin-top:40px;color:{OFF}">Welcome to<br><span style="font-style:italic;color:{LIME}">December.</span></div>
 </div>
 <div class="sans" style="position:absolute;z-index:1;right:70px;top:420px;font-size:620px;font-weight:800;line-height:.8;letter-spacing:-.06em;color:transparent;-webkit-text-stroke:3px {LIME}">31</div>
 <div style="position:absolute;z-index:2;left:90px;bottom:180px;width:560px">
  <div style="height:3px;width:90px;background:{LIME};margin-bottom:30px"></div>
  <div class="serif" style="font-size:64px;color:{OFF};line-height:1.05">31 days left in 2026.<br><span style="font-style:italic;color:{LIME}">Make them count.</span></div>
 </div>""", "ink")

write("dec-option-a-calendar", cal())
write("dec-option-b-countdown", countdown())
print("options written")
