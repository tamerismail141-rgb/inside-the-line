"""Run ONCE on your own computer to obtain the refresh token. Prints it; store it as a GitHub secret."""
import http.server, json, os, urllib.parse, urllib.request, webbrowser, secrets
cid=input("OAuth client ID: ").strip(); sec=input("Client secret: ").strip()
redirect="http://127.0.0.1:8765"; state=secrets.token_urlsafe(16); got={}
scope="https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/yt-analytics.readonly"
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(s):
        q=dict(urllib.parse.parse_qsl(urllib.parse.urlparse(s.path).query))
        if q.get("state")==state: got.update(q)
        s.send_response(200); s.end_headers(); s.wfile.write(b"Done. Close this tab.")
url="https://accounts.google.com/o/oauth2/v2/auth?"+urllib.parse.urlencode(dict(client_id=cid,redirect_uri=redirect,response_type="code",scope=scope,access_type="offline",prompt="consent",state=state))
print("Open:",url); webbrowser.open(url)
srv=http.server.HTTPServer(("127.0.0.1",8765),H)
while "code" not in got: srv.handle_request()
r=urllib.request.urlopen("https://oauth2.googleapis.com/token",urllib.parse.urlencode(dict(code=got["code"],client_id=cid,client_secret=sec,redirect_uri=redirect,grant_type="authorization_code")).encode())
print("YT_REFRESH_TOKEN =",json.load(r)["refresh_token"])
