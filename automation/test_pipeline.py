"""End-to-end test of every stage with Piper and Google replaced by local stand-ins.
Real: script loading, rendering, FFmpeg, QC, run.py, upload logic, analytics, authorisation callback.
Stand-ins: the Piper voice (flite behind the same command line) and all Google servers."""
import builtins, glob, io, json, os, shutil, sys, tempfile, threading, time, urllib.request, webbrowser, runpy
SRC=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T=tempfile.mkdtemp(); R=os.path.join(T,"c")
shutil.copytree(SRC,R,ignore=shutil.ignore_patterns("out","state","__pycache__"))
results=[]
def check(name,ok): results.append((name,bool(ok))); print("PASS" if ok else "FAIL",name,flush=True)
os.makedirs(T+"/stub/piper"); open(T+"/stub/piper/__init__.py","w").close()
open(T+"/stub/piper/__main__.py","w").write('''import subprocess,sys
a=sys.argv; out=a[a.index("-f")+1]; open(out+".txt","w").write(a[-1])
subprocess.run(["ffmpeg","-v","error","-y","-f","lavfi","-i",f"flite=textfile={out}.txt:voice=slt",out],check=True)''')
# a two-scene copy of episode 1 keeps the test quick
ep=json.load(open(sorted(glob.glob(R+"/episodes/*.json"))[0])); ep["scenes"]=ep["scenes"][:2]
for f in glob.glob(R+"/episodes/*.json"): os.remove(f)
json.dump(ep,open(R+f"/episodes/{ep['id']}.json","w"))
os.environ.update(PYTHONPATH=T+"/stub",PIPER_MODEL="stub.onnx",YT_CLIENT_ID="x",YT_CLIENT_SECRET="x",YT_REFRESH_TOKEN="x")
os.environ.pop("AUTO_UPLOAD",None)
sys.path.insert(0,R+"/automation"); import run, qc, youtube, analytics
folder=R+"/out/"+ep["id"]
check("1 script loads with sources",len(ep["sources"])>=2 and all(s["say"] for s in ep["scenes"]))
check("2 preview run: narrate (Piper command line), render, QC",run.main()==0 and qc.check(folder)==[])
check("3 preview run leaves the queue untouched",not os.path.exists(R+"/state/rendered.json"))
for f,label in (("video.mp4","4 video, Short, captions, thumbnail, metadata exist"),):
    check(label,all(os.path.getsize(folder+"/"+n)>0 for n in ("video.mp4","short.mp4","captions.srt","thumbnail.jpg","metadata.json")))
m=json.load(open(folder+"/metadata.json")); json.dump({**m,"voice":"scratch"},open(folder+"/metadata.json","w"))
check("5 QC blocks the temporary voice",any("scratch" in p for p in qc.check(folder)))
sent=[]; fail={"short":True}
class Resp(io.BytesIO):
    status=200
    def __init__(s,body,h=None): super().__init__(body); s.headers=h or {}
def fake(req,data=None,timeout=None):
    url=req if isinstance(req,str) else req.full_url; body=data if isinstance(req,str) else req.data
    if "oauth2" in url: return Resp(b'{"access_token":"a","refresh_token":"r"}')
    if "youtubeanalytics" in url:
        cols=[{"name":n} for n in analytics.FIELDS[:-1]]
        return Resp(json.dumps({"columnHeaders":cols,"rows":[["v1",500,900,52.0,4],["v2",400,300,20.0,0]]}).encode())
    sent.append((url,body))
    if "uploadType=resumable" in url:
        kind="short" if b"#Shorts" in body else "video"; return Resp(b"{}",{"Location":"https://session/"+kind})
    if url.endswith("/short") and fail.pop("short",False): raise OSError("connection lost") 
    return Resp(b'{"id":"ID_'+url.rsplit("/",1)[-1].encode()+b'"}')
urllib.request.urlopen=fake; time.sleep=lambda s:None
os.environ["AUTO_UPLOAD"]="1"
check("6 upload run survives a dropped connection",run.main()==0)
posts=[json.loads(b) for u,b in sent if "uploadType=resumable" in u]
check("7 video and Short are private with a future publish time",len(posts)==2 and all(p["status"]["privacyStatus"]=="private" and p["status"]["publishAt"] for p in posts))
check("8 uploaded episode leaves the queue",run.main()==2)
n=len(sent); youtube.publish(folder,run.LEDGER,"a") if json.load(open(folder+"/metadata.json"))["voice"]=="piper" else None
check("9 repeat publish sends nothing",len(sent)==n)
analytics.main(); rep=open(R+"/state/weekly_report.csv").read()
check("10 weekly report gives actions","winner" in rep and "opening" in rep)
answers=iter(["cid","secret"]); builtins.input=lambda *a:next(answers)
def browser(url):
    import http.client, urllib.parse
    state=dict(urllib.parse.parse_qsl(urllib.parse.urlparse(url).query))["state"]
    def hit():
        for _ in range(100):
            try:
                c=http.client.HTTPConnection("127.0.0.1",8765,timeout=5); c.request("GET",f"/?code=abc&state={state}"); c.getresponse().read(); return
            except OSError: threading.Event().wait(.1)
    threading.Thread(target=hit,daemon=True).start()
webbrowser.open=browser
out=io.StringIO(); old=sys.stdout; sys.stdout=out
try: runpy.run_path(R+"/automation/authorize.py",run_name="__main__")
finally: sys.stdout=old
check("11 authorisation script captures a token","YT_REFRESH_TOKEN = r" in out.getvalue())
try:
    import yaml
    check("12 workflow files parse",all(yaml.safe_load(open(f))["jobs"] for f in glob.glob(R+"/.github/workflows/*.yml")))
except ImportError: print("SKIP 12 (no yaml library)")
shutil.rmtree(T)
print(f"{sum(o for _,o in results)}/{len(results)} passed"); sys.exit(not all(o for _,o in results))
