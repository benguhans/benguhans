"""Üst kısmı, proje listesini ve eski projelerin küçük kartlarını çizer (koyu + açık):  python3 tools/top.py   (Mac gerekir)
Yeni proje: simgesini tools/icons/<ad>.jpg olarak koy, PROJECTS'e bir satır ekle, README.md'deki bir proje bloğunu çoğalt."""
import os,subprocess,functools,base64,random
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+"/../img"
VER="-4"  # çizim değişince artır, README.md'de de değiştir: GitHub eski resmi önbellekte tutuyor
# (dosya adı, ad, açıklama, sağdaki yazı, tıklanır mı)
PROJECTS=[
 ("closetra","Closetra","Outfit ideas from the clothes you own","On the App Store",True),
 ("plotlist","Plotlist","Track movies, series, books and podcasts","On the App Store",True),
 ("sonmasa","Son Masa","An okey game with a mystery to solve","Coming soon",True),
 ("upcoming","Next project","Something new is on the way","",False),
]
# eski projeler: ekran görüntüsü tools/shots/<ad>.jpg (660x440), simge 32x32 çizim
OLD=[
 ("kanban","Kanban",'<rect width="32" height="32" rx="8" fill="#1B2130"/><rect x="5" y="6" width="6" height="20" rx="2" fill="#FF6B6B"/><rect x="13" y="6" width="6" height="13" rx="2" fill="#FFC857"/><rect x="21" y="6" width="6" height="8" rx="2" fill="#51CF8A"/>'),
 ("pokedex","Pokédex",'<rect width="32" height="32" rx="8" fill="#D5303E"/><circle cx="16" cy="16" r="8.5" fill="#56B9EE" stroke="#FFF" stroke-width="3"/>'),
 ("valentine","Be My Valentine",'<rect width="32" height="32" rx="8" fill="#FFD3DA"/><path transform="translate(5.5 6) scale(.66)" d="M16 28C6 20 2 15 2 9.5A7 7 0 0 1 16 7a7 7 0 0 1 14 2.5C30 15 26 20 16 28z" fill="#F4728C" stroke="#3B1D18" stroke-width="3"/>'),
 ("guess","Guess the Number",'<rect width="32" height="32" rx="8" fill="#FFC533"/><path d="M11 12.5a5 5 0 1 1 7.5 4.3q-2.5 1.4-2.5 3.7" fill="none" stroke="#241A3D" stroke-width="3.5" stroke-linecap="round"/><circle cx="16" cy="25.5" r="2.2" fill="#241A3D"/>'),
 ("dice","Dice Roller",'<rect width="32" height="32" rx="8" fill="#14523F"/><rect x="6" y="6" width="20" height="20" rx="5" fill="#FBF3E2"/><g fill="#C8342F"><circle cx="11.5" cy="11.5" r="2"/><circle cx="16" cy="16" r="2"/><circle cx="20.5" cy="20.5" r="2"/></g>'),
 ("kidzone","KidZone",'<rect width="32" height="32" rx="8" fill="#6200EE"/><path d="M12 8v16M21 8l-9 9M15 14.5L21.5 24" fill="none" stroke="#FFF" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'),
]
THEMES={"dark":dict(ink="#F0F0F5",sub="#9A9AA6",dim="#6E6E7A",line="#4A4A57",acc="#9B86FF"),
        "light":dict(ink="#1B1B22",sub="#5E5E6A",dim="#7C7C88",line="#CDCDD6",acc="#6D4DF2")}
LI,RG,MD="AvenirNext-UltraLight","AvenirNext-Regular","AvenirNext-Medium"

if not os.path.exists(HERE+"/glyph"): subprocess.run(["swiftc","-O",HERE+"/glyph.swift","-o",HERE+"/glyph"],check=True)
@functools.lru_cache(None)
def raw(f,s,t):
    r=subprocess.run([HERE+"/glyph",f,str(s),t],capture_output=True,text=True,check=True).stdout.split("\n"); return float(r[0]),r[1]
def tx(f,s,t,x,y,fill,anchor=0):
    w,d=raw(f,s,t); return f'<path transform="translate({x-w*anchor:.1f} {y})" d="{d}" fill="{fill}"/>'
