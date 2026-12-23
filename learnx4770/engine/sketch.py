import json, re
from pathlib import Path
c = json.load(open("content.json", encoding="utf-8"))
c = [v for v in c if v["id"] != "10-sketch"]
shot = lambda z, tag: {"type": "shot", "src": "shots/maps-category.png", "tag": tag, "zoom": z}
c.append({"id": "10-sketch", "topic": "sketch", "tags": [], "lines": [
 {"t": "Your Google listing|might be *hiding* you.", "card": shot(1.0, "hook")},
 {"t": "Check the *category*|under your *business name.*", "card": shot(1.5, "step 1")},
 {"t": "Make it *specific* to|what you *do.*", "card": shot(1.5, "step 2")}]})
json.dump(c, open("content.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
p = Path("anim.html"); h = p.read_text(encoding="utf-8")
if "function shot(" not in h:
    fn = """function shot(t,i,c){const s=L[i].s,z0=i?C[i-1].zoom||1:1,z=mix(z0,c.zoom,ramp(t,s,.6)),k=(z-1)/.5,W=440,H=372,q=W/402,ox=mix(201,130,k),oy=mix(170,180,k),ring=c.zoom>1?ramp(t,s+.7,.3):0;
 return at(270,438,i?1:spring(t,s+.05),`<rect x="-228" y="-194" width="456" height="414" rx="18" fill="#fff" stroke="${K}" stroke-width="3"/><clipPath id="sh"><rect x="-220" y="-186" width="${W}" height="${H}" rx="10"/></clipPath><g clip-path="url(#sh)"><g transform="translate(0 0) scale(${q*z}) translate(${-ox} ${-oy})"><image href="${c.src}" width="402" height="340"/><rect x="17" y="170" width="140" height="21" rx="9" fill="none" stroke="${R}" stroke-width="3" opacity="${ring}"/></g></g>`+tx(0,209,15,'Real screenshot · Google Maps','text-anchor="middle" fill="#5f6d77"'))}
function scene(t,i){const c=C[i];if(c.type=='shot')return st(shot(t,i,c));"""
    h = h.replace("function scene(t,i){const c=C[i];", fn)
    h = h.replace("`// 0${i+1} — ${", "`// 0${i+1} — ${C[i].tag||")
    h = h.replace("i==0?'hook':'step '+i}`", "i==0?'hook':'step '+i)}`").replace("C[i].tag||i==L.length-1", "C[i].tag||(i==L.length-1")
    p.write_text(h, encoding="utf-8")
