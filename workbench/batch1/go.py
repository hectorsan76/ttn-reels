from b1 import *
Y=1235
H={
'h4':f'<div class="p" style="top:706px"><span class="k">PERSONAL TRAINER,</span><br><span class="k" style="margin-top:8px">YOUR CLIENT JUST SAID</span></div><div class="p" style="top:862px"><div style="background:#F8F3E8;border-radius:56px;padding:44px 40px;font:92px/1.02 M9;color:#111;text-transform:uppercase;box-shadow:0 18px 50px rgba(0,0,0,.55)">“I don\'t see any results.”</div><div style="width:0;height:0;margin-left:150px;border-left:34px solid transparent;border-right:34px solid transparent;border-top:52px solid #F8F3E8"></div></div>',
'h7':f'<div class="p" style="top:800px;text-align:left"><span class="k">COACH,</span></div><div class="p h" style="top:885px;text-align:left"><b>Your client is waiting</b> while you find their workout.</div>',
'h8':f'<div class="p h" style="top:790px;font-size:84px"><span class="k" style="text-shadow:none;margin-bottom:18px">COACH,</span><br>What did your<br>client lift<br>last week?</div><div class="p" style="top:1128px;font:92px K;color:#F5C84C;transform:rotate(-3deg);text-shadow:0 4px 14px #000">___ kg × ___ ?</div>',
'h10':f'<div class="p" style="top:560px"><div style="background:#D9503F;color:#fff;border-radius:26px;padding:40px 34px;transform:rotate(-3deg);box-shadow:0 22px 50px rgba(0,0,0,.45)"><div style="font:40px SM;margin-bottom:14px">HEY PERSONAL TRAINERS,</div><div style="font:92px/1.02 M9;text-transform:uppercase">Your Notes app is not training software.</div></div></div>',
'a4':cap("Don't argue.<br><b>Show them.</b>",Y),'n4':cap("<b>The Training Notebook One</b><br>tracks your clients' progress",560),'n7':cap("<b>The Training Notebook One</b><br>is an app for personal trainers",560),'n8':cap("<b>The Training Notebook One</b><br>is an app for personal trainers",560),'m7':cap("Every client's workout.<br><b>Start in 2 taps.</b>",560),'b4':cap("Their first photo<br>next to <b>today's</b>",530),'c4':cap("Every squat session<br>on <b>one chart</b>",530),'d4':cap("Clients who see progress<br><b>stay longer.</b>",Y),
'a7':f'<div class="p" style="top:1010px"><span class="k" style="font-size:46px">AZIZ · PERSONAL TRAINER</span><br><span style="display:inline-block;margin-top:12px;font:30px SM;background:#F8F3E8;color:#111;padding:6px 16px">paid to test the app and review it</span></div>',
'b7':cap("His client's workout<br>is <b>in the app</b>",530),
'q1':cap("“It was quick<br>and <b>easy to use</b>",Y),'q2':cap("and I could manage<br>the workout",Y),'q3':cap("without interrupting<br><b>the flow of the session.</b>",Y),'q4':cap("My client was able<br>to follow the workout easily",Y),'q5':cap("and <b>stay focused</b><br>on his exercises.”",Y),
'a8':cap("You should not<br>have to <b>guess.</b>",Y),'b8':cap("Last session's numbers<br><b>under every set</b>",530),'c8':cap("Know <b>what to beat</b><br>before they lift",Y),'d8':cap("You look prepared.<br><b>They get stronger.</b>",Y),
'd10':cap("<b>The Training Notebook One</b><br>does all three",560),'e10':cap("So you spend your<br>sessions <b>coaching</b>",Y)}
def row(n):
    it=["What they lifted last week","A chart of their progress","A login for your client"]
    return '<div class="p" style="top:600px;text-align:left">'+''.join(f'<div style="background:#fff;border-radius:24px;padding:30px 34px;margin-bottom:26px;font:50px/1.15 M8;color:#111;box-shadow:0 12px 34px rgba(0,0,0,.35)"><span style="color:#D9503F;font:58px M9;margin-right:22px">✕</span>{x}</div>' for x in it[:n])+'</div>'
for i in(1,2,3): H[f'r{i}']=row(i)
shots(H)
phone('01_home_light.png','p_home'); phone('02_compare_dark.png','p_cmp'); phone('03_chart_light.png','p_chart'); phone('04c_last_time_weight_light.png','p_last'); phone('05_workout_light.png','p_wo'); phone('08_client_workout_light.png','p_cl')
pop('02_compare_dark.png',(20,1008,1300,1858),'k_cmp',940,640); pop('03_chart_light.png',(24,1862,1296,2745),'k_chart',940,650); pop('04c_last_time_weight_light.png',(24,985,609,1335),'k_last',880,800)
want=sys.argv[1:] or['4','7','8','10']

