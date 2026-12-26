import asyncio,random,math
from playwright.async_api import async_playwright
F='node_modules/@fontsource'
CSS=f'''
@import url("{F}/fraunces/900-italic.css");@import url("{F}/fraunces/700-italic.css");@import url("{F}/permanent-marker/400.css");
@import url("{F}/anton/400.css");@import url("{F}/kalam/700.css");@import url("{F}/montserrat/800.css");@import url("{F}/montserrat/600.css");
@import url("{F}/caveat-brush/400.css");@import url("{F}/inter/400.css");@import url("{F}/inter/600.css");
*{{margin:0;padding:0;box-sizing:border-box}} body{{position:relative;overflow:hidden;font-family:Montserrat}} .a{{position:absolute}}
.logo{{position:absolute;display:flex;align-items:center;gap:14px;font:800 24px/1.05 Montserrat;letter-spacing:.3px}}
.logo i{{width:58px;height:58px;border-radius:50%;background:#fff url(icon.png) center/cover;display:block}}
'''
def logo(style,color='#fff',one='#EE7868',ring=''):
    return f'<div class="logo" style="{style};color:{color}"><i style="{ring}"></i><div>THE TRAINING<br>NOTEBOOK <span style="color:{one}">ONE</span></div></div>'
P={}
# ---------- 0 Christmas
random.seed(4)
def snow(w,h,n):
    return ''.join(f'<circle cx="{random.random()*w:.0f}" cy="{random.random()*h:.0f}" r="{random.choice([2,3,3,4,6]):d}" fill="#fff" opacity="{random.uniform(.15,.65):.2f}"/>' for _ in range(n))
def kb(x,y,s,c,d):
    return f'''<g transform="translate({x},{y}) scale({s})"><path d="M-46,62 C-70,-20 -48,-62 0,-62 C48,-62 70,-20 46,62" fill="none" stroke="{d}" stroke-width="26"/>
    <path d="M-62,40 C-118,78 -118,190 -58,214 L58,214 C118,190 118,78 62,40 Z" fill="{c}"/><path d="M-78,90 C-92,130 -82,170 -60,186" stroke="#fff" stroke-width="10" stroke-linecap="round" fill="none" opacity=".45"/>
    <path d="M-72,48 C-40,20 40,20 72,48 C60,66 44,44 26,62 C10,78 -8,48 -26,64 C-44,78 -56,56 -72,48Z" fill="#fff"/></g>'''
def plate(x,y,r,c,d,t):
    return f'''<g transform="translate({x},{y})"><circle r="{r}" fill="{c}"/><circle r="{r*.8}" fill="none" stroke="{d}" stroke-width="{r*.05}"/><circle r="{r*.36}" fill="{d}"/><circle r="{r*.15}" fill="#0E3A2D"/>
    <text y="{-r*.45}" text-anchor="middle" font-family="Anton" font-size="{r*.32}" fill="{d}">{t}</text><text y="{r*.66}" text-anchor="middle" font-family="Anton" font-size="{r*.22}" fill="{d}">LB</text>
    <path d="M{-r*.86},{-r*.42} A{r*.95},{r*.95} 0 0 1 {-r*.3},{-r*.9}" stroke="#fff" stroke-width="10" stroke-linecap="round" fill="none" opacity=".5"/></g>'''
def db(x,y,s,c,d):
    return f'''<g transform="translate({x},{y}) scale({s})"><rect x="-13" y="-70" width="26" height="150" rx="6" fill="#D9DDE0"/>
    <path d="M-66,-104 L-48,-124 L48,-124 L66,-104 L66,-62 L48,-44 L-48,-44 L-66,-62Z" fill="{c}"/><path d="M-66,66 L-48,48 L48,48 L66,66 L66,108 L48,128 L-48,128 L-66,108Z" fill="{c}"/>
    <path d="M-62,-108 C-40,-136 40,-136 62,-108 C46,-92 34,-112 14,-96 C-4,-84 -20,-110 -36,-98 C-48,-90 -56,-98 -62,-108Z" fill="#fff"/><path d="M-50,-92 L-50,-68" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".5"/></g>'''
def string(x,y1,cap=None): return f'<line x1="{x}" y1="0" x2="{x}" y2="{y1}" stroke="#E8C66A" stroke-width="5"/>'
def xmas(w,h,dy,ty):
    o=dy
    s=string(215,190+o)+string(445,360+o)+string(690,130+o)+string(880,330+o)
    s+=kb(215,240+o,.92,'#C63B32','#9E2A24')+plate(445,520+o,160,'#E3B64B','#8C6416','45')+db(690,260+o,1.0,'#F5EEDC','#ccc')+kb(880,385+o,.78,'#F5EEDC','#CFC5AC')
    return w,h,f'''<body style="width:{w}px;height:{h}px;background:radial-gradient(circle at 50% 35%,#1B5A45,#0E3A2D 70%)"><svg class="a" width="{w}" height="{h}">{snow(w,h,130)}{s}</svg>
    <div class="a" style="top:{ty}px;width:100%;text-align:center;font:italic 900 142px/1 Fraunces;color:#F9F2E1">Merry<br>Christmas</div>
    <div class="a" style="top:{ty+310}px;width:100%;text-align:center;font:600 36px/1.35 Montserrat;color:#F9F2E1">to every personal trainer<br>who shows up for other people.</div>
    {logo(f"left:404px;top:{ty+436}px",'#F9F2E1','#F0A493')}</body>'''
