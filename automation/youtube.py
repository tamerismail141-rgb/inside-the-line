"""Minimal YouTube Data API client (standard library only): retries, resumable upload, ledger.
Env: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN. Never commit these."""
import datetime, hashlib, json, logging, os, time, urllib.error, urllib.parse, urllib.request
log=logging.getLogger("yt")
RETRY={429,500,502,503,504}

def http(method,url,data=None,headers=None):
    req=urllib.request.Request(url,data=data,headers=headers or {},method=method)
    try:
        with urllib.request.urlopen(req,timeout=300) as r: return r.status,dict(r.headers),r.read()
    except urllib.error.HTTPError as e: return e.code,dict(e.headers),e.read()

def call(method,url,data=None,headers=None,transport=http,sleep=time.sleep,tries=5):
    for n in range(tries):
        try: status,h,body=transport(method,url,data,headers)
        except OSError as e: status,h,body=599,{},str(e).encode()
        if status not in RETRY and status!=599: break
        if n<tries-1: log.warning("retry %s after HTTP %s",n+1,status); sleep(2**n)
    if status>=300: raise RuntimeError(f"HTTP {status}: {body[:300]!r}")
    return status,h,body

def token(**kw):
    body=urllib.parse.urlencode(dict(client_id=os.environ["YT_CLIENT_ID"],client_secret=os.environ["YT_CLIENT_SECRET"],
        refresh_token=os.environ["YT_REFRESH_TOKEN"],grant_type="refresh_token")).encode()
    return json.loads(call("POST","https://oauth2.googleapis.com/token",body,**kw)[2])["access_token"]

def load(path): 
    return json.load(open(path)) if os.path.exists(path) else {}
def save(path,d):
    tmp=path+".tmp"; json.dump(d,open(tmp,"w"),indent=1); os.replace(tmp,path)

def publish(folder,ledger_path,access,kind="video",publish_at=None,privacy="private",**kw):
    """Upload once. A 'pending' entry means an earlier run may have succeeded: never re-send blindly."""
    meta=json.load(open(os.path.join(folder,"metadata.json")))
    if meta["voice"]=="scratch": raise ValueError("refusing to upload a scratch-voice render")
    blob=open(os.path.join(folder,kind+".mp4"),"rb").read()
    key=f'{meta["id"]}:{kind}'; ledger=load(ledger_path)
    if key in ledger:
        if ledger[key]["state"]=="pending": raise RuntimeError(key+" is pending: check YouTube Studio, then edit the ledger")
        log.info("skip %s: already uploaded",key); return ledger[key]["videoId"]
    title=meta["title"] if kind=="video" else meta["short_title"]+" #Shorts"
    status=dict(privacyStatus=privacy,selfDeclaredMadeForKids=False,containsSyntheticMedia=False)
    if publish_at: status["publishAt"]=publish_at
    body=json.dumps(dict(snippet=dict(title=title,description=meta["description"],tags=meta["tags"],categoryId=meta["categoryId"]),status=status)).encode()
    auth={"Authorization":"Bearer "+access}
    _,h,_=call("POST","https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",body,
        {**auth,"Content-Type":"application/json; charset=UTF-8","X-Upload-Content-Type":"video/mp4","X-Upload-Content-Length":str(len(blob))},**kw)
    session=h.get("Location") or h["location"]
    ledger[key]=dict(state="pending",sha256=hashlib.sha256(blob).hexdigest(),at=datetime.datetime.now(datetime.timezone.utc).isoformat()); save(ledger_path,ledger)
    _,_,resp=call("PUT",session,blob,{**auth,"Content-Type":"video/mp4","Content-Length":str(len(blob))},**kw)
    vid=json.loads(resp)["id"]
    ledger[key].update(state="uploaded",videoId=vid); save(ledger_path,ledger)
    if kind=="video":
        try: call("POST","https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId="+vid,
                  open(os.path.join(folder,"thumbnail.jpg"),"rb").read(),{**auth,"Content-Type":"image/jpeg"},**kw)
        except RuntimeError as e: log.warning("thumbnail not set (channel phone verification?): %s",e)
    return vid
