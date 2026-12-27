import json, os, sys, tempfile, unittest
sys.path.insert(0,os.path.dirname(__file__)); import youtube, analytics
class T(unittest.TestCase):
    def setUp(s):
        s.d=tempfile.mkdtemp(); s.ledger=os.path.join(s.d,"l.json"); s.calls=[]; s.fail=1
        for n in ("video.mp4","thumbnail.jpg"): open(os.path.join(s.d,n),"wb").write(b"x"*10)
        s.meta("piper")
    def meta(s,voice):
        json.dump(dict(id="e1",title="t",short_title="s",description="d",tags=[],categoryId="27",voice=voice),open(os.path.join(s.d,"metadata.json"),"w"))
    def net(s,m,u,d,h):
        s.calls.append((m,u))
        if m=="PUT":
            if s.fail: s.fail-=1; return 503,{},b""
            return 200,{},b'{"id":"abc"}'
        return 200,{"Location":"https://upload/session"},b"{}"
    def pub(s): return youtube.publish(s.d,s.ledger,"tok",transport=s.net,sleep=lambda x:None)
    def test_retry_then_no_duplicate(s):
        s.assertEqual(s.pub(),"abc"); n=len(s.calls)
        s.assertEqual(s.pub(),"abc"); s.assertEqual(len(s.calls),n)
        s.assertEqual(sum(m=="PUT" for m,_ in s.calls),2)
    def test_pending_blocks_resend(s):
        youtube.save(s.ledger,{"e1:video":{"state":"pending"}}); s.assertRaises(RuntimeError,s.pub); s.assertEqual(s.calls,[])
    def test_scratch_refused(s):
        s.meta("scratch"); s.assertRaises(ValueError,s.pub); s.assertEqual(s.calls,[])
    def test_advice(s):
        s.assertIn("opening",analytics.advise(dict(views=500,averageViewPercentage=20),100))
        s.assertIn("winner",analytics.advise(dict(views=500,averageViewPercentage=50),100))
if __name__=="__main__": unittest.main()
