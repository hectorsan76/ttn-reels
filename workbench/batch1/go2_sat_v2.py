from b1 import *
Y=1235; R='/mnt/user-data/uploads/TTN Reels/04 Working files/ad_builds/paper_sketch_v2/rec/'; CC=R+'client_clip_30.mp4'; CT=R+'client_tick_30.mp4'; TH=R+'trainer_habits_30.mp4'
N="The Training Notebook One"
def days(on,lab):
    o=''
    for i,d in enumerate('MTWTFSS'):
        k=i in on; o+=f'<div style="width:122px;height:150px;border-radius:24px;padding-top:22px;font:62px/1 M9;{"background:#F5C84C;color:#111" if k else "background:rgba(12,14,18,.72);border:4px solid rgba(255,255,255,.55);color:rgba(255,255,255,.75)"}">{d}<div style="font:22px SM;margin-top:14px">{lab if k else "&nbsp;"}</div></div>'
    return f'<div style="display:flex;justify-content:space-between">{o}</div>'
def note(t,rows,rot,x,y,w=400):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);background:#0E7A6F;border-radius:34px;padding:14px;box-shadow:0 20px 50px rgba(0,0,0,.6)"><div style="background:#FFFDF6;border-radius:22px;padding:22px 26px 26px;color:#222"><div style="font:24px SM;color:#C98A12;margin-bottom:10px">‹ Notes</div><div style="font:40px/1.1 K;margin-bottom:8px">{t}</div>'+''.join(f'<div style="font:32px/1.45 K;border-bottom:2px solid #E9E2CF">{r}</div>' for r in rows)+'</div></div>'
B=lambda t,me,extra='':f'<div style="display:flex;justify-content:{"flex-end" if me else "flex-start"};margin-bottom:20px"><div style="max-width:700px;background:{"#0E7A6F" if me else "#fff"};color:{"#fff" if me else "#111"};border-radius:34px;padding:22px 32px;font:42px/1.25 M8;{extra}">{t}</div></div>'
mini='<div style="background:#FFFDF6;color:#222;border-radius:18px;padding:16px 22px;font:28px/1.4 K;width:330px"><span style="font:20px SM;color:#C98A12">‹ Notes</span><br>Leg day<br>Squat 4 x 8<br>RDL 3 x 10<br>Lunges 3 x 12</div>'
def chat(n):
    m=[B(mini,1,'padding:14px'),B('Thanks!',0),B('See you at 6?',1),B('Yes! Running 5 min late',0),B('Can you send me the workout again?',0,'outline:8px solid #F5C84C')]
    return '<div class="p" style="top:430px;text-align:left"><div style="background:#E8E2D4;border-radius:44px;padding:36px 34px 20px;box-shadow:0 22px 60px rgba(0,0,0,.6)"><div style="font:26px SM;color:#555;text-align:center;margin-bottom:22px">CHAT WITH YOUR CLIENT</div>'+''.join(m[:n])+'</div></div>'
