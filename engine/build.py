"""Render an episode JSON into a video, captions, chapters, thumbnail and a Short.
Voice: Piper if PIPER_MODEL is set, otherwise ffmpeg's flite (SCRATCH voice, review only).
Usage: python build.py ../episodes/x.json ../out"""
import json, os, re, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw
from common import *
import visuals, story_art

FPS, SR = 20, 22050

def sentences(s):
    return [x.strip() for x in re.split(r'(?<=[.?!])\s+', s) if x.strip()]

def synth(line, path, tmp, voice=None):
    model = os.environ.get("PIPER_MODEL")
    if model and voice: model = os.path.join(os.path.dirname(model), voice+".onnx")
    say = line.replace("°C"," degrees Celsius").replace("µm"," microns")
    if model:
        slow=["--length-scale","1.14","--sentence-silence","0.35"] if is_ar(say) else []
        subprocess.run([sys.executable,"-m","piper","-m",model,"-f",path+".raw.wav",*slow,"--",say],check=True)
        src=["-i",path+".raw.wav"]
    else:
        tf=os.path.join(tmp,"say.txt"); open(tf,"w").write(say)
        src=["-f","lavfi","-i",f"flite=textfile={tf}:voice=slt"]
    warm=["-af","highpass=f=70,equalizer=f=180:t=q:w=1:g=2.5,acompressor=threshold=-18dB:ratio=2.5,aecho=0.8:0.85:45:0.12"] if is_ar(say) else []
    subprocess.run(["ffmpeg","-v","error","-y",*src,*warm,"-ar",str(SR),"-ac","1","-c:a","pcm_s16le",path],check=True)
    with wave.open(path) as w:
        return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768

