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
    if live: b+=tx(MD,23,rt,776,75,EMB,1)+f'<g class="go"><path d="M792 76l14-14M795 62h11v11" fill="none" stroke="{EMB}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>'
    else: b+=tx(MD,23,rt,808,75,"#7E7E8C",1)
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
    "gece masası: ekranda isim + kısa tanıtım"
    import random; R=random.Random(11); w,h=860,452; d,_=panel(w,h)
    d+='<linearGradient id="sk" x2="0" y2="1"><stop stop-color="#050507"/><stop offset=".6" stop-color="#0B0C14"/><stop offset="1" stop-color="#1B1C33"/></linearGradient><clipPath id="wi"><rect x="30" y="26" width="800" height="300"/></clipPath><radialGradient id="mg"><stop stop-color="#7F86C9" stop-opacity=".2"/><stop offset="1" stop-color="#7F86C9" stop-opacity="0"/></radialGradient>'
    b='<rect width="860" height="452" fill="#060607"/><g clip-path="url(#wi)"><rect x="30" y="26" width="800" height="300" fill="url(#sk)"/><circle cx="752" cy="104" r="30" fill="#E8E8F0"/><circle cx="764" cy="96" r="26" fill="#07070B"/>'
    for _i in range(26): b+=f'<circle class="tw" style="animation-delay:-{R.random()*9:.1f}s" cx="{R.randint(36,824)}" cy="{R.randint(32,170)}" r="1.4" fill="#fff"/>'
    for col,lo,hi,lit in (("#12131C",90,170,0),("#0A0A0F",50,130,1)):
        x=26
        while x<830:
            ww=R.choice([40,52,64]); hh=R.randint(lo,hi); b+=f'<rect x="{x}" y="{326-hh}" width="{ww-3*lit}" height="{hh}" fill="{col}"/>'
            if lit:
                for yy in range(326-hh+12,318,16):
                    for xx in range(x+9,x+ww-12,13):
                        if R.random()<.3: b+=f'<rect{" class="+chr(34)+"tw"+chr(34) if R.random()<.35 else ""} style="animation-delay:-{R.random()*9:.1f}s" x="{xx}" y="{yy}" width="5" height="7" fill="{R.choice(["#D9D9E6","#D9D9E6","#9C8CFF"])}"/>'
            x+=ww
    b+='</g><path d="M694 26V326" stroke="#101014" stroke-width="8"/><rect x="30" y="26" width="800" height="300" fill="none" stroke="#17171C" stroke-width="8"/>'
    b+='<ellipse class="gl" cx="360" cy="230" rx="430" ry="240" fill="url(#mg)"/><rect y="404" width="860" height="48" fill="#0C0C0F"/><path d="M0 404H860" stroke="#2C2C35" stroke-width="2"/>'
    b+='<path d="M326 366h68l12 38h-92z" fill="#15151A"/><rect x="290" y="398" width="140" height="8" rx="4" fill="#1F1F26"/><rect x="62" y="50" width="596" height="322" rx="14" fill="#09090B" stroke="#34343F" stroke-width="3"/><rect x="74" y="62" width="572" height="298" rx="6" fill="#0D0D11"/>'
    b+="".join(f'<circle cx="{96+i*18}" cy="82" r="5" fill="{c}"/>' for i,c in enumerate(["#3A3A46","#3A3A46","#8B6CFF"]))
    nm=raw(BD,74,"Bengühan"); b+='<g class="nm">'+tx(BD,74,"Bengühan",96,170,"#FFFFFF")+f'</g><rect class="cu" x="{96+nm[0]+12:.0f}" y="116" width="5" height="56" fill="#8B6CFF"/>'
    rows=[("studies","Computer Engineering, BAU"),("builds","mobile and web apps"),("shipped","Closetra, on the App Store"),("next","something new...")]
    css="@keyframes nm{0%{clip-path:inset(-20% 100% -40% 0)}100%{clip-path:inset(-20% -5% -40% 0)}}.nm{animation:nm 1.3s steps(8) both}"
    for i,(k,v) in enumerate(rows):
        y=226+i*35; b+=f'<g class="r" style="animation-delay:{1.4+i*.45:.2f}s">'+tx(MO,20,k,97,y,"#8F8F9E")+tx(MO,20,v,97+W10,y,"#E9E9F0")+"</g>"
    b+='<path d="M738 368h38v26a10 10 0 0 1-10 10h-18a10 10 0 0 1-10-10z" fill="#26262E"/><path d="M776 376h6a8 8 0 0 1 0 18h-6" fill="none" stroke="#26262E" stroke-width="5"/><g fill="none" stroke="#E9E9F0" stroke-width="2.5" stroke-linecap="round" opacity=".45"><path class="st" d="M750 358q-6-9 0-17t0-17"/><path class="st s2" d="M764 358q-6-9 0-17t0-17"/></g>'
    css+="@keyframes r{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}.r{animation:r .4s ease-out both}@keyframes tw{0%,60%,100%{opacity:1}70%,90%{opacity:.15}}.tw{animation:tw 9s linear infinite}@keyframes gl{50%{opacity:.65}}.gl{animation:gl 6s ease-in-out infinite}@keyframes cu{0%,50%{opacity:1}51%,100%{opacity:0}}.cu{animation:cu 1.1s linear infinite}@keyframes st{0%{transform:translateY(6px);opacity:0}40%{opacity:1}100%{transform:translateY(-10px);opacity:0}}.st{animation:st 4s ease-in-out infinite}.s2{animation-delay:-2s}"
    save("about",w,h,css,f'<defs>{d}</defs><g clip-path="url(#c)">{b}</g>{frame(w,h)}',"Bengühan. "+". ".join(f"{k}: {v}" for k,v in rows))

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
