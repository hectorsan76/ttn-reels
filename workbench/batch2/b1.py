import sys,os,subprocess,html
sys.path.insert(0,'/home/claude/ttn-reels/workbench/vt')
import reel2
from reel2 import tts,lufs
from PIL import Image,ImageDraw,ImageFilter
from playwright.sync_api import sync_playwright
V='/home/claude/ttn-reels/workbench/vt'; U='/mnt/user-data/uploads/TTN Reels/_work/b1/cut/'; S='/mnt/user-data/uploads/ttn_state/social_app_screens_shots/'
AZ='/home/claude/aziz/Aziz first review straightened and cleaned.mp4'; SANDY='/mnt/user-data/uploads/TTN Reels/04 Working files/ad_builds/stop_doing_this_v1/sandy_notes_recording.mp4'
M='/mnt/user-data/uploads/TTN Reels/03 Music/All platforms/'; MU=[M+'prettyjohn1-hip-hop-hip-hop-beat-525029.mp3',M+'soundsurfer-hip-hop-beats-592991.mp3']
END='The Training Notebook One. Personal training software, built for trainers. Try it free for 7 days.'
CSS=f"""@font-face{{font-family:M9;src:url(file://{V}/fonts/Montserrat-900.ttf)}}@font-face{{font-family:M8;src:url(file://{V}/fonts/Montserrat-800.ttf)}}
@font-face{{font-family:K;src:url(file://{V}/fonts/Kalam-700.ttf)}}@font-face{{font-family:SM;src:url(file://{V}/fonts/SpaceMono-700.ttf)}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;background:transparent;overflow:hidden}}
.p{{position:absolute;left:70px;width:940px;text-align:center}}.k{{display:inline-block;font:40px SM;background:#0E7A6F;color:#F8F3E8;padding:10px 22px}}
.h{{font:88px/1.04 M9;color:#fff;text-transform:uppercase;text-shadow:0 0 26px rgba(0,0,0,.85),0 4px 10px rgba(0,0,0,.8)}}
.c{{font:72px/1.08 M9;color:#fff;text-transform:uppercase;text-shadow:0 0 26px rgba(0,0,0,.9),0 4px 10px rgba(0,0,0,.85)}}b{{color:#F5C84C;font-weight:400}}"""
def cap(t,y): return f'<div class="p c" style="bottom:{1920-y}px">{t}</div>'
def shots(items):
    with sync_playwright() as pw:
        b=pw.chromium.launch(); p=b.new_page(viewport={'width':1080,'height':1920})
        for n,h in items.items():
            open('w/t.html','w').write(f'<meta charset=utf8><style>{CSS}</style><body>{h}</body>'); p.goto('file:///home/claude/b1/w/t.html'); p.evaluate('document.fonts.ready'); p.wait_for_timeout(80); p.screenshot(path=f'w/{n}.png',omit_background=True)
        b.close()
def phone(src,out,pw=600,y=600):
    sw=pw-36; im=Image.open(os.path.join(S,src)).convert('RGB'); sh=round(sw*im.height/im.width); im=im.resize((sw,sh),Image.LANCZOS)
    c=Image.new('RGBA',(1080,1920)); x=(1080-pw)//2
    s=Image.new('RGBA',c.size); ImageDraw.Draw(s).rounded_rectangle((x,y+18,x+pw,y+sh+54),74,fill=(0,0,0,170)); c.alpha_composite(s.filter(ImageFilter.GaussianBlur(24)))
    ImageDraw.Draw(c).rounded_rectangle((x,y,x+pw,y+sh+36),74,fill=(10,10,11,255),outline=(70,76,88,255),width=4)
    m=Image.new('L',(sw,sh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,sw-1,sh-1),58,fill=255); c.paste(im,(x+18,y+18),m); c.save(f'w/{out}.png')
