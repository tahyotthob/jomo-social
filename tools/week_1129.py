"""Week of 2026-11-29 visuals (Designer). Run: python3 week_1129.py && node render.js
Week C of the YCEF plan: the last session (Ochanya Okoh, 3.1, swapped to Sun 29), the 30-day challenge
launch, "Welcome to December" (new-month format), COP31 after the close, challenge week 1, and
International Volunteer Day. Series-header design system from week_1116.py; JOMO's own photos."""
from week_1116 import P, series, CUT
from week_1016 import st, photo, grad, ONI
from build import *
import newmonth as nm

BDAY = "file:///home/user/jomo-social/assets/photos/events/birthday-cleanup-2021/birthday-cleanup-2021-%s.jpg"

# ===== Sun 29: facilitator, Ochanya Okoh (3.1, swapped with Dr. Shadrach to Sun 29) =====
def facilitator(name, role, session, title, slug, when, h=640):
    return P(f"""{series("YCEF 2026 &middot; Meet your facilitator", when)}
 <div style="position:absolute;z-index:0;left:0;top:92px;width:1080px;height:1258px;background:{INK}"></div>
 <div style="position:absolute;z-index:1;right:0;top:92px;width:560px;height:1088px;background:linear-gradient(180deg,#2a2f2c 0%,{INK} 100%)"></div>
 <img class="cut" src="{CUT % slug}" style="right:-90px;bottom:170px;height:{h}px">
 <div class="c" style="position:absolute;left:90px;top:190px;width:440px">
  <div class="kicker" style="color:{LIME}">Session {session}</div>
  <div class="big" style="font-size:56px;margin-top:20px;color:{OFF}">{title}</div>
  <div class="rule"></div>
  <div class="big" style="font-size:84px;color:{OFF}">{name}</div>
  <div class="txt" style="margin-top:20px;font-size:32px;color:{OFF};opacity:.85">{role}</div></div>
""", "ink", 0, 0)
write("w29-fac-ochanya", facilitator("Ochanya<br>Okoh", "Public policy and development professional.<br>Technical Adviser on Agriculture,<br>Benue State Government.",
      "3.1 &middot; Sun 29 Nov", "Design thinking and community solutions", "ochanya-okoh", "Sun 29 Nov"))

# ===== Sun 29: story, last session (countdown sticker space 1150-1600) =====
write("w29-last-story-9x16", P(f"""<style>.series{{top:250px}} .foot{{bottom:260px}}</style>{series("YCEF 2026 &middot; Weekend 3", "Act")}
 <div class="c" style="position:absolute;left:90px;right:90px;top:420px">
  <div class="kicker" style="color:{LIME}">Last session today</div>
  <div class="big" style="font-size:118px;margin-top:24px">Tomorrow, 50 fellows take it to <span style="color:{LIME}">their streets.</span></div></div>
""", "ink", 0, 0, 1080, 1920))

# ===== Mon 30: big swing, the 30-day challenge (carousel, 5) =====
T = 5
CH = "YCEF 2026 &middot; 30-day challenge"
write("w30-challenge-01", P(f"""{series(CH, "Starts today")}
 <div style="position:absolute;z-index:0;left:0;top:0;width:1080px;height:1350px;background:{INK}"></div>{photo(ONI % '03', 0, 92, 1080, 700, "50% 25%")}{grad('bottom', 34, 1, 92, 700)}
 <div class="chip" style="right:40px;top:122px">JOMO volunteer &middot; Oniwaya, Lagos</div>
 <div class="c" style="position:absolute;left:90px;right:90px;bottom:170px">
  <div class="kicker" style="color:{LIME}">50 fellows &middot; Nigeria &amp; Zambia</div>
  <div class="big" style="font-size:112px;margin-top:20px">30 days.<br><span style="color:{LIME}">One street at a time.</span></div></div>
""", "ink", 1, T))
def phase(n, days, head, body, theme):
    acc = LIME if theme == "ink" else (OLIVE if theme == "off" else INK)
    return P(f"""{series(CH, days, theme)}
 <div class="c" style="position:absolute;left:90px;right:90px;top:280px">
  <div class="kicker" style="color:{acc}">{days}</div>
  <div class="big" style="font-size:120px;margin-top:30px">{head}</div>
  <div class="rule" style="{'background:'+INK if theme=='lime' else ''}"></div>
  <div class="txt" style="max-width:880px">{body}</div></div>
""", theme, n, T)
write("w30-challenge-02", phase(2, "Days 1&ndash;5", "Observe<br>&amp; define.", "Pick one climate or environmental issue in a community you know. Talk to the people affected.", "ink"))
write("w30-challenge-03", phase(3, "Days 6&ndash;10", "Plan.", "Choose an audience, one or two goals and one activity. Write a simple timeline.", "off"))
write("w30-challenge-04", phase(4, "Days 11&ndash;23", "Take<br>action.", "A climate lesson, a waste-sorting demo, a street mapping walk. Small and real.", "ink"))
write("w30-challenge-05", phase(5, "Days 24&ndash;30", "Document<br>&amp; reflect.", "Collect feedback, count who took part, and share what changed. Follow along with us.", "lime"))

