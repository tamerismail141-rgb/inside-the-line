# Test report, 27 December 2026

```
PASS 1 script loads with sources
v01-float-glass 33.8 s; short 13.7 s; piper
PASS 2 preview run: narrate (Piper command line), render, QC
PASS 3 preview run leaves the queue untouched
PASS 4 video, Short, captions, thumbnail, metadata exist
PASS 5 QC blocks the temporary voice
v01-float-glass 33.8 s; short 13.7 s; piper
PASS 6 upload run survives a dropped connection
PASS 7 video and Short are private with a future publish time
PASS 8 uploaded episode leaves the queue
PASS 9 repeat publish sends nothing
PASS 10 weekly report gives actions
PASS 11 authorisation script captures a token
PASS 12 workflow files parse
12/12 passed
```
Unit tests (4) passed. Video 1 passed QC (review mode) and a full decode.

NOT tested: GitHub Actions on GitHub, the real Piper voice, real Google sign-in, any real upload.
Nothing has been published.
