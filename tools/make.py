"""Profil çizimlerini üretir:  python3 tools/make.py   (Mac gerekir)
Yeni proje eklemek için PROJECTS listesine bir satır ekle, sonra README.md'ye resmini koy."""
import os,subprocess,functools
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+"/../img"
# (dosya adı, kat, ad, açıklama, sağdaki yazı, yayında mı)
PROJECTS=[
 ("closetra","1","Closetra","Outfit ideas from the clothes you own","See project",True),
 # yayına girince: "Coming soon" -> "App Store", "soon" -> True, README'de resme mağaza linki
 ("plotlist","2","Plotlist","Track movies, series, books and podcasts","Coming soon","soon"),
 ("upcoming","3","Next project","Something new is on the way","",False),
]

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
SEG={"a":"M4 0H20","b":"M24 4V20","c":"M24 28V44","d":"M4 48H20","e":"M0 28V44","f":"M0 4V20","g":"M4 24H20"}
DG={"1":"bc","2":"abged","3":"abgcd","4":"fgbc","5":"afgcd","6":"afgedc","7":"abc","8":"abcdefg","9":"abcdfg","0":"abcdef"}
def digit(n,x,y,s=1,on=RED,cls=""):
    off="".join(SEG.values()); lit="".join(SEG[k] for k in DG[n])
    return f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke-width="5" stroke-linecap="round"><path d="{off}" stroke="{RED}" stroke-opacity=".09"/><g class="{cls}"><path d="{lit}" stroke="{on}" stroke-width="12" stroke-opacity=".16"/><path d="{lit}" stroke="{on}"/></g></g>'

def project(i,p):
    k,fl,t,ds,rt,live=p; w,h=860,132; d,b=panel(w,h)
    b+=f'<rect class="s" x="-600" y="{h-3}" width="600" height="3" fill="url(#ln)"/>' if live else ""
    b+=f'<path d="M112 0V{h}" stroke="#000" stroke-opacity=".6" stroke-width="3"/><path d="M114.5 0V{h}" stroke="#FFFFFF" stroke-opacity=".14"/>'
    b+=digit(fl,44,42,1,RED,"" if live else "dim")+tx(BD,38,t,144,62,CREAM if live else MUTE)+tx(RG,23,ds,145,99,MUTE if live else "#7E7E8C")
    rw=raw(MD,23,rt)[0]
    if live is True: b+=tx(MD,23,rt,776,75,EMB,1)+f'<g class="go"><path d="M792 76l14-14M795 62h11v11" fill="none" stroke="{EMB}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>'
    else: b+=tx(MD,23,rt,808,75,"#C4C4D0" if live else "#7E7E8C",1)
    css="@keyframes s{to{transform:translateX(1460px)}}.s{animation:s 9s linear infinite}@keyframes go{0%,70%,100%{transform:none}85%{transform:translate(4px,-4px)}}.go{animation:go 4s ease-in-out infinite}@keyframes dim{0%,100%{opacity:.25}50%{opacity:.75}}.dim{opacity:.5;animation:dim 4s ease-in-out infinite}"
    save(k,w,h,css,f'<defs>{d}</defs><g clip-path="url(#c)">{b}</g>{frame(w,h)}',f"{t}: {ds}. {rt}")

def badge(n,t,bg,fg="#FFFFFF"):
    "README'deki düz rozetler"
    import re
    x=14; b=""
    for ch in t.upper():
        ww,_=raw(BD,13,ch); b+=tx(BD,13,ch,x,20.6,fg) if ch!=" " else ""; x+=ww+1.6
    w=round(x+12); save(n,w,32,"",f'<rect width="{w}" height="32" rx="5" fill="{bg}"/>'+b,t)

