"""Scheduled entry point: take the next unpublished episode, render, check, optionally upload.
Env AUTO_UPLOAD=1 uploads and schedules: video goes public 24 h later, Short 48 h later."""
import datetime, glob, json, logging, os, subprocess, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,"automation")); import qc, youtube
os.makedirs(os.path.join(ROOT,"state"),exist_ok=True)
logging.basicConfig(level=logging.INFO,format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.StreamHandler(),logging.FileHandler(os.path.join(ROOT,"state","run.log"))])
LEDGER=os.path.join(ROOT,"state","ledger.json"); DONE=os.path.join(ROOT,"state","rendered.json")
def main():
    done=youtube.load(DONE); queue=sorted(glob.glob(os.path.join(ROOT,"episodes","*.json")))
    todo=[p for p in queue if os.path.basename(p)[:-5] not in done]
    if not todo: logging.error("QUEUE EMPTY: new scripts needed"); return 2
    if len(todo)<3: logging.warning("only %s scripts left in queue",len(todo))
    eid=os.path.basename(todo[0])[:-5]; out=os.path.join(ROOT,"out")
    subprocess.run([sys.executable,"build.py",todo[0],out],cwd=os.path.join(ROOT,"engine"),check=True)
    folder=os.path.join(out,eid); problems=qc.check(folder)
    if problems: logging.error("QC failed %s: %s",eid,problems); return 1
    if os.environ.get("AUTO_UPLOAD")=="1":
        access=youtube.token()
        now=datetime.datetime.now(datetime.timezone.utc)
        for kind,hours in (("video",24),("short",48)):
            at=(now+datetime.timedelta(hours=hours)).strftime("%Y-%m-%dT%H:%M:%SZ")
            logging.info("scheduled %s %s for %s",kind,youtube.publish(folder,LEDGER,access,kind,publish_at=at),at)
    if os.environ.get("AUTO_UPLOAD")=="1": done[eid]=True; youtube.save(DONE,done)   # preview runs do not consume the queue
    logging.info("done %s",eid); return 0
if __name__=="__main__": sys.exit(main())