shots({
'xh':f'<div class="p" style="top:792px;text-align:left"><span class="k">COACH,</span></div><div class="p h" style="top:872px;text-align:left;font-size:86px">Watch what your client does <b>without you.</b></div><div style="position:absolute;left:560px;top:330px;width:460px;font:58px/1.05 K;color:#F5C84C;transform:rotate(-5deg);text-shadow:0 4px 14px #000">your client,<br>at home, alone</div><svg style="position:absolute;left:350px;top:450px;filter:drop-shadow(0 4px 8px #000)" width="240" height="120"><path d="M228 16 C180 90 110 100 22 80 M54 50 L20 80 L58 106" fill="none" stroke="#F5C84C" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>',
'xs':f'<div class="p" style="top:640px;text-align:left"><div style="background:#fff;border-radius:60px;padding:30px 38px;font:46px/1.1 M8;color:#111;box-shadow:0 20px 50px rgba(0,0,0,.55);display:flex;align-items:center;gap:24px"><svg width="52" height="52"><circle cx="21" cy="21" r="16" fill="none" stroke="#666" stroke-width="7"/><path d="M33 33 L48 48" stroke="#666" stroke-width="8" stroke-linecap="round"/></svg>how to do a goblet squat<span style="width:5px;height:52px;background:#0E7A6F"></span></div></div>'+cap("They forget how<br><b>the exercise goes</b>",Y),
'xn':cap(f"<b>{N}</b><br>is an app for personal trainers",560),'xl':cap("Clients get their<br><b>own free login</b>",560),'xo':cap("They open<br><b>today's workout</b>",560),'xd':cap("Tap <b>Details</b>",560),'xc':cap("See a short clip<br><b>of the move</b>",560),'xe':cap("They do it <b>the way<br>you planned it</b>",Y),
'yh':f'<div class="p" style="top:560px">{days((1,3),"SESSION")}</div><div class="p" style="top:760px;text-align:left"><span class="k">PERSONAL TRAINERS,</span></div><div class="p h" style="top:840px;text-align:left;font-size:82px">Your sessions are <b>not why</b> clients get results.</div>',
'yd':f'<div class="p" style="top:760px">{days((0,2,4,5,6),"")}</div>'+cap("It's what they do on<br><b>all the other days</b>",Y),
'yg':cap("Give them a few<br><b>daily habits</b>",530),'yt':cap("They <b>tick them off</b><br>on their phone",560),'yw':cap("You see<br><b>their whole week</b>",530),'ye':cap("Clients who<br>get results<br><b>stay longer</b>",Y),
'zh':note('Leg day',['Squat 4 x 8','RDL 3 x 10','Lunges 3 x 12'],-5,120,320)+note('Upper body',['Bench 4 x 8','Row 4 x 10','Curls 3 x 12'],5,550,285)+'<div class="p" style="top:795px;text-align:left"><span class="k">PERSONAL TRAINERS,</span></div><div class="p h" style="top:875px;text-align:left;font-size:80px">Stop sending clients <b>screenshots</b> of your notes.</div>',
'z4':chat(4),'z5':chat(5),'zw':cap("You write the<br>workout <b>once</b>",560),'zo':cap("Your client opens it<br><b>with a free login</b>",560),'ze':cap("You look like a pro.<br><b>No screenshots.</b>",Y)})
phone('01_home_light.png','p_home'); phone('07_client_home_light.png','p_chome')
pop('07_client_home_light.png',(60,700,1260,1465),'k_hab',940,760)
run('ffmpeg','-v','error','-y','-ss','11.8','-i',TH,'-frames:v','1','w/th.png'); phone(os.path.abspath('w/th.png'),'p_week'); pop(os.path.abspath('w/th.png'),(48,627,1158,1772),'k_week',900,640)
run('ffmpeg','-v','error','-y','-ss','6.6','-i',TH,'-frames:v','1','w/tw.png'); pop(os.path.abspath('w/tw.png'),(30,1180,1176,1572),'k_tb',900,1130)
want=sys.argv[1:] or ['thu','fri','sat']
if 'thu' in want:
    a=seqg([("Coach, watch what your client does without you.",.22),("They forget how the exercise goes, so they search for it on their phone.",.22),(N+" is an app for personal trainers, and every client gets their own free login.",.22),("Your client opens today's workout, taps Details, and sees a short clip of the move.",.9),("They do the workout the way you planned it, even when you are not there.",.5)],'Laomedeia')
    t=[x[1] for x in a]; e=[x[2] for x in a]; f=t[4]-.1; T0=e[4]+.5
    l=t[2]+at(a[2][0],'every')-.15; o=t[3]-.05; d=t[3]+at(a[3][0],'taps')-.1; c=t[3]+at(a[3][0],'sees')-.15
    v1=vid(CC,[(1,l-l+o-l)],'v1'); v2=vid(CC,[(5.15,min(3,d-o))],'v2'); v3=vid(CC,[(8.15,min(1.55,c-d))],'v3'); v4=vid(CC,[(10.25,f-c)],'v4',(146,412,1060,1352),820,130,640,40,False)
    build('thu_without_you',[(U+'n1a.mp4',.6,t[1]-.05),(U+'n1b.mp4',0,t[2]-.05-(t[1]-.05)),(U+'n1b.mp4',0,5.8),(U+'n1b.mp4',0,f-t[2]+.05-5.8 if f-t[2]<11.4 else 5.8),(U+'n1b.mp4',0,max(.1,f-t[2]+.05-11.6)),(U+'n1a.mp4',4.6,T0-f+.1)],
     [('xh',0,e[0]+.12,''),('xs',t[1]+.1,e[1]+.12,'pop'),('p_home',t[2]-.05,l,'up'),(v1,l,o,''),(v2,o,d,''),(v3,d,c,''),(v4,c,f,'pop'),('xn',t[2],l,''),('xl',l,o,''),('xo',o,d,''),('xd',d,c,''),('xc',c,f,''),('xe',f+.05,T0-.05,'')],[(x[0],x[1]) for x in a],T0,'Laomedeia',MU[1],10,[(round(t[2]-.1,2),round(f,2))])
