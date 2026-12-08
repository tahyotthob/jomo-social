"""Week of 2026-12-08 visuals (Designer). Run: python3 week_1208.py && node render.js
December design mix (operator, 2026-12-08):
- Green Christmas and seasonal posts use the editorial style from dec_options.py (Instrument Serif and
  DM Sans, warm paper or dark, one lime accent, the hand-drawn tree);
- YCEF posts and explainers keep the series-header style from week_1116.py."""
from build import *
from dec_options import FONTS, tree, wrap
from week_1116 import P, series
from week_1016 import photo, grad, ONI

def gc_mark(col):
    # the Green Christmas series mark: small tree and label
    return f'''<div style="position:absolute;z-index:3;left:90px;top:84px;display:flex;align-items:center;gap:14px">
  <svg width="30" height="38" viewBox="0 0 200 260" fill="none" stroke="{col}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round">
   <path d="M100 38 C92 60 74 80 56 96 C70 95 78 94 84 93 C70 116 52 134 34 150 C52 149 64 148 72 146 C58 170 38 190 18 206 C60 203 140 203 182 207 C162 190 142 171 128 147 C137 149 149 150 166 151 C148 134 130 116 116 93 C123 95 131 96 145 97 C126 81 108 61 100 38 Z"/></svg>
  <span class="eyebrow" style="color:{col}">Green Christmas &middot; JOMO</span></div>'''

def ed(body, theme, n=0, total=0, w=1080, h=1350):
    return page(FONTS + body, theme, n, total, w, h)

# ===== 1. Detty December, but greener (carousel, 5) =====
T = 5
write("w08-detty-01", ed(f"""<div class="grain"></div>{gc_mark(LIME)}
 <div style="position:relative;z-index:1;margin-top:120px">
  <div class="serif" style="font-size:190px;color:{OFF}">Detty<br>December,</div>
  <div class="serif" style="font-size:190px;font-style:italic;color:{LIME};margin-top:6px">but greener.</div>
  <div class="sans" style="font-size:38px;color:{OFF};opacity:.85;margin-top:44px;max-width:620px;line-height:1.35">Five swaps for the festive season. Same vibes, less waste.</div>
 </div>
 {tree(300, OFF, LIME, "right:70px;bottom:170px;transform:rotate(-4deg)")}
""", "ink", 1, T))

def swap(n, num, old, new, line, theme):
    dark = theme == "ink"
    fg = OFF if dark else INK; acc = LIME if dark else OLIVE
    return ed(f"""<div class="grain"></div>{gc_mark(acc)}
 <div style="position:relative;z-index:1;margin-top:120px">
  <div class="sans" style="font-size:200px;font-weight:800;letter-spacing:-.05em;line-height:.8;color:transparent;-webkit-text-stroke:3px {acc}">{num:02d}</div>
  <div class="sans" style="font-size:40px;margin-top:60px;color:{fg};opacity:.55;text-decoration:line-through;text-decoration-thickness:3px">{old}</div>
  <div class="serif" style="font-size:118px;margin-top:14px;color:{fg}">{new}</div>
  <div style="height:3px;width:90px;background:{acc};margin:40px 0 30px"></div>
  <div class="sans" style="font-size:38px;line-height:1.35;color:{fg};max-width:860px">{line}</div>
 </div>
 {tree(120, fg, acc, "right:90px;bottom:170px;transform:rotate(5deg);opacity:.9")}
""", theme, n, T)

write("w08-detty-02", swap(2, 1, "Buying bottled water all night", "Bring a <i>refill</i> bottle.", "Fill up before you go. Fewer bottles on the floor, and in the drain the morning after.", "off"))
write("w08-detty-03", swap(3, 2, "Five ride-hailing cars home", "Share the ride <i>home.</i>", "One car, a danfo or the BRT for the whole squad. Less fuel, less go-slow.", "ink"))
write("w08-detty-04", swap(4, 3, "Plastic plates and cups", "Real plates, <i>real party.</i>", "Wash and reuse. If it must be disposable, bag it properly and bin it.", "off"))
write("w08-detty-05", swap(5, 4, "Leftovers in the bin", "Eat it. Share it. <i>Don&rsquo;t bin it.</i>", "Pack the extra jollof for tomorrow, or send it to a neighbour. Swap 5: wrap gifts in ankara. 🎁", "ink"))

# X / LinkedIn cover, 16:9
write("w08-detty-x-16x9", ed(f"""<div class="grain"></div>{gc_mark(LIME)}
 <div style="position:relative;z-index:1;margin-top:100px">
  <div class="serif" style="font-size:150px;color:{OFF}">Detty December,</div>
  <div class="serif" style="font-size:150px;font-style:italic;color:{LIME}">but greener.</div>
  <div class="sans" style="font-size:34px;color:{OFF};opacity:.85;margin-top:30px">Five swaps for the festive season.</div>
 </div>
 {tree(260, OFF, LIME, "right:120px;bottom:130px;transform:rotate(-4deg)")}
""", "ink", 0, 0, 1600, 900))

