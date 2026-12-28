"""Gate before publishing. Exit code 1 and reasons if anything fails."""
import json, os, subprocess, sys
def check(folder, allow_scratch=False):
    m=json.load(open(os.path.join(folder,"metadata.json"))); bad=[]
    for name,size in (("video.mp4",(1920,1080)),("short.mp4",(1080,1920))):
        r=json.loads(subprocess.run(["ffprobe","-v","error","-show_streams","-show_format","-of","json",os.path.join(folder,name)],capture_output=True,text=True,check=True).stdout)
        v=[s for s in r["streams"] if s["codec_type"]=="video"]
        if not v or (v[0]["width"],v[0]["height"])!=size: bad.append(name+": wrong size")
        if not any(s["codec_type"]=="audio" for s in r["streams"]): bad.append(name+": no audio")
        if name=="short.mp4" and float(r["format"]["duration"])>180: bad.append("short over 3 minutes")
    if len(m["title"])>100: bad.append("title over 100 characters")
    if len(m["description"])>5000: bad.append("description over 5000 characters")
    if not m.get("story") and "Sources\nhttp" not in m["description"] and m["description"].count("http")<1: bad.append("no sources")
    if os.path.getsize(os.path.join(folder,"thumbnail.jpg"))>2_000_000: bad.append("thumbnail over 2 MB")
    if m["voice"]=="scratch" and not allow_scratch: bad.append("scratch voice: review only, not publishable")
    return bad
if __name__=="__main__":
    problems=check(sys.argv[1], "--allow-scratch" in sys.argv)
    print("PASS" if not problems else "FAIL: "+"; ".join(problems)); sys.exit(bool(problems))
