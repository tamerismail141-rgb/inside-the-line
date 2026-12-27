"""Weekly: pull per-video metrics and write state/weekly_report.csv with a suggested action.
Needs scope yt-analytics.readonly. Impressions CTR: add a 'ctr' column from a Studio export if wanted."""
import csv, datetime, json, os, sys, urllib.parse
sys.path.insert(0,os.path.dirname(__file__)); import youtube
FIELDS=["video","views","estimatedMinutesWatched","averageViewPercentage","subscribersGained","action"]
def advise(r, median_views):
    if r["views"]<100: return "too little data: wait"
    if r["averageViewPercentage"]<35: return "rework opening 30 seconds"
    if r["views"]<median_views: return "retention fine: test new title/thumbnail"
    return "winner: queue a follow-up topic"
def report(rows,path):
    views=sorted(r["views"] for r in rows) or [0]; med=views[len(views)//2]
    os.makedirs(os.path.dirname(path),exist_ok=True)
    with open(path,"w",newline="") as f:
        w=csv.DictWriter(f,FIELDS); w.writeheader()
        for r in rows: w.writerow({**r,"action":advise(r,med)})
def main():
    end=datetime.date.today(); q=urllib.parse.urlencode(dict(ids="channel==MINE",startDate=str(end-datetime.timedelta(days=28)),endDate=str(end),
        dimensions="video",metrics=",".join(FIELDS[1:-1]),sort="-views",maxResults=200))
    data=json.loads(youtube.call("GET","https://youtubeanalytics.googleapis.com/v2/reports?"+q,headers={"Authorization":"Bearer "+youtube.token()})[2])
    names=[c["name"] for c in data["columnHeaders"]]
    report([dict(zip(names,row)) for row in data.get("rows",[])],os.path.join(os.path.dirname(__file__),"..","state","weekly_report.csv"))
if __name__=="__main__": main()
