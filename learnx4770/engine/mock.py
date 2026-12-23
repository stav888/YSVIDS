import json
from pathlib import Path
c = json.load(open("content.json", encoding="utf-8"))
c = [v for v in c if v["id"] != "11-mock"]
g = lambda s, tag: {"type": "gbp", "state": s, "tag": tag}
c.append({"id": "11-mock", "topic": "sketch", "tags": [], "lines": [
 {"t": "Your Google listing|might be *hiding* you.", "card": g(0, "hook")},
 {"t": "Open *Business category*|in your profile.", "card": g(1, "step 1")},
 {"t": "Pick the *specific* one,|then hit *Save.*", "card": g(2, "step 2")},
 {"t": "Follow for *more* free|Google tips.", "card": g(3, "follow")}]})
json.dump(c, open("content.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
p = Path("anim.html"); h = p.read_text(encoding="utf-8")
if "function gbp(" not in h:
    fn = """function gbp(t,i,c){const s=L[i].s,S=c.state,B='#1a73e8',Gy='#5f6368',A="font-family:Roboto,Arial,sans-serif";
 const sw=S<2?0:S>2?1:ramp(t,s+.7,.25),saved=S<2?0:S>2?1:ramp(t,s+2.0,.2),press=S==2?1-.07*Math.sin(Math.PI*cl((t-s-1.8)/.3)):1,hi=S==1?ramp(t,s+.3,.3):0;
 const f=(y,lab,val,o=1,col=Gy)=>`<g opacity="${o}"><rect x="-190" y="${y}" width="380" height="54" rx="6" fill="#fff" stroke="${col}" stroke-width="${col==Gy?1.3:2.6}"/><rect x="-178" y="${y-7}" width="${lab.length*7.3+8}" height="14" fill="#fff"/>`+tx(-174,y+4,13,lab,`fill="${col}"`)+tx(-174,y+35,20,val,'fill="#202124"')+'</g>';
 return at(270,410,i?1:spring(t,s+.05),`<rect x="-220" y="-170" width="440" height="350" rx="14" fill="#fff" stroke="#dadce0" stroke-width="2"/><g style="${A}">`+tx(-190,-132,22,'Business category','fill="#202124"')+tx(-190,-108,13,'Maple Street Plumbing','fill="'+Gy+'"')
 +`<g opacity="${1-sw}">${f(-84,'Primary category','Contractor',1,hi>.5?B:Gy)}</g><g opacity="${sw}">${f(-84,'Primary category','Plumber',1,B)}</g>`
 +f(-12,'Additional category','Drainage service',S<2?0:sw)+tx(-188,70,15,'+  Add another category',`fill="${B}" font-weight="500"`)
 +at(146,108,press,`<rect x="-44" y="-19" width="88" height="38" rx="19" fill="${B}"/>`+tx(0,5,15,'Save','text-anchor="middle" fill="#fff" font-weight="500"'))
 +`<g opacity="${saved}">`+tx(-188,113,15,'✓ Saved','fill="#188038" font-weight="500"')+'</g>'+tx(0,160,13,'Example screen · not a real business','text-anchor="middle" fill="#80868b"')+'</g>')}
function scene(t,i){const c=C[i];if(c.type=='gbp')return st(gbp(t,i,c));"""
    h = h.replace("function scene(t,i){const c=C[i];", fn, 1)
    p.write_text(h, encoding="utf-8")