def save(n,th,w,h,css,b,label):
    label=label.replace("&","&amp;")
    open(f"{OUT}/{n}{VER}-{th}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}"><title>{label}</title><style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{b}</svg>')

def intro(th,c):
    "ince çizgili gece masası; isim ekranda"
    R=random.Random(4); w,h=860,276; g=236
    d=f'<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" x2="860"><stop stop-color="{c["line"]}" stop-opacity="0"/><stop offset=".08" stop-color="{c["line"]}"/><stop offset=".92" stop-color="{c["line"]}"/><stop offset="1" stop-color="{c["line"]}" stop-opacity="0"/></linearGradient></defs>'
    b=f'<g fill="none" stroke="{c["line"]}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'
    b+=f'<path class="d" pathLength="1" stroke="url(#g)" d="M0 {g}.01H860"/>'
    sky="M596 236V176h34v-22h8v-12h12v12h8v82M658 190h36v46M694 190v-68h10v-14h16v14h10v114M730 164h40v72M770 164v-28l22-14v114M792 186h32v50"
    b+=f'<path class="d" style="animation-delay:.3s" pathLength="1" d="{sky}"/>'
    b+=f'<rect class="d" pathLength="1" x="44" y="18" width="492" height="190" rx="14"/><path class="d" style="animation-delay:.6s" pathLength="1" d="M274 208l-7 28M306 208l7 28"/>'
    b+='<path d="M556 214h20v13a9 9 0 0 1-9 9h-2a9 9 0 0 1-9-9zM576 218h3a5 5 0 0 1 0 10h-3"/><path class="st" d="M562 206q-4-5 0-10t0-10"/><path class="st s2" d="M570 206q-4-5 0-10t0-10"/></g>'
    b+=f'<path d="M812 48a19 19 0 1 0 12 30a16 16 0 0 1-12-30z" fill="none" stroke="{c["sub"]}" stroke-width="1.5" stroke-linejoin="round"/>'
    for x,y in ((612,96),(652,52),(690,82),(738,40),(764,92),(630,30)): b+=f'<circle class="tw" style="animation-delay:-{R.random()*7:.1f}s" cx="{x}" cy="{y}" r="1.3" fill="{c["sub"]}"/>'
    for x,y in ((608,190),(619,206),(644,170),(644,188),(670,204),(682,218),(706,138),(718,154),(706,170),(718,188),(706,206),(743,180),(756,196),(743,212),(781,150),(781,172),(781,196),(803,202),(813,218)):
        b+=f'<rect class="tw" style="animation-delay:-{R.random()*7:.1f}s" x="{x-1.5}" y="{y-2.5}" width="3" height="5" rx=".8" fill="{c["acc"] if R.random()<.35 else c["sub"]}"/>'
    t="Hello, my name is Bengühan"; ww=raw(RG,30,t)[0]; assert ww<430,ww
    b+='<g class="nm">'+tx(RG,30,t,78,80,c["ink"])+f'</g><rect class="cu" x="{78+ww+8:.0f}" y="57" width="1.5" height="28" fill="{c["acc"]}"/>'
    rows=["Customer & AI Support Consultant", "Before that: game and frontend development", "After hours, I build my own apps"]
    for i,v in enumerate(rows): b+=f'<g class="r" style="animation-delay:{1.5+i*.25:.2f}s">'+tx(RG,19,v,79,120+i*31,c["sub"])+"</g>"
    css="@keyframes d{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}.d{stroke-dasharray:1;animation:d 1.8s ease-in-out both}@keyframes nm{from{clip-path:inset(-20% 100% -40% 0)}to{clip-path:inset(-20% -5% -40% 0)}}.nm{animation:nm 1.4s steps(26) both}@keyframes r{from{opacity:0}to{opacity:1}}.r{animation:r .7s ease-out both}@keyframes tw{0%,60%,100%{opacity:.9}75%{opacity:.2}}.tw{animation:tw 7s ease-in-out infinite}@keyframes cu{0%,50%{opacity:1}51%,100%{opacity:0}}.cu{animation:cu 1.2s linear infinite}@keyframes st{0%{transform:translateY(5px);opacity:0}40%{opacity:1}100%{transform:translateY(-7px);opacity:0}}.st{animation:st 4.5s ease-in-out infinite}.s2{animation-delay:-2.2s}"
    save("intro",th,w,h,css,d+b,t+". "+". ".join(rows))

def project(th,c,i,p):
    k,t,ds,rt,link=p; w,h=860,92; b=f'<path d="M84 .75H860" stroke="{c["line"]}" stroke-opacity=".6"/>' if i else ""
    f=f"{HERE}/icons/{k}.jpg"
    if os.path.exists(f): b+=f'<clipPath id="i"><rect x="4" y="20" width="52" height="52" rx="12"/></clipPath><image clip-path="url(#i)" x="4" y="20" width="52" height="52" href="data:image/jpeg;base64,{base64.b64encode(open(f,"rb").read()).decode()}"/><rect x="4.5" y="20.5" width="51" height="51" rx="11.5" fill="none" stroke="{c["line"]}" stroke-opacity=".7"/>'
    else: b+=f'<rect x="4.75" y="20.75" width="50.5" height="50.5" rx="11.5" fill="none" stroke="{c["line"]}" stroke-width="1.5" stroke-dasharray="4 5"/><path class="p" d="M30 39v14M23 46h14" stroke="{c["dim"]}" stroke-width="1.5" stroke-linecap="round"/>'
    b+=tx(MD,25,t,84,42,c["ink"] if link else c["dim"])+tx(RG,19,ds,84,70,c["sub"] if link else c["dim"])
    if rt: b+=tx(RG,19,rt,824 if link else 856,52,c["sub"],1)
    if link: b+=f'<path class="go" d="M838 46h16M848 40l6 6-6 6" fill="none" stroke="{c["acc"]}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
    save(k,th,w,h,"@keyframes go{0%,70%,100%{transform:none}85%{transform:translateX(4px)}}.go{animation:go 4s ease-in-out infinite}@keyframes p{50%{opacity:.35}}.p{animation:p 4s ease-in-out infinite}",b,f"{t}: {ds}. {rt}".strip())

def old(th,c,p):
    k,t,ic=p; w,h=420,340
    b=f'<clipPath id="s"><rect x="2" y="2" width="416" height="277" rx="16"/></clipPath><image clip-path="url(#s)" x="2" y="2" width="416" height="277.3" href="data:image/jpeg;base64,{base64.b64encode(open(f"{HERE}/shots/{k}.jpg","rb").read()).decode()}"/><rect x="2" y="2" width="416" height="277" rx="16" fill="none" stroke="{c["line"]}" stroke-width="1.5"/>'
    b+=f'<g transform="translate(4 294)">{ic}</g>'+tx(MD,25,t,48,319,c["ink"])
    b+=f'<path d="M392 310h18M404 304l6 6-6 6" fill="none" stroke="{c["acc"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    save("old-"+k,th,w,h,"",b,t)

for th,c in THEMES.items():
    intro(th,c)
    for i,p in enumerate(PROJECTS): project(th,c,i,p)
    for p in OLD: old(th,c,p)