N="The Training Notebook One"
if '4' in want:
    a=seq(["Personal trainer, your client just said they don't see any results.","Don't argue. Show them.",N+" is an app that tracks your clients' progress.","Put their first photo next to today's photo.","Then open their squat chart and let them see every session.","Clients who can see their progress stay longer."],'Orus')
    t=[x[1] for x in a]; e=[x[2] for x in a]; f=t[5]-.1; T0=e[5]+.5
    build('hook4_no_results',[(U+'v4a.mp4',1.9,t[2]),(U+'v4a.mp4',0,f-t[2]),(U+'v4b.mp4',0,T0-f+.1)],[('h4',0,e[0]+.12,''),('a4',t[1]-.05,e[1]+.12,''),('p_home',t[2]-.05,t[3]-.05,'up'),('p_cmp',t[3]-.05,t[4]-.05,''),('k_cmp',t[3]+.5,t[4]-.05,'pop'),('p_chart',t[4]-.05,f,''),('k_chart',t[4]+.6,f,'pop'),('n4',t[2],t[3]-.06,''),('b4',t[3],t[4]-.06,''),('c4',t[4],f-.02,''),('d4',f+.05,T0-.05,'')],[(x[0],x[1]) for x in a],T0,'Orus',MU[0],8,[(round(t[2]-.1,2),round(f,2))])
if '7' in want:
    a=seq(["Coach, your client is waiting while you find their workout.",N+" is an app for personal trainers.","Every client's workout is in one place, and you start it in 2 taps.","Aziz is a personal trainer who tried it with a real client."],'Aoede')
    t=[x[1] for x in a]; e=[x[2] for x in a]; c=t[1]-.1; z=t[3]-.12; q=e[3]+.25; s0=17.55; D=12.45; off=q-s0
    build('hook7_aziz',[(U+'v7a.mp4',.2,c),(U+'v7a.mp4',.2,min(5.7,z-c)),(AZ,17.55-(q-z)-.0 if False else 7,q-z),(AZ,s0,D)] if z-c<=5.7 else [(U+'v7a.mp4',.2,c),(U+'v7a.mp4',.2,5.7),(U+'v7a.mp4',2.5,z-c-5.7),(AZ,7,q-z),(AZ,s0,D)],[('h7',0,e[0]+.12,''),('p_home',t[1]-.05,t[2]+1.3,'up'),('p_wo',t[2]+1.3,z,''),('n7',t[1],t[2]-.06,''),('m7',t[2],z-.02,''),('a7',z+.05,q-.03,''),('q1',q+.05,19.62+off,''),('q2',19.62+off,21.48+off,''),('q3',21.48+off,24.2+off,''),('q4',24.5+off,27.88+off,''),('q5',27.88+off,q+D-.02,'')],[(x[0],x[1]) for x in a]+[('w/az.wav',q)],q+D,'Aoede',MU[1],4,[(round(t[1]-.1,2),round(z,2))])
if '8' in want:
    a=seq(["Coach, what did your client lift last week?","You should not have to guess.",N+" is an app for personal trainers.","It shows you last session's numbers, right under every set.","You know what to beat before your client picks up the bar.","You look prepared, and your client keeps getting stronger."],'Algenib')
    t=[x[1] for x in a]; e=[x[2] for x in a]; f=t[5]-.1; T0=e[5]+.45; g=t[4]-.06; av=14.0
    build('hook8_last_week',[(U+'v8a.mp4',0,g-3.0),(U+'v8a.mp4',9.5-(0),3.0+0),(U+'v8a.mp4',5,f-g),(U+'v8b.mp4',0,T0-f+.1)],[('h8',0,e[0]+.12,''),('a8',t[1]-.05,e[1]+.12,''),('p_home',t[2]-.05,t[3]-.05,'up'),('p_last',t[3]-.05,g,''),('k_last',t[3]+.9,g,'pop'),('n8',t[2],t[3]-.06,''),('b8',t[3],g-.02,''),('c8',t[4]-.05,f-.02,''),('d8',f+.05,T0-.05,'')],[(x[0],x[1]) for x in a],T0,'Algenib',MU[0],30,[(round(t[2]-.1,2),round(g,2))])
if '10' in want:
    a=seq(["Hey personal trainers, your Notes app is not training software.","It cannot show you what your client lifted last week.","It cannot chart their progress.","It cannot give your client their own login.",N+" is an app that does all three, so you spend your sessions coaching."],'Sadachbia')
    t=[x[1] for x in a]; e=[x[2] for x in a]; m=t[4]-.1; f=e[4]-1.35; T0=e[4]+.7; d=(f-m)/3
    build('hook10_notes_app',[(SANDY,1,f),(U+'v10b.mp4',0,T0-f+.1)],[('h10',0,e[0]+.12,''),('r1',t[1]-.05,t[2]-.05,'pop'),('r2',t[2]-.05,t[3]-.05,'pop'),('r3',t[3]-.05,m,'pop'),('p_last',m,m+d,'up'),('p_chart',m+d,m+2*d,''),('p_cl',m+2*d,f,''),('d10',m+.05,f-.02,''),('e10',f+.03,T0-.05,'')],[(x[0],x[1]) for x in a],T0,'Sadachbia',MU[1],20,[(round(t[1]-.1,2),round(f,2))])