if 'fri' in want:
    a=seqg([("Personal trainers, your sessions are not why clients get results.",.22),("It is what they do on all the other days.",.22),(N+" is an app for personal trainers.",.22),("You give each client a few daily habits, like walking 10,000 steps or drinking more water.",.22),("They tick them off on their phone, and you see their whole week.",.6),("Clients who get results stay with you longer.",.5)],'Orus')
    t=[x[1] for x in a]; e=[x[2] for x in a]; f=t[5]-.1; T0=e[5]+.5; k=t[4]-.05; w=t[4]+at(a[4][0],'and')-.05
    v1=vid(CT,[(4.5,w-k)],'v5'); v8=vid(CT,[(5.0,w-k-.45)],'v8',(48,1030,1158,1830),900,90,760,34,False)
    build('fri_other_days',[(U+'n2a.mp4',2,t[1]-.05),(U+'n2b.mp4',0,t[2]-t[1]+3),(U+'n2b.mp4',.5,6),(U+'n2b.mp4',.5,max(.1,f-(t[1]-.05)-(t[2]-t[1]+3)-6)),(U+'n2c.mp4',5,T0-f+.1)],
     [('yh',0,e[0]+.12,''),('yd',t[1]-.05,e[1]+.12,''),('p_home',t[2]-.05,t[3]-.05,'up'),('p_chome',t[3]-.05,k,''),('k_hab',t[3]+1.2,k,'pop'),(v1,k,w,''),(v8,k+.45,w,'pop'),('p_week',w,f,''),('k_week',w+.45,f,'pop'),('xn',t[2],t[3]-.06,''),('yg',t[3],k,''),('yt',k,w,''),('yw',w,f-.02,''),('ye',f+.05,T0-.05,'')],[(x[0],x[1]) for x in a],T0,'Orus',MU[0],50,[(round(t[2]-.1,2),round(f,2))])
if 'sat' in want:
    a=seqg([("Personal trainers, stop sending clients screenshots of your notes.",.22),("They get lost in the chat, and your client asks you to send them again.",.3),(N+" is an app for personal trainers.",.22),("You write the workout once, and your client opens it with their own free login.",.5),("You look like a pro, and you never send another screenshot.",.5)],'Algenib')
    t=[x[1] for x in a]; e=[x[2] for x in a]; f=t[4]-.1; T0=e[4]+.5; q=t[1]+at(a[1][0],'and')-.05; o=t[3]+at(a[3][0],'and')-.05
    v1=vid(TH,[(5.6,o-t[3]+.05)],'v6'); v2=vid(CC,[(5.0-.9,f-o)],'v7')
    build('sat_screenshots_v2',[('/home/claude/b1/n3a_709.mp4',0,t[1]-.05),('/home/claude/b1/n3a_709.mp4',6,min(5.5,f-t[1]+.05)),('/home/claude/b1/n3a_709.mp4',3,max(.1,f-t[1]+.05-5.5)),(U+'n3b.mp4',1,T0-f+.1)],
     [('zh',0,e[0]+.12,''),('z4',t[1]-.05,q,'pop'),('z5',q,t[2]-.08,''),('p_home',t[2]-.05,t[3]-.05,'up'),(v1,t[3]-.05,o,''),('k_tb',t[3]+.35,o,'pop'),(v2,o,f,''),('xn',t[2],t[3]-.06,''),('zw',t[3]-.05,o,''),('zo',o,f,''),('ze',f+.05,T0-.05,'')],[(x[0],x[1]) for x in a],T0,'Algenib',MU[1],40,[(round(t[1]-.1,2),round(f,2))])