def about():
    "gece masası: solda ekran, sağda ayrı duran pencere"
    import random; R=random.Random(5); w,h=860,400; d,_=panel(w,h)
    d+='<linearGradient id="sk" x2="0" y2="1"><stop stop-color="#07070B"/><stop offset="1" stop-color="#20213A"/></linearGradient><clipPath id="wi"><rect x="664" y="56" width="150" height="196" rx="6"/></clipPath><radialGradient id="mg"><stop stop-color="#7F86C9" stop-opacity=".16"/><stop offset="1" stop-color="#7F86C9" stop-opacity="0"/></radialGradient>'
    b='<rect width="860" height="400" fill="#08080A"/><ellipse class="gl" cx="325" cy="190" rx="400" ry="230" fill="url(#mg)"/>'
    # pencere
    b+='<g clip-path="url(#wi)"><rect x="664" y="56" width="150" height="196" fill="url(#sk)"/><path d="M778 82a21 21 0 1 0 12 34a18 18 0 0 1-12-34z" fill="#E8E8F0"/>'
    for x,y in ((684,78),(712,96),(738,72),(696,128),(728,140),(800,148),(750,120)): b+=f'<circle class="tw" style="animation-delay:-{R.random()*9:.1f}s" cx="{x}" cy="{y}" r="1.4" fill="#fff"/>'
    for x,ww,hh in ((660,38,62),(699,30,92),(730,42,54),(773,46,78)):
        b+=f'<rect x="{x}" y="{252-hh}" width="{ww}" height="{hh}" fill="#0B0B11"/>'
        for yy in range(252-hh+10,246,14):
            for xx in range(x+7,x+ww-7,11):
                if R.random()<.42: b+=f'<rect{" class="+chr(34)+"tw"+chr(34) if R.random()<.4 else ""} style="animation-delay:-{R.random()*9:.1f}s" x="{xx}" y="{yy}" width="4" height="6" fill="{R.choice(["#D9D9E6","#D9D9E6","#9C8CFF"])}"/>'
    b+='</g><path d="M739 56V252" stroke="#26262E" stroke-width="4"/><rect x="664" y="56" width="150" height="196" rx="6" fill="none" stroke="#26262E" stroke-width="6"/><path d="M654 256H824" stroke="#33333E" stroke-width="7" stroke-linecap="round"/>'
    # masa + ekran
    b+='<rect y="356" width="860" height="44" fill="#0E0E12"/><path d="M0 356H860" stroke="#2C2C35" stroke-width="2"/><path d="M296 316h58l10 36h-78z" fill="#17171C"/><rect x="262" y="350" width="126" height="7" rx="3.5" fill="#25252D"/><rect x="40" y="40" width="570" height="280" rx="14" fill="#0D0D11" stroke="#3A3A46" stroke-width="3"/>'
    b+="".join(f'<circle cx="{70+i*17}" cy="68" r="4.5" fill="{c}"/>' for i,c in enumerate(["#3A3A46","#3A3A46","#8B6CFF"]))
    t="Hello, my name is Bengühan"; ww=raw(MD,33,t)[0]; assert ww<480,ww
    b+='<g class="nm">'+tx(MD,33,t,68,126,"#FFFFFF")+f'</g><rect class="cu" x="{68+ww+8:.0f}" y="100" width="3" height="31" fill="#8B6CFF"/>'
    rows=[("studies","Computer Engineering, BAU"),("builds","mobile and web apps"),("shipped","Closetra, on the App Store"),("next","Plotlist, coming soon")]
    css="@keyframes nm{0%{clip-path:inset(-20% 100% -40% 0)}100%{clip-path:inset(-20% -5% -40% 0)}}.nm{animation:nm 1.6s steps(26) both}"
    for i,(k,v) in enumerate(rows):
        y=182+i*34; b+=f'<g class="r" style="animation-delay:{1.7+i*.4:.2f}s">'+tx(MO,20,k,69,y,"#8F8F9E")+tx(MO,20,v,69+W10,y,"#E9E9F0")+"</g>"
    b+='<path d="M716 322h34v24a10 10 0 0 1-10 10h-14a10 10 0 0 1-10-10z" fill="#33333E"/><path d="M750 329h5a7.500 7.500 0 0 1 0 15h-5" fill="none" stroke="#33333E" stroke-width="5"/><g fill="none" stroke="#E9E9F0" stroke-width="2.500" stroke-linecap="round" opacity=".45"><path class="st" d="M727 312q-5-7 0-14t0-14"/><path class="st s2" d="M740 312q-5-7 0-14t0-14"/></g>'
    css+="@keyframes r{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}.r{animation:r .4s ease-out both}@keyframes tw{0%,60%,100%{opacity:1}70%,90%{opacity:.15}}.tw{animation:tw 9s linear infinite}@keyframes gl{50%{opacity:.6}}.gl{animation:gl 6s ease-in-out infinite}@keyframes cu{0%,50%{opacity:1}51%,100%{opacity:0}}.cu{animation:cu 1.1s linear infinite}@keyframes st{0%{transform:translateY(6px);opacity:0}40%{opacity:1}100%{transform:translateY(-8px);opacity:0}}.st{animation:st 4s ease-in-out infinite}.s2{animation-delay:-2s}"
    save("hello",w,h,css,f'<defs>{d}</defs><g clip-path="url(#c)">{b}</g>{frame(w,h)}',t+". "+". ".join(f"{k}: {v}" for k,v in rows))

