"""Grafiği ve rozetleri çizer:  python3 tools/make.py   (Mac ve gh gerekir). Üst kısım ve projeler: tools/top.py"""
import os,subprocess,functools
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+"/../img"
if not os.path.exists(HERE+"/glyph"): subprocess.run(["swiftc","-O",HERE+"/glyph.swift","-o",HERE+"/glyph"],check=True)
@functools.lru_cache(None)
def raw(f,s,t):
    r=subprocess.run([HERE+"/glyph",f,str(s),t],capture_output=True,text=True,check=True).stdout.split("\n"); return float(r[0]),r[1]
MO="Menlo-Regular"; W10=130
BD,MD,RG="HelveticaNeue-Bold","HelveticaNeue-Medium","HelveticaNeue"
def tx(f,s,t,x,y,fill,anchor=0):
    w,d=raw(f,s,t); return f'<path transform="translate({x-w*anchor:.1f} {y})" d="{d}" fill="{fill}"/>'
CREAM,MUTE,RED,EMB="#F2F2F6","#9A9AA8","#8B6CFF","#F2F2F6"
def save(n,w,h,css,b,label):
    open(f"{OUT}/{n}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}"><title>{label}</title><style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{b}</svg>')
def panel(w,h,r=18):
    "fırçalanmış koyu metal + ince bakır çerçeve"
    d=f'<clipPath id="c"><rect width="{w}" height="{h}" rx="{r}"/></clipPath><linearGradient id="m" x2="1"><stop stop-color="#08080A"/><stop offset=".3" stop-color="#121217"/><stop offset=".62" stop-color="#0D0D11"/><stop offset="1" stop-color="#08080A"/></linearGradient><linearGradient id="ln" x2="1"><stop stop-color="{RED}" stop-opacity="0"/><stop offset=".5" stop-color="{EMB}"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></linearGradient><linearGradient id="bd" x2="1" y2="1"><stop stop-color="#3A3A46"/><stop offset=".45" stop-color="#22222A"/><stop offset="1" stop-color="#33333E"/></linearGradient>'
    return d,f'<rect width="{w}" height="{h}" fill="url(#m)"/>'
def frame(w,h,r=18): return f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{r-1}" fill="none" stroke="url(#bd)" stroke-width="2"/>'
def badge(n,t,bg,fg="#FFFFFF"):
    "README'deki düz rozetler"
    import re
    x=14; b=""
    for ch in t.upper():
        ww,_=raw(BD,13,ch); b+=tx(BD,13,ch,x,20.6,fg) if ch!=" " else ""; x+=ww+1.6
    w=round(x+12); save(n,w,32,"",f'<rect width="{w}" height="32" rx="5" fill="{bg}"/>'+b,t)

def stats():
    "dil dağılımı (herkese açık depolar, GitHub'dan canlı okunur) + birkaç sayı"
    import json,collections
    q='{user(login:"benguhans"){createdAt repositories(first:100,privacy:PUBLIC,ownerAffiliations:OWNER,isFork:false){totalCount nodes{name languages(first:10){edges{size node{name}}}}}}}'
    u=json.loads(subprocess.run(["gh","api","graphql","-f","query="+q],capture_output=True,text=True,check=True).stdout)["data"]["user"]
    c=collections.Counter()
    for r in (x for x in u["repositories"]["nodes"] if x["name"]!="benguhans"):
        for e in r["languages"]["edges"]: c[e["node"]["name"]]+=e["size"]
    tot=sum(c.values()); top=c.most_common(5); w,h=860,264; d,b=panel(w,h); css="@keyframes b{from{transform:scaleX(0)}}.b{transform-origin:182px 0;animation:b 1.4s cubic-bezier(.2,.7,.2,1) both}"
    b+=f'<path d="M560 0V{h}" stroke="#000" stroke-opacity=".6" stroke-width="3"/><path d="M562.5 0V{h}" stroke="#FFFFFF" stroke-opacity=".14"/>'
    b+=tx(BD,22,"Languages",36,46,CREAM)+tx(RG,17,"public repositories",36+raw(BD,22,"Languages  ")[0],46,MUTE)
    mx=top[0][1]
    for i,(n,v) in enumerate(top):
        y=70+i*36; bw=270*v/mx
        b+=tx(MD,19,n,36,y+17,CREAM)+f'<rect class="b" style="animation-delay:{i*.1:.1f}s" x="182" y="{y+3}" width="{bw:.0f}" height="16" rx="4" fill="#C4C4D0"/>'+tx(MD,18,f"{100*v/tot:.0f}%",182+bw+12,y+17,MUTE)
    for i,(n,t) in enumerate([("2","apps on the App Store"),(str(u["repositories"]["totalCount"]),"public repositories"),(u["createdAt"][:4],"joined GitHub")]):
        b+=tx(BD,36,n,596,62+i*76,CREAM)+tx(RG,18,t,597,86+i*76,MUTE)
    save("stats-3",w,h,css,f'<defs>{d}</defs><g clip-path="url(#c)">{b}</g>{frame(w,h)}',"Languages in public repositories: "+", ".join(f"{n} {100*v/tot:.0f}%" for n,v in top))

stats()
badge("linkedin","LinkedIn","#2A2A34"); badge("appstore","App Store","#17171C")
for n,t in (("reactnative","React Native"),("expo","Expo"),("capacitor","Capacitor"),("onnx","ONNX Runtime")): badge(n,t,"#17171C" if n in ("expo","onnx") else "#2A2A34")
