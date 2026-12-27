# Permissions and actions needed from you (all one-time except the last)

Nothing has been published. Never paste passwords or keys into a chat.

1. **YouTube channel.** Create it, turn on 2-Step Verification, verify your phone at youtube.com/verify (needed for custom thumbnails).
   Upload the files in brand/ and paste brand/channel-text.md.
2. **GitHub repository.** Create a public one and upload the unzipped project, including the hidden `.github` folder
   (a computer is easiest). Open the Actions tab, run "produce", download the result. This is a preview and uploads nothing.
3. **Google API access.** At console.cloud.google.com: new project; enable "YouTube Data API v3" and "YouTube Analytics API";
   configure the OAuth consent screen and set it to "In production"; create an OAuth client of type Desktop.
   On a computer with Python run `python automation/authorize.py` and approve. This grants: upload videos, read analytics.
4. **Save three secrets** in GitHub (Settings, Secrets and variables, Actions, Secrets): YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN.
5. **Approve the voice.** Listen to the preview. If you accept it, add the repository *variable* AUTO_UPLOAD = 1.
   From the next run, videos upload and are scheduled public 24 h later (Short 48 h). Cancel in YouTube Studio if needed.
   Check the first upload really goes public.

Recurring: ask for new scripts about every two weeks (three episodes are queued). Later, one-time: AdSense or affiliate accounts.
