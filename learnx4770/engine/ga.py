import json
from pathlib import Path
c = json.load(open("content.json", encoding="utf-8"))
c = [v for v in c if v["id"] != "12-analytics"]
g = lambda s, tag: {"type": "ga", "state": s, "tag": tag}
c.append({"id": "12-analytics", "topic": "sketch", "tags": [], "lines": [
 {"t": "How many people|find you on *Google?*", "card": g(0, "hook")},
 {"t": "Open *Traffic acquisition*|in Google Analytics.", "card": g(1, "step 1")},
 {"t": "Check *Organic Search:*|your *unpaid* search visits.", "card": g(2, "step 2")},
 {"t": "Follow for *more* free|Google tips.", "card": g(3, "follow")}]})
json.dump(c, open("content.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
p = Path("anim.html"); h = p.read_text(encoding="utf-8")
if "function ga(" not in h:
    fn = """function ga(t,i,c){const s=L[i].s,S=c.state,B='#1a73e8',Gy='#5f6368',hi=S<2?0:S>2?1:ramp(t,s+.3,.3),path=S==1?ramp(t,s+.3,.3):S>1?1:0;
 const rows=[['Organic Search',420],['Direct',180],['Referral',60],['Organic Social',40]];
 return at(270,410,i?1:spring(t,s+.05),`<rect x="-220" y="-170" width="440" height="350" rx="14" fill="#fff" stroke="#dadce0" stroke-width="2"/><g class="gm"><path d="M-190 -133v14M-182 -141v22" stroke="#f9ab00" stroke-width="6" stroke-linecap="round"/><circle cx="-198" cy="-119" r="3" fill="#e37400"/>`+tx(-168,-122,17,'Analytics','fill="'+Gy+'"')
 +`<g opacity="${.45+.55*path}">`+tx(-198,-96,12,'Reports  ›  Acquisition  ›  Traffic acquisition',`fill="${path>.5?B:Gy}"`)+'</g>'+tx(-198,-66,20,'Traffic acquisition','fill="#202124"')
 +tx(-198,-34,12,'Session default channel group','fill="'+Gy+'" font-weight="500"')+tx(198,-34,12,'Sessions','text-anchor="end" fill="'+Gy+'" font-weight="500"')+'<path d="M-200 -22H200" stroke="#dadce0"/>'
 +rows.map((r,k)=>{const y=-20+k*40,g=ramp(t,L[0].s+.25+k*.2,.5),on=k==0;return (on?`<rect x="-206" y="${y}" width="412" height="40" rx="6" fill="#e8f0fe" opacity="${hi}" stroke="${B}" stroke-width="2"/>`:'')+tx(-196,y+25,16,r[0],'fill="#202124"')+`<rect x="-58" y="${y+15}" width="${r[1]/420*190*g}" height="10" rx="3" fill="${B}" opacity="${on?1:1-.55*hi}"/>`+tx(198,y+25,16,r[1],'text-anchor="end" fill="#202124"')+`<path d="M-200 ${y+40}H200" stroke="#eee"/>`}).join('')
 +tx(0,166,13,'Example data · not a real website','text-anchor="middle" fill="#80868b"')+'</g>')}
function scene(t,i){const c=C[i];if(c.type=='ga')return st(ga(t,i,c));"""
    h = h.replace("function scene(t,i){const c=C[i];", fn, 1)
    p.write_text(h, encoding="utf-8")