# ===== 3. YCEF challenge week 2: take action (series style, carousel 4) =====
T = 4
W2 = "YCEF 2026 &middot; Challenge week 2"
write("w10-action-01", P(f"""{series(W2, "Take action")}
 <div style="position:absolute;z-index:0;left:0;top:0;width:1080px;height:1350px;background:{INK}"></div>{photo(ONI % '06', 0, 92, 1080, 700, "50% 25%")}{grad('bottom', 34, 1, 92, 700)}
 <div class="chip" style="right:40px;top:122px">JOMO volunteer &middot; Oniwaya, Lagos</div>
 <div class="c" style="position:absolute;left:90px;right:90px;bottom:170px">
  <div class="kicker" style="color:{LIME}">Days 11&ndash;23</div>
  <div class="big" style="font-size:104px;margin-top:20px">Small action.<br><span style="color:{LIME}">Real street.</span></div></div>
""", "ink", 1, T))
def act(n, k, head, body, theme):
    acc = LIME if theme == "ink" else (OLIVE if theme == "off" else INK)
    return P(f"""{series(W2, k, theme)}
 <div class="c" style="position:absolute;left:90px;right:90px;top:280px">
  <div class="kicker" style="color:{acc}">{k}</div>
  <div class="big" style="font-size:110px;margin-top:30px">{head}</div>
  <div class="rule" style="{'background:'+INK if theme=='lime' else ''}"></div>
  <div class="txt" style="max-width:880px">{body}</div></div>
""", theme, n, T)
write("w10-action-02", act(2, "Idea 1", "Teach a<br>15-minute lesson.", "To a class, a church or mosque youth group, or traders&rsquo; association. One problem, one fix.", "off"))
write("w10-action-03", act(3, "Idea 2", "Run a waste-<br>sorting demo.", "Show what goes where. Plastics, food scraps, paper. Done in front of the people who live there.", "ink"))
write("w10-action-04", act(4, "Idea 3", "Walk and map<br>it together.", "Take neighbours along the street and mark where water and waste collect. Safely, and with their permission.", "lime"))

# ===== 4. Human Rights Day (LinkedIn 4:5) =====
write("w10-hrd-li", ed(f"""<div class="grain"></div>
 <div style="position:relative;z-index:1">
  <div class="eyebrow" style="color:{OLIVE}">Human Rights Day &middot; 10 December</div>
  <div class="serif" style="font-size:112px;margin-top:40px;color:{INK}">A clean, healthy environment is a <i style="color:{OLIVE}">human right.</i></div>
  <div style="height:3px;width:90px;background:{OLIVE};margin:44px 0 30px"></div>
  <div class="sans" style="font-size:36px;line-height:1.4;color:{INK};max-width:880px">In 2022, the UN General Assembly recognised the right to a clean, healthy and sustainable environment as a human right.</div>
 </div>""", "off"))

# ===== 5. International Mountain Day (story) =====
write("w11-mountain-story-9x16", ed(f"""<style>.foot{{bottom:260px}}</style><div class="grain"></div>
 <div style="position:relative;z-index:1;margin-top:200px">
  <div class="eyebrow" style="color:{LIME}">International Mountain Day &middot; 11 Dec</div>
  <div class="serif" style="font-size:150px;margin-top:40px;color:{OFF}">Rivers start<br><i style="color:{LIME}">in the hills.</i></div>
  <div class="sans" style="font-size:42px;line-height:1.4;color:{OFF};opacity:.85;margin-top:40px;max-width:860px">Healthy highlands and grasslands hold water that flows down to farms and towns below.</div>
 </div>
 <svg style="position:absolute;z-index:1;left:0;bottom:330px" width="1080" height="300" viewBox="0 0 1080 300" fill="none" stroke="{LIME}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">
  <path d="M0 260 L210 90 L330 190 L520 40 L700 210 L840 120 L1080 270"/>
  <path d="M520 40 C540 140 500 200 560 300" stroke-dasharray="3 14"/></svg>
""", "ink", 0, 0, 1080, 1920))

# ===== 6. 12 Days of Green Christmas, day 1 (story + X) =====
def day(n, tip, line, w=1080, h=1920):
    story = h > w
    top = 330 if story else 90
    return ed(f"""{'<style>.foot{bottom:260px}</style>' if story else ''}<div class="grain"></div>
 <div style="position:relative;z-index:1;margin-top:{top if story else 0}px">
  <div class="eyebrow" style="color:{OLIVE}">12 Days of Green Christmas</div>
  <div class="sans" style="font-size:{260 if story else 200}px;font-weight:800;letter-spacing:-.06em;line-height:.85;color:{OLIVE};margin-top:30px">Day {n}</div>
  <div class="serif" style="font-size:{120 if story else 100}px;margin-top:30px;color:{INK}">{tip}</div>
  <div class="sans" style="font-size:{40 if story else 34}px;line-height:1.4;color:{INK};margin-top:30px;max-width:{860 if story else 900}px">{line}</div>
 </div>
 {tree(240 if story else 220, INK, OLIVE, f"right:90px;bottom:{330 if story else 130}px;transform:rotate(4deg)")}
""", "off", 0, 0, w, h)
write("w14-12days-d1-story-9x16", day(1, "Wrap it in <i>ankara.</i>", "Fabric scraps, old newspaper or a gift bag you&rsquo;ll use again. No shiny paper that ends up in the bin."))
write("w14-12days-d1-x-16x9", day(1, "Wrap it in <i>ankara.</i>", "Fabric scraps, old newspaper or a reusable gift bag.", 1600, 900))
print("w1208 written")