def stats():
    "dil dağılımı (herkese açık depolar, GitHub'dan canlı okunur) + birkaç sayı"
    import json,collections
    q='{user(login:"Benguhan"){createdAt repositories(first:100,privacy:PUBLIC,ownerAffiliations:OWNER,isFork:false){totalCount nodes{name languages(first:10){edges{size node{name}}}}}}}'
    u=json.loads(subprocess.run(["gh","api","graphql","-f","query="+q],capture_output=True,text=True,check=True).stdout)["data"]["user"]
    c=collections.Counter()
    for r in (x for x in u["repositories"]["nodes"] if x["name"]!="Benguhan"):
        for e in r["languages"]["edges"]: c[e["node"]["name"]]+=e["size"]
    tot=sum(c.values()); top=c.most_common(5); w,h=860,264; d,b=panel(w,h); css="@keyframes b{from{transform:scaleX(0)}}.b{transform-origin:182px 0;animation:b 1.4s cubic-bezier(.2,.7,.2,1) both}"
    b+=f'<path d="M560 0V{h}" stroke="#000" stroke-opacity=".6" stroke-width="3"/><path d="M562.5 0V{h}" stroke="#FFFFFF" stroke-opacity=".14"/>'
    b+=tx(BD,22,"Languages",36,46,CREAM)+tx(RG,17,"public repositories",36+raw(BD,22,"Languages  ")[0],46,MUTE)
    mx=top[0][1]
    for i,(n,v) in enumerate(top):
        y=70+i*36; bw=270*v/mx
        b+=tx(MD,19,n,36,y+17,CREAM)+f'<rect class="b" style="animation-delay:{i*.1:.1f}s" x="182" y="{y+3}" width="{bw:.0f}" height="16" rx="4" fill="#C4C4D0"/>'+tx(MD,18,f"{100*v/tot:.0f}%",182+bw+12,y+17,MUTE)
    for i,(n,t) in enumerate([("1","app on the App Store"),(str(u["repositories"]["totalCount"]),"public repositories"),(u["createdAt"][:4],"joined GitHub")]):
        b+=tx(BD,36,n,596,62+i*76,CREAM)+tx(RG,18,t,597,86+i*76,MUTE)
    save("stats",w,h,css,f'<defs>{d}</defs><g clip-path="url(#c)">{b}</g>{frame(w,h)}',"Languages in public repositories: "+", ".join(f"{n} {100*v/tot:.0f}%" for n,v in top))

about(); stats()
badge("linkedin","LinkedIn","#2A2A34"); badge("appstore","App Store","#17171C")
for n,t in (("reactnative","React Native"),("expo","Expo")): badge(n,t,"#17171C" if n=="expo" else "#2A2A34")
for i,p in enumerate(PROJECTS): project(i,p)