def music(n, on=True):
    """Original, procedurally generated ambient pad (no third-party rights)."""
    if not on: return np.zeros(n,np.float32)
    t=np.arange(n)/SR; out=np.zeros(n,np.float32)
    chords=[(110,164.8,220),(87.3,130.8,174.6),(130.8,196,261.6),(98,146.8,196)]
    L=SR*8
    for i in range(0,n,L):
        seg=t[i:i+L]; env=np.sin(np.pi*np.arange(len(seg))/L)**.5
        for f in chords[(i//L)%4]:
            out[i:i+L]+=(np.sin(2*np.pi*f*seg)*env).astype(np.float32)
    return out*0.008

def write_wav(path, a):
    with wave.open(path,"wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes())

def narrate(ep, tmp):
    scenes, audio, pos = [], [], 0.0
    for si,sc in enumerate(ep["scenes"]):
        start, caps = pos, []
        pairs=sc.get("lines") or [(x,None) for x in sentences(sc["say"])]
        for k,(line,subtitle) in enumerate(pairs):
            a=synth(line, os.path.join(tmp,f"{si}_{k}.wav"), tmp, ep.get("voice_model"))
            d=len(a)/SR
            words=line.split(); chunks=[" ".join(words[i:i+12]) for i in range(0,len(words),12)]
            total=sum(map(len,chunks)); c=pos
            if subtitle: chunks,total=[subtitle],len(subtitle)
            for ch in chunks:
                cd=d*len(ch)/total; caps.append((c,c+cd,ch)); c+=cd
            gap=.55 if subtitle and is_ar(subtitle) else .28
            audio += [a, np.zeros(int(SR*gap),np.float32)]; pos += d+gap
        audio.append(np.zeros(int(SR*.5),np.float32)); pos+=.5
        scenes.append((start,pos,sc,caps))
    voice=np.concatenate(audio)
    return scenes, voice, pos

def frame(ep, scene, t_abs):
    start,end,sc,caps=scene
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    if "art" in sc: story_art.draw(d,(t_abs-start)/(end-start),sc["art"])
    for x in range(0,W if "art" not in sc else 0,80): d.line((x,0,x,H),fill=(18,33,54))
    for y in range(0,H if "art" not in sc else 0,80): d.line((0,y,W,y),fill=(18,33,54))
    d.rectangle((0,0,W,12),fill=AMBER)
    if is_ar(sc["head"]): rtl(d,(80,100),sc["head"],54,anchor="lm")
    else: text(d,(80,100),sc["head"],58,anchor="lm")
    text(d,(1840,100),NAME.upper(),30,MUTED,anchor="rm")
    if "art" not in sc: getattr(visuals,sc["visual"])(d,(t_abs-start)/(end-start))
    cap=next((c for a,b,c in caps if a<=t_abs<b+.3),None)
    if cap and is_ar(cap):
        lines=wrap_ar(cap,50,1500)
        d.rounded_rectangle((180,888,1740,906+len(lines)*72),14,fill=BLACK)
        for i,l in enumerate(lines): rtl(d,(960,933+i*72),l,50)
    elif cap:
        lines=wrap(cap,42,1500)
        d.rounded_rectangle((180,900-8,1740,900+len(lines)*58+8),14,fill=BLACK)
        for i,l in enumerate(lines): text(d,(960,929+i*58),l,42)
    return im

def encoder(path, size, wav):
    return subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{size[0]}x{size[1]}",
        "-r",str(FPS),"-i","-","-i",wav,"-c:v","libx264","-preset","veryfast","-crf","21","-pix_fmt","yuv420p",
        "-c:a","aac","-b:a","160k","-af","loudnorm=I=-16:TP=-1.5","-ar","48000","-shortest","-movflags","+faststart",path],stdin=subprocess.PIPE)

def finish(p):
    p.stdin.close()
    if p.wait(): raise RuntimeError("ffmpeg failed")

def stamp(s):
    ms=int(round(s*1000)); h,ms=divmod(ms,3600000); m,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def thumbnail(ep, path):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    th=ep["thumb"]
    if "art" in th:
        story_art.draw(d,1,dict(th["art"],noclock=True)); y=330
        d.rectangle((0,0,W,180),fill=BLACK)
        if "slide" in th["art"]: d.rectangle((0,180,W,875),fill=(16,28,46))
        for i,l in enumerate(th["lines"]): rtl(d,(1840,y+i*210),l,150,AMBER if i==1 else INK,anchor="rm")
        im.resize((1280,720),Image.LANCZOS).save(path,quality=92); return
    getattr(visuals,th["visual"])(d,1)
    y=300
    for i,l in enumerate(th["lines"]):
        text(d,(70,y+i*200),l,122,AMBER if i==1 else INK,anchor="lm")
    d.rectangle((0,H-30,W,H),fill=AMBER)
    im.resize((1280,720),Image.LANCZOS).save(path,quality=92)

def short(ep, scenes, voice, path, tmp):
    picks=[s for s in scenes if s[2].get("short")]
    audio=np.concatenate([voice[int(a*SR):int(b*SR)] for a,b,_,_ in picks])
    wav=os.path.join(tmp,"short.wav"); write_wav(wav,audio+music(len(audio), not ep.get("no_music")))
    p=encoder(path,(1080,1920),wav)
    for sc in picks:
        a,b,s,caps=sc
        for i in range(int(round((b-a)*FPS))):
            t=a+i/FPS
            full=frame(ep,(a,b,s,[]),t).crop((40,180,1880,890))
            full=full.resize((1080,int(710*1080/1840)),Image.LANCZOS)
            im=Image.new("RGB",(1080,1920),BG); d=ImageDraw.Draw(im)
            st=ep["short_title"]
            if is_ar(st):
                for j,l in enumerate(wrap_ar(st,72,960)): rtl(d,(540,300+j*105),l,72,AMBER)
            else:
                for j,l in enumerate(wrap(st,74,960)): text(d,(540,300+j*95),l,74,AMBER)
            im.paste(full,(0,600))
            cap=next((c for x,y,c in caps if x<=t<y+.3),None)
            if cap and is_ar(cap):
                for j,l in enumerate(wrap_ar(cap,56,940)): rtl(d,(540,1160+j*86),l,56)
            elif cap:
                for j,l in enumerate(wrap(cap,52,940)): text(d,(540,1160+j*72),l,52)
            text(d,(540,1560),NAME.upper(),36,MUTED)
            p.stdin.write(im.tobytes())
    finish(p)
    return len(audio)/SR

def main(src, outroot):
    ep=json.load(open(src)); out=os.path.join(outroot,ep["id"]); os.makedirs(out,exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        scenes, voice, total = narrate(ep,tmp)
        wav=os.path.join(tmp,"mix.wav"); write_wav(wav,voice+music(len(voice), not ep.get("no_music")))
        p=encoder(os.path.join(out,"video.mp4"),(W,H),wav)
        n=0
        for sc in scenes:
            while n/FPS < sc[1]:
                im=frame(ep,sc,n/FPS)
                if ep.get("fade"):
                    k=min(1,(n/FPS-sc[0]+.05)/.4,(sc[1]-n/FPS+.05)/.4)
                    if k<1: im=Image.blend(Image.new("RGB",im.size,BLACK),im,max(0,k))
                p.stdin.write(im.tobytes()); n+=1
        finish(p)
        sdur=short(ep,scenes,voice,os.path.join(out,"short.mp4"),tmp)
    with open(os.path.join(out,"captions.srt"),"w") as f:
        caps=[c for s in scenes for c in s[3]]
        for i,(a,b,c) in enumerate(caps,1): f.write(f"{i}\n{stamp(a)} --> {stamp(b)}\n{c}\n\n")
    chapters="\n".join(f"{int(a//60)}:{int(a%60):02} {s['head']}" for a,_,s,_ in scenes)
    desc=(ep["description"]+"\n\nChapters\n"+chapters+"\n\nSources\n"+"\n".join(ep["sources"])+
          "\n\nDiagrams are schematic and not to scale. Narration uses a synthetic voice. Script and visuals produced with AI assistance.")
    story=ep.get("story",False)
    if story: desc=ep["description"]+"\n\nقصة خيالية. الأصوات اصطناعية، والنص والرسوم بمساعدة الذكاء الاصطناعي."
    if ep.get("lang")=="ar": desc=ep["description"]+"\n\nالمصادر / Sources\n"+"\n".join(ep["sources"])+"\n\nالصوت اصطناعي، والنص والرسوم بمساعدة الذكاء الاصطناعي."
    voice_kind="piper" if os.environ.get("PIPER_MODEL") else "scratch"
    json.dump({"id":ep["id"],"title":ep["title"],"description":desc,"tags":ep["tags"],"categoryId":"24" if story else "27","story":story,
               "duration_s":round(total,1),"short_s":round(sdur,1),"voice":voice_kind,"short_title":ep["short_title"]},
              open(os.path.join(out,"metadata.json"),"w"),indent=1)
    thumbnail(ep,os.path.join(out,"thumbnail.jpg"))
    print(ep["id"],round(total,1),"s; short",round(sdur,1),"s;",voice_kind)

if __name__=="__main__": main(sys.argv[1],sys.argv[2])