def pop(src,box,out,w,y):
    im=Image.open(os.path.join(S,src)).convert('RGB').crop(box); h=round(w*im.height/im.width); im=im.resize((w,h),Image.LANCZOS); x=(1080-w)//2
    c=Image.new('RGBA',(1080,1920)); s=Image.new('RGBA',c.size); ImageDraw.Draw(s).rounded_rectangle((x,y+14,x+w,y+h+14),34,fill=(0,0,0,210)); c.alpha_composite(s.filter(ImageFilter.GaussianBlur(30)))
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),34,fill=255); c.paste(im,(x,y),m); ImageDraw.Draw(c).rounded_rectangle((x-4,y-4,x+w+4,y+h+4),38,outline=(245,200,76,255),width=8); c.save(f'w/{out}.png')
def run(*a): subprocess.run(list(a),check=True)
def build(name,bg,ov,au,T0,voice,music,mstart=0,dim=()):
    """bg [(file,ss,dur)], ov [(png,t0,t1,anim)], au [(wav,t)], T0 body end"""
    ep,ed=tts(END,voice); T=T0+.35+ed+.7
    inp=[];g=[];n=0
    for f,ss,d in bg:
        inp+=['-ss',str(ss),'-t',f'{d:.3f}','-i',f]; g.append(f'[{n}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920:0:0,fps=30,setsar=1,format=yuv420p,setpts=PTS-STARTPTS[b{n}]'); n+=1
    g.append(''.join(f'[b{i}]' for i in range(n))+f'concat=n={n}:v=1,tpad=stop_mode=clone:stop_duration=12[z0]'); k=0
    for a,b in dim: g.append(f"[z{k}]gblur=sigma=14:enable='between(t,{a},{b})',drawbox=c=black@0.5:t=fill:enable='between(t,{a},{b})'[z{k+1}]"); k+=1
    for png,a,b,an in list(ov)+[(f'{V}/endcard.png',T0,T+1,'')]:
        mv=png.endswith('.mov')
        inp+=(['-itsoffset',f'{a:.3f}','-i',png] if mv else ['-loop','1','-framerate','30','-t',f'{T+1:.2f}','-i',png if png.startswith('/') else f'w/{png}.png'])
        y={'up':f"1400*pow(max(0,1-(t-{a})/0.4),3)",'pop':f"90*pow(max(0,1-(t-{a})/0.22),3)"}.get(an,'0')
        g.append(f"[z{k}][{n}:v]overlay=x=0:y='{y}':enable='between(t,{a:.3f},{b:.3f})'[z{k+1}]"); n+=1;k+=1
    g.append(f'[z{k}]format=yuv420p[v]')
    run('ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(g),'-map','[v]','-t',f'{T:.2f}','-r','30','-c:v','libx264','-preset','fast','-crf','19',f'w/{name}_s.mp4')
    au=list(au)+[(ep,T0+.35)]; import soundfile as sf
    W='0'
    for w,t in au: d=sf.info(w).duration; W=f'max({W},clip((t-{t-.4:.2f})/.3,0,1)*clip(({t+d+.4:.2f}-t)/.3,0,1))'
    ai=['-i',f'w/{name}_s.mp4','-ss',str(mstart),'-i',music]
    ag=f"[1:a]atrim=0:{T},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=stereo,volume={-16-lufs(music,60):.2f}dB,volume='pow(10,(-8-12*{W})/20)':eval=frame,afade=t=out:st={T-1.2:.2f}:d=1.2[mu]"; L=['[mu]'];j=2
    fx=[(f'{V}/sfx/whoosh.wav',T0,.4)]+[(f'{V}/sfx/swipe.wav' if an=='up' else f'{V}/sfx/tap.wav',a,.45) for _,a,b,an in ov if an in('up','pop') and a>0.3]
    for w,t,v in [(w,t,10**((-16-lufs(w))/20)) for w,t in au]+fx:
        ai+=['-i',w]; ag+=f';[{j}:a]aresample=44100,aformat=channel_layouts=stereo,volume={v:.3f},adelay={int(t*1000)}|{int(t*1000)}[x{j}]';L.append(f'[x{j}]');j+=1
    ag+=';'+''.join(L)+f'amix=inputs={len(L)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]'
    run('ffmpeg','-v','error','-y',*ai,'-filter_complex',ag,'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','44100','-t',f'{T:.2f}','-movflags','+faststart',f'out/{name}.mp4'); print(name,round(T,1),'s')
def seq(lines,voice,t=.15,gap=.22):
    r=[]
    for l in lines: p,d=tts(l,voice); r.append((p,round(t,3),round(t+d,3))); t+=d+gap
    return r

def vid(src,parts,out,crop=None,w=564,x=258,y=618,r=58,frame=True):
    """app recording -> rgba mov, full canvas. parts [(ss,dur)], crop (x0,y0,x1,y1) in source px. frame True = phone body, False = yellow pop border"""
    iw,ih=(1206,2622) if not crop else (crop[2]-crop[0],crop[3]-crop[1]); h=round(w*ih/iw/2)*2
    c=Image.new('RGBA',(1080,1920)); s=Image.new('RGBA',c.size); d=ImageDraw.Draw(s)
    if frame:
        d.rounded_rectangle((x-18,y,x+w+18,y+h+36),74,fill=(0,0,0,170)); c.alpha_composite(s.filter(ImageFilter.GaussianBlur(24))); ImageDraw.Draw(c).rounded_rectangle((x-18,y-18,x+w+18,y+h+18),74,fill=(10,10,11,255),outline=(70,76,88,255),width=4)
    else:
        d.rounded_rectangle((x,y+14,x+w,y+h+14),r,fill=(0,0,0,210)); c.alpha_composite(s.filter(ImageFilter.GaussianBlur(30))); ImageDraw.Draw(c).rounded_rectangle((x-8,y-8,x+w+8,y+h+8),r+6,fill=(245,200,76,255))
    c.save(f'w/{out}_f.png'); m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),r,fill=255); m.save(f'w/{out}_m.png')
    inp=[];g=[]; cr=f'crop={iw}:{ih}:{crop[0]}:{crop[1]},' if crop else ''
    for i,(ss,du) in enumerate(parts): inp+=['-ss',f'{ss:.3f}','-t',f'{du:.3f}','-i',src]; g.append(f'[{i}:v]fps=30,{cr}scale={w}:{h},setsar=1,format=yuv444p,setpts=PTS-STARTPTS[s{i}]')
    n=len(parts); D=sum(p[1] for p in parts)
    g.append(''.join(f'[s{i}]' for i in range(n))+f'concat=n={n}:v=1,tpad=stop_mode=clone:stop_duration=1,format=rgba[q];[{n+1}:v]format=gray[k];[q][k]alphamerge[r];[{n}:v][r]overlay={x}:{y}:format=auto,format=rgba[v]')
    run('ffmpeg','-v','error','-y',*inp,'-loop','1','-framerate','30','-i',f'w/{out}_f.png','-loop','1','-framerate','30','-i',f'w/{out}_m.png','-filter_complex',';'.join(g),'-map','[v]','-t',f'{D:.3f}','-c:v','qtrle',f'w/{out}.mov'); return f'w/{out}.mov'
_W=None
def at(wav,word,k=0):
    """second inside wav where the k-th match of word starts"""
    global _W
    import json; from faster_whisper import WhisperModel; import numpy as np
    j=wav+'.json'
    if not os.path.exists(j):
        _W=_W or WhisperModel('base.en',compute_type='int8')
        a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',wav,'-f','f32le','-ar','16000','-ac','1','-'],capture_output=True,check=True).stdout,np.float32)
        json.dump([(w.word.strip().lower().strip('.,?'),w.start) for s in _W.transcribe(a,word_timestamps=True)[0] for w in s.words],open(j,'w'))
    L=json.load(open(j)); return [t for x,t in L if x==word][k]
def seqg(lines,voice,t=.15):
    """lines [(text, gap after)]"""
    r=[]
    for l,g in lines: p,d=tts(l,voice); r.append((p,round(t,3),round(t+d,3))); t+=d+g
    return r
