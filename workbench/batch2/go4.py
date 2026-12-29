"""Mon 11 Jan 2027: build a 6-exercise workout, REAL TIME, never sped up, never cut. build3.mp4: first tap 5.41 s, done 17.563 s (12.15 s)"""
from go3 import *
R2='/mnt/user-data/uploads/TTN Reels/04 Working files/ad_builds/stop_doing_this_v1/rec/'; B3=R2+'build3.mp4'; S2=R2+'start2.mp4'
S0,D0=5.41,12.15
HT4={
'x2':f'<div class="p" style="top:262px;text-align:left">{K("COACH,")}</div><div style="position:absolute;left:70px;top:348px;background:#111;border:6px solid #F5C84C;border-radius:30px;padding:8px 40px 14px;font:150px/1 SM;color:#F5C84C;letter-spacing:-4px;box-shadow:0 20px 50px rgba(0,0,0,.6)">00:15</div>'+H_('Watch me build<br>a <b>6-exercise<br>workout</b> in under<br>15 seconds.',558,80),
'rt':cap("<b>Real time.</b><br>Not sped up.",565),
'ap':f'<div class="p c" style="bottom:1355px;font-size:47px;white-space:nowrap"><b>The Training Notebook One</b><br><span style="font-size:52px">an app for personal trainers</span></div>',
'mu':cap("Open your<br><b>most used</b>",565),'six':cap("Tap <b>the six</b><br>you want",565),'go':cap("<b>Straight into</b><br>the workout",565),
'ws':cap("Add the sets<br><b>as they warm up</b>",560),'e1b':cap("Start the session<br><b>ready.</b>",Y),'e2':cap("They see a trainer<br><b>with a plan.</b>",Y)}
def timer(out,hold):
    """stopwatch pill, one picture per frame, real seconds since the first tap"""
    from PIL import ImageFont
    f=ImageFont.truetype(f'{V}/fonts/SpaceMono-700.ttf',74); os.makedirs('w/tm_',exist_ok=True); n=int((D0+hold)*30)
    for i in range(n):
        t=min(i/30,D0); done=i/30>=D0; c=Image.new('RGBA',(1080,1920)); d=ImageDraw.Draw(c); a='#111111' if not done else '#F5C84C'; b='#F5C84C' if not done else '#111111'
        d.rounded_rectangle((365,262,715,368),30,fill=a,outline='#F5C84C',width=5); s=f'{t:04.1f} s' if not done else '12.2 s'; w=d.textlength(s,font=f); d.text((540-w/2,258),s,font=f,fill=b); c.save(f'w/tm_/{i:04d}.png')
    run('ffmpeg','-v','error','-y','-framerate','30','-i','w/tm_/%04d.png','-frames:v',str(n),'-c:v','qtrle','-pix_fmt','argb',f'w/{out}.mov'); return f'w/{out}.mov'
def mon():
    v='Algenib'
    L=[("Coach, watch me build a six exercise workout in under 15 seconds.",.2),(N+" is an app for personal trainers.",.25),("You open your most used exercises, you tap the six you want, and they go straight into the workout.",.45),("You add the sets and the weights while your client warms up.",.45),("You start the session ready, and your client sees a trainer with a plan.",.5)]
    a=seqg(L,v); t=[x[1] for x in a]; e=[x[2] for x in a]; w=lambda i,x,k=0:t[i]+at(a[i][0],x,k)-.08
    print([round(x,2) for x in t],[round(x,2) for x in e])
    p0=w(2,'most')-6.85; p1=p0+D0; print('take starts',round(p0,2),'ends',round(p1,2),'line3 ends',round(e[2],2))
    s=max(p1+.7,t[3]-.05); sh=s-t[3]+.05
    a=[(x[0],x[1]+(sh if i>2 else 0),x[2]+(sh if i>2 else 0)) for i,x in enumerate(a)]; t=[x[1] for x in a]; e=[x[2] for x in a]
    F=t[4]-.1; T0=e[4]+.5
    vb=vid(B3,[(S0,s-p0)],'v2a'); vs=vid(S2,[(7.35,min(4.6,F-s))],'v2b')
    o=[('x2',0,p0),(vb,p0,s),(timer('tmr',s-p1+.9),p0,s+.85),('rt',p0,t[1]-.05),('ap',t[1]-.05,t[2]-.05),('mu',t[2]-.05,w(2,'tap')),('six',w(2,'tap'),w(2,'and')),('go',w(2,'and'),s),(vs,s,F),('ws',s,F),('e1b',F+.1,w(4,'and')),('e2',w(4,'and'),T0-.05)]
    o=[(x[0],round(x[1],3),round(x[2],3),'') for x in o]; print(o)
    bg=cyc('w/a2h.mp4',7,F)+[(U+'a2.mp4',0,T0-F+.1)]
    build('02_mon11_under_15_seconds',bg,o,[(x[0],x[1]) for x in a],T0,v,MU[0],40,[(round(p0,2),round(F,2))])
if __name__=='__main__': shots(HT4); mon()
