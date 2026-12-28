"""Print the notification text for this run (Arabic). Usage: python notify.py success|failure"""
import datetime, glob, json, os, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def load(*p):
    f=os.path.join(ROOT,*p); return json.load(open(f)) if os.path.exists(f) else {}
def message(ok, ledger, done, order, now):
    run=os.environ.get("RUN_URL","")
    if not ok: return f"@tamerismail141-rgb ❌ فشل الإنتاج أو الرفع.\n\nانسخ هذا الرابط وأرسله إلى Claude:\n{run}"
    new=[(k,v) for k,v in ledger.items() if v.get("state")=="uploaded" and now-datetime.datetime.fromisoformat(v["at"])<datetime.timedelta(hours=3)]
    lines=["@tamerismail141-rgb ✅ تم الرفع:" if new else "@tamerismail141-rgb ⚠️ انتهى التشغيل ولم يُرفع فيديو جديد."]
    lines+=[f"- {k}: https://youtu.be/{v['videoId']}" for k,v in new]
    left=[x for x in order if x not in done]
    lines.append(f"\nالباقي في قائمة الانتظار: {len(left)}")
    if len(left)<=2: lines.append("اطلب من Claude سيناريوهات جديدة الآن حتى لا يتوقف النشر.")
    return "\n".join(lines)
if __name__=="__main__":
    print(message(sys.argv[1]=="success",load("state","ledger.json"),load("state","rendered.json"),
        load("automation","queue.json") or [],datetime.datetime.now(datetime.timezone.utc)))
