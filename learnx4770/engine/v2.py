"""Build v2 videos: same narration and audio as batch 01, cards replaced by example tool screens."""
import json, shutil
from pathlib import Path

D = Path(__file__).resolve().parent

def ui(app, title, items, foot="Example screen · not a real business"):
    return {"type": "ui", "app": app, "title": title, "items": items, "foot": foot}

F = lambda label, value, k="": ["field", label, value, k]
R = lambda a, b="", k="": ["row", a, b, k]
H = lambda a, b="": ["head", a, b]
B = lambda t: ["btn", t]
L = lambda t: ["link", t]
T = lambda t, k="": ["text", t, k]
S = lambda url, title, snip, k="": ["result", url, title, snip, k]
Q = lambda t, k="": ["q", t, k]
ASK = lambda t: ["ask", t]

GBP, GSC, GS, AI = "Google Business Profile", "Google Search Console", "Google Search", "AI assistant"
maps = lambda cat: S("Maple Street Plumbing", "★★★★★  4.8 (64)", cat + " · Denver")
cat = lambda a, *extra: ui(GBP, "Business category", [F("Primary category", a, "hi"), *[F("Additional category", e) for e in extra], L("+  Add another category"), B("Save")])
data = "Example data · not a real website"
qrows = [("plumber near me", 96), ("who fixes a leaking water heater", 41),
         ("how much to unclog a kitchen drain", 33), ("drain repair", 28),
         ("emergency plumber open on sunday", 19)]
long_q = lambda t: len(t.split()) >= 5
queries = lambda hi: ui(GSC, "Performance · Queries", [H("Top queries", "Impressions")] + [R(q, str(n), ("hi" if long_q(q) else "dim") if hi else "") for q, n in qrows], data)
title_card = lambda title, k="": ui(GS, "Maple Street Roofing", [S("maplestreetroofing.example", title, "Roofing company serving homes and small businesses.", k)])