# ===== Tue 1 Dec: Welcome to December (new-month format) + GivingTuesday =====
CUTD = f"file://{ROOT.parent}/assets/photos/cutouts/oniwaya-cleanup-05-cutout.png"
def dec_feed():
    body = f"""{nm.STYLE}
 <div style="position:absolute;inset:0" class="paper"></div>
 <div style="position:absolute;z-index:2;left:90px;top:96px;font-family:Anton;font-size:64px;text-transform:uppercase;color:rgba(30,34,32,.42)">
   <span style="text-decoration:line-through;text-decoration-thickness:9px;text-decoration-color:{LIME}">November</span></div>
 <div class="tapeb" style="left:470px;top:84px;background:{INK};color:{LIME};font-size:54px;padding:12px 30px 18px;transform:rotate(-4deg)">Happy new month</div>
 <div class="tapeb" style="left:86px;top:220px;background:{LIME};color:{INK};font-size:44px;padding:8px 26px 12px;transform:rotate(2deg);z-index:5">Welcome to</div>
 <div class="month" style="position:absolute;z-index:1;left:62px;top:312px;font-size:252px">December</div>
 {nm.spark(930, 200, 100, INK, 12)}{nm.spark(70, 640, 56, OLIVE, 0)}
 <img class="cut" src="{CUTD}" style="left:300px;bottom:110px;height:820px">
 <div class="tapeb" style="right:50px;top:700px;background:{OFF};color:{INK};font-size:32px;padding:10px 22px 14px;transform:rotate(6deg);border:4px solid {INK};z-index:5">GivingTuesday:<br>give an hour. 🌱</div>
 {nm.squiggle(40, 820, 150, LIME, -10)}
 <div class="bar"></div>
"""
    return page(body, "ink", 0, 0).replace('<div class="s ink">', '<div class="s ink" style="background:transparent">')
def dec_x():
    body = f"""{nm.STYLE}
 <div style="position:absolute;inset:0" class="paper"></div>
 <div style="position:absolute;z-index:2;left:90px;top:80px;font-family:Anton;font-size:56px;text-transform:uppercase;color:rgba(30,34,32,.42)">
   <span style="text-decoration:line-through;text-decoration-thickness:8px;text-decoration-color:{LIME}">November</span></div>
 <div class="tapeb" style="left:470px;top:70px;background:{INK};color:{LIME};font-size:50px;padding:10px 30px 16px;transform:rotate(-3deg)">Happy new month</div>
 <div class="month" style="position:absolute;z-index:1;left:60px;top:190px;font-size:250px">December</div>
 {nm.spark(1440, 60, 100, INK, 12)}
 <img class="cut" src="{CUTD}" style="left:1040px;bottom:110px;height:690px">
 <div class="bar" style="height:120px"></div>
"""
    return page(body, "ink", 0, 0, 1600, 900).replace('<div class="s ink">', '<div class="s ink" style="background:transparent">')
write("w01-dec-01", dec_feed())
write("w01-dec-x-16x9", dec_x())

# ===== Wed 2 Dec: COP31, after the close (X 16:9 + LinkedIn 4:5) =====
def after(w, h):
    tall = h > 1000
    return P(f"""{series("Climate, explained locally", "After COP31")}
 <div class="c" style="position:absolute;left:90px;right:90px;top:{300 if tall else 170}px">
  <div class="kicker" style="color:{LIME}">Antalya &middot; closed Sun 22 Nov</div>
  <div class="big" style="font-size:{104 if tall else 112}px;margin-top:26px">COP31 is over.<br><span style="color:{LIME}">Here&rsquo;s what<br>happened.</span></div>
  <div class="txt" style="margin-top:30px;opacity:.85">In plain language. No spin.</div></div>
""", "ink", 0, 0, w, h)
write("w02-cop31-after-x-16x9", after(1600, 900))
write("w02-cop31-after-li", after(1080, 1350))

