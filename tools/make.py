"""Profil çizimlerini üretir:  python3 tools/make.py   (Mac gerekir)
Yeni proje eklemek için PROJECTS listesine bir satır ekle, sonra README.md'ye resmini koy."""
import os,subprocess,functools
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+"/../assets"
# (dosya adı, kat, ad, açıklama, sağdaki yazı, yayında mı)
PROJECTS=[
 ("closetra","1","Closetra","Outfit ideas from the clothes you own","App Store",True),
 ("next","2","Next project","Something new is on the way","Soon",False),
]

if not os.path.exists(HERE+"/glyph"): subprocess.run(["swiftc","-O",HERE+"/glyph.swift","-o",HERE+"/glyph"],check=True)
@functools.lru_cache(None)
def raw(f,s,t):
    r=subprocess.run([HERE+"/glyph",f,str(s),t],capture_output=True,text=True,check=True).stdout.split("\n"); return float(r[0]),r[1]
BD,MD,RG="HelveticaNeue-Bold","HelveticaNeue-Medium","HelveticaNeue"
def tx(f,s,t,x,y,fill,anchor=0):
    w,d=raw(f,s,t); return f'<path transform="translate({x-w*anchor:.1f} {y})" d="{d}" fill="{fill}"/>'
CREAM,MUTE,RED,EMB="#F1F0FF","#9C9EC7","#8B6CFF","#B7A5FF"
def save(n,w,h,css,b,label):
    open(f"{OUT}/{n}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}"><title>{label}</title><style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{b}</svg>')
def panel(w,h,r=18):
    "fırçalanmış koyu metal + ince bakır çerçeve"
    d=f'<clipPath id="c"><rect width="{w}" height="{h}" rx="{r}"/></clipPath><linearGradient id="m" x2="1"><stop stop-color="#06070F"/><stop offset=".3" stop-color="#11153A"/><stop offset=".62" stop-color="#0D0E26"/><stop offset="1" stop-color="#07060F"/></linearGradient><linearGradient id="ln" x2="1"><stop stop-color="{RED}" stop-opacity="0"/><stop offset=".5" stop-color="{EMB}"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></linearGradient><linearGradient id="bd" x2="1" y2="1"><stop stop-color="#5A4BD6"/><stop offset=".45" stop-color="#1D2250"/><stop offset="1" stop-color="#5A3FD0"/></linearGradient>'
    return d,f'<rect width="{w}" height="{h}" fill="url(#m)"/>'
def frame(w,h,r=18): return f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{r-1}" fill="none" stroke="url(#bd)" stroke-width="2"/>'
SEG={"a":"M4 0H20","b":"M24 4V20","c":"M24 28V44","d":"M4 48H20","e":"M0 28V44","f":"M0 4V20","g":"M4 24H20"}
DG={"1":"bc","2":"abged","3":"abgcd","4":"fgbc","5":"afgcd","6":"afgedc","7":"abc","8":"abcdefg","9":"abcdfg","0":"abcdef"}
def digit(n,x,y,s=1,on=RED,cls=""):
    off="".join(SEG.values()); lit="".join(SEG[k] for k in DG[n])
    return f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke-width="5" stroke-linecap="round"><path d="{off}" stroke="{RED}" stroke-opacity=".09"/><g class="{cls}"><path d="{lit}" stroke="{on}" stroke-width="12" stroke-opacity=".16"/><path d="{lit}" stroke="{on}"/></g></g>'

def header():
    w,h=860,270; d,b=panel(w,h); s=round(100*660/raw(BD,100,"Bengühan")[0],1); nm=raw(BD,s,"Bengühan")[1]; X,Y=44,164
    d+=f'<clipPath id="n"><path transform="translate({X} {Y})" d="{nm}"/></clipPath><linearGradient id="sw" x2="1"><stop stop-color="#8B6CFF" stop-opacity="0"/><stop offset=".5" stop-color="#8B6CFF"/><stop offset="1" stop-color="#8B6CFF" stop-opacity="0"/></linearGradient><radialGradient id="gl"><stop stop-color="{RED}" stop-opacity=".5"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient><radialGradient id="g2"><stop stop-color="#2F55FF" stop-opacity=".38"/><stop offset="1" stop-color="#2F55FF" stop-opacity="0"/></radialGradient>'
    b+=f'<ellipse class="g" cx="640" cy="-10" rx="420" ry="190" fill="url(#gl)"/>'
    b+=f'<ellipse class="g g2" cx="150" cy="300" rx="430" ry="170" fill="url(#g2)"/>'
    for i,(y,ww,o) in enumerate([(66,520,.5),(196,680,.42),(250,420,.3)]): b+=f'<rect class="s s{i}" x="{-ww}" y="{y}" width="{ww}" height="2" fill="url(#ln)" opacity="{o}"/>'
    b+=f'<g clip-path="url(#n)"><rect width="{w}" height="{h}" y="0" fill="#F7F6FF"/><g class="sw"><rect x="-240" width="200" height="{h}" fill="url(#sw)" transform="skewX(-14)"/></g></g>'
    b+=tx(MD,27,"I build apps.",48,230,CREAM)+tx(RG,27,"Computer engineering, BAU",48+raw(MD,27,"I build apps.  ")[0],230,MUTE)
    css="""@keyframes s{to{transform:translateX(1560px)}}.s{animation:s 15s linear infinite}.s1{animation-duration:21s;animation-delay:-9s}.s2{animation-duration:18s;animation-delay:-14s}
@keyframes sw{0%,35%{transform:none}75%,100%{transform:translateX(1160px)}}.sw{animation:sw 9s ease-in-out infinite}
@keyframes g{50%{transform:translateX(-190px)}}.g{animation:g 14s ease-in-out infinite}@keyframes g2{50%{transform:translateX(260px)}}.g2{animation:g2 18s ease-in-out infinite}"""
    save("header",w,h,css,f'<defs>{d}</defs><g clip-path="url(#c)">{b}</g>{frame(w,h)}',"Bengühan. I build apps. Computer engineering, BAU.")

def project(i,p):
    k,fl,t,ds,rt,live=p; w,h=860,132; d,b=panel(w,h)
    b+=f'<rect class="s" x="-600" y="{h-3}" width="600" height="3" fill="url(#ln)"/>' if live else ""
    b+=f'<path d="M112 0V{h}" stroke="#000" stroke-opacity=".6" stroke-width="3"/><path d="M114.5 0V{h}" stroke="#8FA0FF" stroke-opacity=".14"/>'
    b+=digit(fl,44,42,1,RED,"" if live else "dim")+tx(BD,38,t,144,62,CREAM if live else MUTE)+tx(RG,23,ds,145,99,MUTE if live else "#7A7CA8")
    rw=raw(MD,23,rt)[0]
    if live: b+=tx(MD,23,rt,776,75,EMB,1)+f'<g class="go"><path d="M792 76l14-14M795 62h11v11" fill="none" stroke="{EMB}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>'
    else: b+=tx(MD,23,rt,808,75,"#7A7CA8",1)
    css="@keyframes s{to{transform:translateX(1460px)}}.s{animation:s 9s linear infinite}@keyframes go{0%,70%,100%{transform:none}85%{transform:translate(4px,-4px)}}.go{animation:go 4s ease-in-out infinite}@keyframes dim{0%,100%{opacity:.25}50%{opacity:.75}}.dim{opacity:.5;animation:dim 4s ease-in-out infinite}"
    save(k,w,h,css,f'<defs>{d}</defs><g clip-path="url(#c)">{b}</g>{frame(w,h)}',f"{t}: {ds}. {rt}")

def badge(n,t,bg,fg="#FFFFFF"):
    "README'deki düz rozetler"
    import re
    x=14; b=""
    for ch in t.upper():
        ww,_=raw(BD,13,ch); b+=tx(BD,13,ch,x,20.6,fg) if ch!=" " else ""; x+=ww+1.6
    w=round(x+12); save(n,w,32,"",f'<rect width="{w}" height="32" rx="5" fill="{bg}"/>'+b,t)

def window():
    "gece, pencere, çalışma masası"
    import random; R=random.Random(7); w,h=400,440; d,_=panel(w,h)
    d+=f'<linearGradient id="sk" x2="0" y2="1"><stop stop-color="#05060F"/><stop offset=".45" stop-color="#141A4A"/><stop offset=".8" stop-color="#4B2FA8"/><stop offset="1" stop-color="#A77BFF"/></linearGradient><clipPath id="wi"><rect x="34" y="30" width="332" height="262"/></clipPath><radialGradient id="mg"><stop stop-color="{EMB}" stop-opacity=".45"/><stop offset="1" stop-color="{EMB}" stop-opacity="0"/></radialGradient>'
    b='<rect width="400" height="440" fill="#06060F"/><g clip-path="url(#wi)"><rect x="34" y="30" width="332" height="262" fill="url(#sk)"/><circle class="sun" cx="262" cy="206" r="46" fill="#E9E3FF"/>'
    x=30
    while x<370:
        ww=R.choice([26,34,42]); hh=R.randint(50,120); b+=f'<rect x="{x}" y="{292-hh}" width="{ww}" height="{hh}" fill="#2C2A78"/>'; x+=ww
    x=26
    while x<370:
        ww=R.choice([40,52,60]); hh=R.randint(40,150); b+=f'<rect x="{x}" y="{292-hh}" width="{ww-4}" height="{hh}" fill="#0B0D26"/>'
        for yy in range(292-hh+12,284,15):
            for xx in range(x+8,x+ww-12,12):
                if R.random()<.33: b+=f'<rect{" class=tw".replace("tw",chr(34)+"tw"+chr(34)) if R.random()<.4 else ""} style="animation-delay:-{R.random()*8:.1f}s" x="{xx}" y="{yy}" width="5" height="7" fill="#C9B8FF"/>'
        x+=ww
    b+="".join(f'<rect x="34" y="{y}" width="332" height="5" fill="#06060F" opacity=".82"/>' for y in range(38,176,12))+'</g>'
    b+='<path d="M200 30V292" stroke="#0B0C20" stroke-width="9"/><rect x="34" y="30" width="332" height="262" fill="none" stroke="#171A42" stroke-width="9"/><path d="M350 38V214" stroke="#3A3B80" stroke-width="2"/><circle cx="350" cy="218" r="4" fill="#6B62C9"/>'
    # masa, ekran, kupa, lamba
    b+=f'<ellipse class="gl" cx="188" cy="290" rx="190" ry="120" fill="url(#mg)"/><rect y="384" width="400" height="56" fill="#0A0B1E"/><path d="M0 384H400" stroke="#4A45A8" stroke-width="2"/><path d="M176 352h32l6 30h-44z" fill="#11132E"/><rect x="150" y="380" width="84" height="6" rx="3" fill="#191C44"/><rect x="92" y="222" width="200" height="134" rx="9" fill="#05050E" stroke="#3A3B80" stroke-width="3"/>'
    for i,(ind,ln,c) in enumerate([(0,70,"#8B6CFF"),(12,110,"#F1F0FF"),(12,84,"#7FA0FF"),(24,96,"#F1F0FF"),(24,58,"#9C9EC7"),(12,40,"#7FA0FF"),(0,24,"#8B6CFF")]):
        b+=f'<rect class="c c{i}" x="{108+ind}" y="{238+i*15}" width="{ln}" height="6" rx="3" fill="{c}"/>'
    b+=f'<rect class="cu" x="138" y="326" width="7" height="12" fill="{RED}"/><path d="M316 352h30v24a8 8 0 0 1-8 8h-14a8 8 0 0 1-8-8z" fill="#7C5CFF"/><path d="M346 358h5a7 7 0 0 1 0 15h-5" fill="none" stroke="#7C5CFF" stroke-width="4"/><g fill="none" stroke="#F1F0FF" stroke-width="2.5" stroke-linecap="round" opacity=".5"><path class="st" d="M325 344q-5-8 0-15t0-15"/><path class="st s2" d="M337 344q-5-8 0-15t0-15"/></g><path d="M30 384h36M48 384V318L70 292" fill="none" stroke="#3A3B80" stroke-width="4" stroke-linecap="round"/><path d="M58 280l28 22-6 10-32-24z" fill="#7C5CFF"/>'
    css="@keyframes tw{0%,60%,100%{opacity:1}70%,90%{opacity:.15}}.tw{animation:tw 9s linear infinite}@keyframes gl{50%{opacity:.7}}.gl{animation:gl 5s ease-in-out infinite}@keyframes cu{0%,50%{opacity:1}51%,100%{opacity:0}}.cu{animation:cu 1.1s linear infinite}@keyframes st{0%{transform:translateY(6px);opacity:0}40%{opacity:1}100%{transform:translateY(-10px);opacity:0}}.st{animation:st 4s ease-in-out infinite}.s2{animation-delay:-2s}.c{transform-box:fill-box;transform-origin:0 50%}"
    for i in range(7): css+=f"@keyframes c{i}{{0%,{3+i*9}%{{transform:scaleX(0)}}{10+i*9}%,94%{{transform:none}}98%,100%{{transform:scaleX(0)}}}}.c{i}{{animation:c{i} 12s ease-out infinite}}"
    save("window",w,h,css,f'<defs>{d}</defs><g clip-path="url(#c)">{b}</g>{frame(w,h)}',"A desk by a city window at night, code on the screen")

def stats():
    "dil dağılımı (herkese açık depolar, GitHub'dan canlı okunur) + birkaç sayı"
    import json,collections
    q='{user(login:"Benguhan"){createdAt repositories(first:100,privacy:PUBLIC,ownerAffiliations:OWNER,isFork:false){totalCount nodes{languages(first:10){edges{size node{name}}}}}}}'
    u=json.loads(subprocess.run(["gh","api","graphql","-f","query="+q],capture_output=True,text=True,check=True).stdout)["data"]["user"]
    c=collections.Counter()
    for r in u["repositories"]["nodes"]:
        for e in r["languages"]["edges"]: c[e["node"]["name"]]+=e["size"]
    tot=sum(c.values()); top=c.most_common(5); w,h=860,264; d,b=panel(w,h); css="@keyframes b{from{transform:scaleX(0)}}.b{transform-origin:182px 0;animation:b 1.4s cubic-bezier(.2,.7,.2,1) both}"
    b+=f'<path d="M560 0V{h}" stroke="#000" stroke-opacity=".6" stroke-width="3"/><path d="M562.5 0V{h}" stroke="#8FA0FF" stroke-opacity=".14"/>'
    b+=tx(BD,22,"Languages",36,46,CREAM)+tx(RG,17,"public repositories",36+raw(BD,22,"Languages  ")[0],46,MUTE)
    mx=top[0][1]
    for i,(n,v) in enumerate(top):
        y=70+i*36; bw=270*v/mx
        b+=tx(MD,19,n,36,y+17,CREAM)+f'<rect class="b" style="animation-delay:{i*.1:.1f}s" x="182" y="{y+3}" width="{bw:.0f}" height="16" rx="4" fill="#7C5CFF"/>'+tx(MD,18,f"{100*v/tot:.0f}%",182+bw+12,y+17,MUTE)
    for i,(n,t) in enumerate([("1","app on the App Store"),(str(u["repositories"]["totalCount"]),"public repositories"),(u["createdAt"][:4],"joined GitHub")]):
        b+=tx(BD,36,n,596,62+i*76,CREAM)+tx(RG,18,t,597,86+i*76,MUTE)
    save("stats",w,h,css,f'<defs>{d}</defs><g clip-path="url(#c)">{b}</g>{frame(w,h)}',"Languages in public repositories: "+", ".join(f"{n} {100*v/tot:.0f}%" for n,v in top))

header(); window(); stats()
badge("linkedin","LinkedIn","#6D4AF0"); badge("appstore","App Store","#1D2250")
for n,t in (("reactnative","React Native"),("expo","Expo")): badge(n,t,"#161A3D" if n=="expo" else "#5A3FD0")
for i,p in enumerate(PROJECTS): project(i,p)