CARDS = {
 "04-category": [
  ui(GS, "plumber near me", [maps("Store")]),
  cat("Store"),
  cat("Store  →  Plumber"),
  cat("Plumber", "Drainage service", "Water heater installation"),
  ui(GS, "plumber near me", [maps("Plumber")]),
  ui(GBP, "Business category", [F("Primary category", "Plumber", "hi"), T("✓ Saved", "ok")]),
  None],
 "05-reviews": [
  ui(GBP, "Maple Street Plumbing", [R("Reviews", "64"), R("★★★★★  4.8"), B("Get more reviews")]),
  ui(GBP, "Get more reviews", [T("Share your review link"), F("Review link", "g.page/r/example/review", "hi"), B("Copy")]),
  ui("Messages", "To: Alex (customer)", [ASK("Thanks for choosing us! The job is done."), ASK("Could you leave a review?"), L("g.page/r/example/review")]),
  ui(GS, "Maple Street Plumbing", [T("Rate and review"), T("☆ ☆ ☆ ☆ ☆", "big"), F("Share your experience", "…"), B("Post")]),
  ui(GBP, "Reviews", [R("Alex  ★★★★★"), T("“Fast and friendly.”"), F("Your reply", "Thank you, Alex!", "hi"), B("Reply")]),
  ui(GBP, "Reviews", [R("Sam  ★★☆☆☆"), T("“Arrived late.”"), F("Owner reply", "Sorry, Sam. We'll call you today.", "hi")]),
  None],
 "06-queries": [
  queries(False),
  ui(GSC, "Performance", [T("Reports  ›  Performance  ›  Search results", "blue"), R("Queries", "", "hi"), R("Pages"), R("Countries"), R("Devices")], data),
  ui(GSC, "Filter: Query", [F("Custom (regex)", "Matches regex", "hi"), F("Pattern", r"^(\S+\s+){4,}\S+"), B("Apply")], data),
  queries(True),
  ui("Your website", "New page", [F("Page title", "Who fixes a leaking water heater?", "hi"), T("Short answer: we do. Here is what to check"), T("first, what it costs and how to book."), B("Publish")]),
  ui("Your week", "One question at a time", [R("Week 1", "✓"), R("Week 2", "✓"), R("Week 3", "Next", "hi")], "Example plan"),
  None],
 "07-titles": [
  title_card("Home", "hi"),
  ui(GS, "Maple Street Roofing", [S("maplestreetroofing.example", "Home", "Look at the blue title. That is your line.", "hi")]),
  title_card("Home", "bad"),
  title_card("Roof Repair in Denver | Maple Street", "good"),
  ui("Your website", "Page title", [F("Title", "Roof Repair in Denver | Maple Street", "hi"), T("36 characters · fits", "ok")]),
  ui("Your website", "Page titles", [R("Roof Repair in Denver", "✓"), R("Roof Replacement in Denver", "✓"), R("Gutters in Denver", "✓")]),
  None],
 "08-ai-search": [
  ui(AI, "New chat", [ASK("Who should I hire to fix my roof?"), T("Here are a few options…")], "Example chat · not a real answer"),
  ui(AI, "ChatGPT · Gemini", [ASK("Best plumber near me?"), T("Some options to compare:"), R("Maple Street Plumbing"), R("Other local plumbers")], "Example chat · not a real answer"),
  ui("Public sources", "What AI may draw on", [R("Business listing", "✓"), R("Reviews", "✓"), R("Website pages", "✓")]),
  ui("Check your details", "Same everywhere?", [R("Name", "✓ match", "ok"), R("Address", "✓ match", "ok"), R("Phone", "✓ match", "ok")]),
  ui("Your website", "Home page", [F("Before", "We deliver excellence", "bad"), F("After", "Roof repair in Denver", "good")]),
  ui(AI, "New chat", [ASK("Who repairs roofs in Denver?"), T("Maple Street Roofing says on its site:"), T("“Roof repair in Denver.”", "blue")], "Example chat · not a real answer"),
  None],
 "09-faq": [
  ui("Your website", "FAQ", [Q("How much does it cost?"), Q("How soon can you come?"), Q("Do you serve my area?")]),
  ui("Your notes", "Top 5 questions", [R("1. Prices"), R("2. Timing"), R("3. Service area"), R("4. Payment"), R("5. Guarantees")], "Example list"),
  ui("Your website", "FAQ", [Q("How much does it cost?", "open"), T("A visit starts at a fixed fee."), T("We confirm the price before work."), Q("How soon can you come?")]),
  ui("Your website", "Contact us", [ASK("I read your FAQ. Can you come Friday?"), T("✓ Customer already knows the basics", "ok")]),
  ui("Your website", "FAQ · Edit", [Q("Do you serve my area?"), F("New question", "Do you work weekends?", "hi"), B("Add")]),
  None],
}

content = json.load(open(D/"content.json", encoding="utf-8"))
content = [v for v in content if not v["id"].startswith("v2-")]
for vid, cards in CARDS.items():
    base = next(v for v in content if v["id"] == vid)
    nid = "v2-" + vid
    out = D/"build"/nid; out.mkdir(parents=True, exist_ok=True)
    timing = json.load(open(D/"build"/vid/"timing.json"))
    assert len(cards) == len(timing["lines"]), (vid, len(cards), len(timing["lines"]))
    timing["cards"] = [c or old for c, old in zip(cards, timing["cards"])]
    text = json.dumps(timing)
    (out/"timing.json").write_text(text)
    (out/"timing.js").write_text("window.T=" + text)
    shutil.copy(D/"build"/vid/"mix.wav", out/"mix.wav")