# ===== Thu 3 Dec: challenge week 1, find the problem on your street (carousel, 4) =====
T = 4
W1 = "YCEF 2026 &middot; Challenge week 1"
write("w03-observe-01", P(f"""{series(W1, "Observe &amp; define")}
 <div style="position:absolute;z-index:0;left:0;top:0;width:1080px;height:1350px;background:{INK}"></div>{photo(ONI % '11', 0, 92, 1080, 700, "50% 40%")}{grad('bottom', 34, 1, 92, 700)}
 <div class="chip" style="right:40px;top:122px">JOMO clean-up &middot; Oniwaya, Lagos</div>
 <div class="c" style="position:absolute;left:90px;right:90px;bottom:170px">
  <div class="kicker" style="color:{LIME}">Anyone can do this one</div>
  <div class="big" style="font-size:104px;margin-top:20px">Find the climate problem <span style="color:{LIME}">on your street.</span></div></div>
""", "ink", 1, T))
def obs(n, k, head, body, theme):
    acc = LIME if theme == "ink" else (OLIVE if theme == "off" else INK)
    return P(f"""{series(W1, k, theme)}
 <div class="c" style="position:absolute;left:90px;right:90px;top:280px">
  <div class="kicker" style="color:{acc}">{k}</div>
  <div class="big" style="font-size:120px;margin-top:30px">{head}</div>
  <div class="rule" style="{'background:'+INK if theme=='lime' else ''}"></div>
  <div class="txt" style="max-width:880px">{body}</div></div>
""", theme, n, T)
write("w03-observe-02", obs(2, "Step 1", "Look.", "Where does water collect? Where does waste pile up? Where is it hottest?", "off"))
write("w03-observe-03", obs(3, "Step 2", "Ask.", "Talk to three people who live or trade there. What bothers them most?", "ink"))
write("w03-observe-04", obs(4, "Step 3", "Say it in<br>one line.", "Who is affected, what is happening, and where. That&rsquo;s your problem statement.", "lime"))

# ===== Sat 5 Dec: International Volunteer Day (carousel, 4) =====
T = 4
VD = "Volunteer Day &middot; 5 Dec"
def vphoto(n, src, pos, chip, head, theme="ink"):
    return P(f"""{series("Volunteer voices", VD)}
 <div style="position:absolute;z-index:0;left:0;top:0;width:1080px;height:1350px;background:{INK}"></div>{photo(src, 0, 92, 1080, 900, pos)}{grad('bottom', 30, 1, 92, 900)}
 <div class="chip" style="right:40px;top:122px">{chip}</div>
 <div class="c" style="position:absolute;left:90px;right:90px;bottom:170px">
  <div class="big" style="font-size:96px">{head}</div></div>
""", theme, n, T)
write("w05-volunteer-01", vphoto(1, ONI % '10', "50% 35%", "JOMO volunteers &middot; Oniwaya, Lagos", "The faces behind<br><span style='color:#A5CD39'>every clean-up.</span>"))
write("w05-volunteer-02", vphoto(2, ONI % '09', "50% 40%", "JOMO volunteer &middot; Oniwaya, Lagos", "Gloves on.<br><span style='color:#A5CD39'>Bag by bag.</span>"))
write("w05-volunteer-03", vphoto(3, ONI % '07', "50% 30%", "JOMO volunteers &middot; Oniwaya, Lagos", "Since 2020,<br><span style='color:#A5CD39'>200+ volunteers.</span>"))
write("w05-volunteer-04", P(f"""{series("Volunteer voices", VD, "lime")}
 <div class="c" style="position:absolute;left:90px;right:90px;top:300px">
  <div class="big" style="font-size:118px">Thank you.<br>Now, your turn.</div>
  <div class="rule" style="background:{INK}"></div>
  <div class="txt" style="font-weight:700">Give an hour to your street. Join JOMO at jomoclimatechange.org/join</div></div>
""", "lime", 4, T))
print("w1129 written")