P['0_xmas']=xmas(1080,1350,0,735)
P['0_xmas_story']=xmas(1080,1920,190,1010)
# ---------- 1 Sunday, full photo + marker
rays=''.join(f'<line x1="{620+235*math.cos(a):.0f}" y1="{640+290*math.sin(a):.0f}" x2="{620+(325 if i%2 else 295)*math.cos(a):.0f}" y2="{640+(385 if i%2 else 355)*math.sin(a):.0f}" stroke="#FFD84D" stroke-width="15" stroke-linecap="round"/>' for i,a in enumerate([math.radians(d) for d in (-165,-142,-119,-96,-73,-50,-27)]))
P['1_newbest']=(1080,1920,f'''<body style="width:1080px;height:1920px;background:#000"><div class="a" style="top:0;left:0;width:1080px;height:201px;overflow:hidden"><img class="a" src="clap.jpg" style="width:1080px;height:1920px;top:-1719px;left:0;transform:scaleY(-1)"></div>
<img class="a" src="clap.jpg" style="width:1080px;height:1920px;top:200px;left:0">
<div class="a" style="inset:0;background:linear-gradient(transparent 52%,rgba(20,8,4,.82) 74%)"></div>
<div class="a" style="left:0;width:1080px;top:1285px;text-align:center;font:400 106px/1.1 'Permanent Marker';color:#fff;transform:rotate(-3deg)">Your client just<br><span style="color:#FFD84D">beat her best.</span></div>
{logo("left:404px;top:1572px")}</body>''')
# ---------- 2 Monday, giant number
names=['4 Week Wave Strength','5x5 Linear Strength','Active Aging Strength']
P['2_programs']=(1080,1920,f'''<body style="width:1080px;height:1920px;background:#fff">
<div class="a" style="left:-6px;width:1080px;text-align:center;top:300px;font:400 1000px/1 Anton;letter-spacing:-16px;color:#0E7A6F">20</div>
<div class="a" style="left:120px;top:1395px;font:800 60px/1.12 Montserrat;color:#161618;width:860px">programs ready to go<br>before January walks in.</div>
{logo("left:120px;top:1570px",'#161618','#C9523F','border:3px solid #0E7A6F')}</body>''')
# ---------- 3 Tuesday, messages
def b(t,m=0): return f'<div style="align-self:{"flex-end" if m else "flex-start"};background:{"#0E7A6F" if m else "#E9E9EB"};color:{"#fff" if m else "#111"};font:400 46px/1.22 Inter;padding:21px 34px;border-radius:42px;max-width:800px">{t}</div>'
P['3_messages']=(1080,1350,f'''<body style="width:1080px;height:1350px;background:#fff">
<div class="a" style="top:120px;width:100%;text-align:center;font:600 30px Inter;color:#8A8A8E">Fri, Jan 1 · 6:02 AM</div>
<div class="a" style="left:120px;top:180px;width:840px;display:flex;flex-direction:column;gap:18px">
{b("Happy new year!! 🎉")}{b("Ok I'm ready. Can I start Monday?")}{b("Do you do 6 AMs?")}{b("And what do I need to send you?")}{b("One link. Fill it in and we're on.",1)}</div>
<div class="a" style="left:0;bottom:0;width:1080px;height:400px;background:#111"></div>
<div class="a" style="left:120px;top:990px;font:800 74px/1.08 Montserrat;color:#fff">January is about<br>to text you.</div>
{logo("left:120px;top:1175px")}</body>''')
# ---------- 4 Wednesday, wall calendar
rows=[('6 AM','Priya',''),('7 AM','David',''),('8 AM','','q'),('9 AM','Marcus',''),('5 PM','Jessica','')]
rh=''.join(f'<div style="display:flex;align-items:center;height:134px;border-bottom:3px solid #E5DDCD"><span style="font:800 32px Montserrat;color:#9A8F7C;width:150px">{t}</span><span style="font:700 66px/1 Kalam;color:{"#C63B32" if q else "#1D3F8F"};padding-top:12px">{n or "who??"}</span></div>' for t,n,q in rows)
P['4_calendar']=(1080,1920,f'''<body style="width:1080px;height:1920px;background:#D8B48A;background-image:repeating-linear-gradient(92deg,rgba(120,75,30,.10) 0 3px,transparent 3px 26px,rgba(120,75,30,.07) 26px 28px,transparent 28px 61px)">
<div class="a" style="left:140px;top:330px;width:800px;height:1000px;background:#FFFDF7;border-radius:10px;transform:rotate(-2.2deg);box-shadow:0 30px 60px rgba(60,30,5,.45)">
<div style="background:#C63B32;color:#fff;height:250px;border-radius:10px 10px 0 0;display:flex;align-items:center;justify-content:space-between;padding:20px 56px 0"><span style="font:800 50px/1.1 Montserrat">JANUARY<br>MONDAY</span><span style="font:400 200px/1 Anton">4</span></div>
<div style="padding:26px 56px">{rh}</div>
<svg class="a" style="left:172px;top:533px" width="380" height="150"><path d="M20,78 C10,10 330,-6 350,64 C366,132 50,148 22,92 C12,58 90,24 190,16" fill="none" stroke="#C63B32" stroke-width="8" stroke-linecap="round"/></svg>
<div class="a" style="left:190px;top:-26px;width:26px;height:80px;border-radius:14px;background:#444"></div><div class="a" style="right:190px;top:-26px;width:26px;height:80px;border-radius:14px;background:#444"></div></div>
<div class="a" style="left:0;width:1080px;text-align:center;top:1410px;font:800 70px/1.1 Montserrat;color:#3A2410">Who's your 8 AM?</div>
{logo("left:404px;top:1530px",'#3A2410','#A5301F')}</body>''')
# ---------- 5 Thursday NYE
P['5_nye']=(1080,1350,f'''<body style="width:1080px;height:1350px;background:#000"><img class="a" src="b206_8.jpg" style="width:1080px;top:-400px;filter:contrast(1.06) saturate(1.1)">
<div class="a" style="inset:0;background:linear-gradient(transparent 55%,rgba(0,0,0,.88) 84%)"></div>
<div class="a" style="left:0;width:1080px;text-align:center;top:880px;font:400 142px/1.08 Anton;color:#fff;letter-spacing:1px">LAST LIFT<br>OF 2026</div>
<div class="a" style="left:0;width:1080px;text-align:center;top:1196px;font:600 32px/1.3 Montserrat;color:#fff">What did your clients do this year<br>that they couldn't do in January?</div></body>''')
# ---------- 6 Friday, 2027
def z(x,y): return f'<g transform="translate({x},{y})"><circle r="205" fill="#F8F3E8"/><circle r="172" fill="none" stroke="#0E7A6F" stroke-width="8"/><circle r="64" fill="#0E7A6F"/><circle r="64" fill="none" stroke="#F8F3E8" stroke-width="6"/><circle r="26" fill="#F8F3E8"/>'+''.join(f'<rect x="-9" y="-150" width="18" height="52" rx="9" fill="#0E7A6F" transform="rotate({a})"/>' for a in range(0,360,45))+'</g>'
P['6_2027']=(1080,1350,f'''<body style="width:1080px;height:1350px;background:#0E7A6F">
<svg class="a" width="1080" height="1350"><g font-family="Anton" font-size="470" fill="#F8F3E8" text-anchor="middle"><text x="330" y="600">2</text><text x="330" y="1050">2</text><text x="755" y="1050">7</text></g>{z(752,402)}</svg>
<div class="a" style="left:0;width:1080px;text-align:center;top:1090px;font:italic 700 66px/1.1 Fraunces;color:#F8F3E8">Happy New Year, coach.</div>{logo("left:404px;top:1186px",'#F8F3E8','#FFC2B4')}</body>''')
# ---------- 7 Saturday, snapshots
def pol(src,x,y,r,w,h,pos,cap): return f'<div class="a" style="left:{x}px;top:{y}px;width:{w}px;background:#fff;padding:22px 22px 0;transform:rotate({r}deg);box-shadow:0 18px 40px rgba(20,40,30,.35)"><div style="height:{h}px;background:url({src}) {pos};"></div><div style="font:700 44px/1 Kalam;color:#222;text-align:center;padding:26px 0 14px">{cap}</div><div class="a" style="left:50%;margin-left:-75px;top:-24px;width:150px;height:46px;background:rgba(255,240,170,.85);transform:rotate({-r*.8}deg)"></div></div>'
P['7_session']=(1080,1920,f'''<body style="width:1080px;height:1920px;background:#BFD8E6">
{pol("trx.jpg",100,320,-5,540,520,"40% 62%/760px","Tue 7 AM")}
{pol("spin.jpg",480,620,4,500,470,"50% 47%/820px","Thu 6 PM")}
{pol("bike.jpg",120,960,-3,480,400,"60% 24%/680px","Sat 9 AM")}
<div class="a" style="left:625px;top:1255px;font:400 82px/1.02 'Permanent Marker';color:#17324A;transform:rotate(-4deg)">Same<br>time<br>next<br>week?</div>
{logo("left:120px;top:1596px",'#17324A','#B8402F')}</body>''')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=None)
        for k,(w,h,html) in P.items():
            open(f'{k}.html','w').write(f'<!doctype html><meta charset=utf8><style>{CSS}</style>{html}')
            pg=await b.new_page(viewport={'width':w,'height':h}); await pg.goto(f'file:///home/claude/w/{k}.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'{k}.png'); await pg.close()
        await b.close()
asyncio.run(main())