p = D/"anim.html"; h = p.read_text(encoding="utf-8")
JS = r"""function ui(t,i,c){const s=L[i].s,B='#1a73e8',Gy='#5f6368',K2='#202124';let y=-92,o='';
 c.items.forEach((it,n)=>{const a=ramp(t,s+.1+n*.22,.22);let g='',hh=0;const [ty,x,v,z,w]=it;
  const tone=k=>k=='hi'?B:k=='good'?'#188038':k=='bad'?'#d93025':'#80868b';
  if(ty=='field'){g=`<rect x="-192" y="${y+6}" width="384" height="48" rx="6" fill="#fff" stroke="${tone(z)}" stroke-width="${z?2.6:1.3}"/><rect x="-180" y="${y}" width="${x.length*6.4+10}" height="13" fill="#fff"/>`+tx(-175,y+11,12,x,`fill="${tone(z)}"`)+tx(-176,y+37,v.length>36?15:18,v,`fill="${K2}"`);hh=62}
  if(ty=='row'){g=(z=='hi'||z=='ok'?`<rect x="-200" y="${y}" width="400" height="38" rx="6" fill="${z=='ok'?'#e6f4ea':'#e8f0fe'}"/>`:'')+`<g opacity="${z=='dim'?.4:1}">`+tx(-190,y+25,16,x,`fill="${K2}"`)+tx(190,y+25,16,v,`text-anchor="end" fill="${z=='ok'?'#188038':K2}"`)+`<path d="M-194 ${y+40}H194" stroke="#eee"/></g>`;hh=42}
  if(ty=='head'){g=tx(-190,y+16,12,x,`fill="${Gy}" font-weight="700"`)+tx(190,y+16,12,v,`text-anchor="end" fill="${Gy}" font-weight="700"`)+`<path d="M-194 ${y+25}H194" stroke="#dadce0"/>`;hh=28}
  if(ty=='btn'){const press=1-.07*Math.sin(Math.PI*cl((t-s-1.4)/.3)),bw=x.length*9+44;g=at(192-bw/2,y+25,press,`<rect x="${-bw/2}" y="-19" width="${bw}" height="38" rx="19" fill="${B}"/>`+tx(0,5,15,x,'text-anchor="middle" fill="#fff" font-weight="700"'));hh=48}
  if(ty=='link'){g=tx(-190,y+23,15,x,`fill="${B}" font-weight="700"`);hh=32}
  if(ty=='text'){const big=v=='big';g=tx(-190,y+(big?30:21),big?30:16,x,`fill="${v=='ok'?'#188038':v=='blue'?B:big?'#f9ab00':K2}"`);hh=big?44:30}
  if(ty=='result'){g=(w?`<rect x="-204" y="${y}" width="408" height="98" rx="8" fill="none" stroke="${tone(w)}" stroke-width="3"/>`:'')+tx(-190,y+23,13,x,`fill="${Gy}"`)+tx(-190,y+54,v.length>30?18:23,v,`fill="${v[0]=='★'?'#e37400':'#1a0dab'}"`)+tx(-190,y+82,13,z,'fill="#4d5156"');hh=106}
  if(ty=='q'){g=`<path d="M-194 ${y}H194" stroke="#dadce0"/>`+tx(-190,y+28,17,x,`fill="${K2}"`)+`<path d="${v=='open'?'M172 '+(y+26)+'l8 -8l8 8':'M172 '+(y+18)+'l8 8l8 -8'}" fill="none" stroke="${Gy}" stroke-width="2.5"/>`;hh=44}
  if(ty=='ask'){const bw=Math.min(392,x.length*7.6+30);g=`<rect x="${196-bw}" y="${y+4}" width="${bw}" height="36" rx="18" fill="#e8f0fe"/>`+tx(196-bw/2,y+27,15,x,`text-anchor="middle" fill="${K2}"`);hh=46}
  o+=`<g opacity="${a}">${g}</g>`;y+=hh;});
 return at(270,418,i?1:spring(t,s+.05),`<rect x="-220" y="-178" width="440" height="356" rx="14" fill="#fff" stroke="#dadce0" stroke-width="2"/><g class="gm">`+tx(-190,-144,13,c.app,`fill="${B}" font-weight="700"`)+tx(-190,-113,c.title.length>30?18:22,c.title,`fill="${K2}"`)+o+tx(0,166,12,c.foot,'text-anchor="middle" fill="#80868b"')+'</g>')}
function scene(t,i){const c=C[i];if(c.type=='ui')return st(ui(t,i,c));"""
a = h.find("function ui(t,i,c)")
if a >= 0:
    b = h.index("function scene(t,i){const c=C[i];if(c.type=='ui')return st(ui(t,i,c));", a)
    h = h[:a] + h[b:].replace("function scene(t,i){const c=C[i];if(c.type=='ui')return st(ui(t,i,c));", JS, 1)
else:
    h = h.replace("function scene(t,i){const c=C[i];", JS, 1)
p.write_text(h, encoding="utf-8")
json.dump(content, open(D/"content.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("ok")
