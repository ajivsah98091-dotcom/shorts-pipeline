#!/usr/bin/env python3
"""Retention curve of our own YouTube videos from YouTube Analytics (free, read only).

Runs on Ajiv's Mac. Keys stay in ~/.config/shorts-retention (never in this public repo).
  python3 kit/yt_retention.py setup ~/Downloads/client_secret_XXX.json
  python3 kit/yt_retention.py login useu        # once per channel: useu, 10kf, mm
  python3 kit/yt_retention.py curve useu VIDEO_ID --len 45 [--csv out.csv]
"""
import argparse, base64, csv, datetime, hashlib, http.server, json, os, secrets, sys
import urllib.error, urllib.parse, urllib.request, webbrowser

CHANNELS = {"useu": "UChxVTXK3LqhlAtsX_dwUm_g", "10kf": "UCiqwQJDjz8FD1004QviSJjA",
            "mm": "UCpZvgc6Wxc-Wk3YUygiKDvA"}
HOME = os.path.expanduser(os.environ.get("YT_RETENTION_HOME", "~/.config/shorts-retention"))
# reports.query needs youtube.readonly (Google docs); both scopes are read only
SCOPE = ("https://www.googleapis.com/auth/youtube.readonly "
         "https://www.googleapis.com/auth/yt-analytics.readonly")
AUTH = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN = os.environ.get("YT_TOKEN_URL", "https://oauth2.googleapis.com/token")
API = os.environ.get("YT_API_URL", "https://youtubeanalytics.googleapis.com/v2/reports")


def save(name, data):
    os.makedirs(HOME, mode=0o700, exist_ok=True)
    fd = os.open(os.path.join(HOME, name), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump(data, f)


def load(name, hint):
    try:
        with open(os.path.join(HOME, name)) as f:
            return json.load(f)
    except FileNotFoundError:
        sys.exit(f"Missing {name}. First run: {hint}")


def call(url, form=None, bearer=None):
    req = urllib.request.Request(url, urllib.parse.urlencode(form).encode() if form else None)
    if bearer:
        req.add_header("Authorization", "Bearer " + bearer)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            err = json.load(e)
        except ValueError:
            err = {}
        msg = err.get("error_description") or (err.get("error") or {})
        msg = msg.get("message", str(msg)) if isinstance(msg, dict) else msg
        raise RuntimeError(f"Google said {e.code}: {msg}") from None


def client():
    return load("client.json", "yt_retention.py setup <downloaded json>")


def setup(path):
    with open(os.path.expanduser(path)) as f:
        data = json.load(f)
    if "installed" not in data:
        sys.exit("This is not a 'Desktop app' client. Create one of type Desktop app.")
    save("client.json", data["installed"])
    print("Saved. You can delete the downloaded file now.")


def query(access, ch, **params):
    today = datetime.date.today().isoformat()
    p = {"ids": "channel==" + CHANNELS[ch], "startDate": "2020-01-01", "endDate": today, **params}
    return call(API + "?" + urllib.parse.urlencode(p), bearer=access).get("rows") or []


def login(ch):
    c, got = client(), {}
    state, verifier = secrets.token_urlsafe(24), secrets.token_urlsafe(64)

    class H(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            q = dict(urllib.parse.parse_qsl(urllib.parse.urlparse(self.path).query))
            ok = q.get("state") == state
            if ok:
                got.update(q)
            self.send_response(200 if ok else 400)
            self.end_headers()
            self.wfile.write(b"Done. You can close this tab." if ok else b"Ignored.")

        def log_message(self, *a):
            pass

    srv = http.server.HTTPServer(("127.0.0.1", 0), H)
    redirect = f"http://127.0.0.1:{srv.server_port}"
    chal = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    url = AUTH + "?" + urllib.parse.urlencode({
        "client_id": c["client_id"], "redirect_uri": redirect, "response_type": "code",
        "scope": SCOPE, "state": state, "code_challenge": chal, "code_challenge_method": "S256",
        "access_type": "offline", "prompt": "consent select_account"})
    print(f"Choose the channel for '{ch}' in the browser. If nothing opens, use this link:\n{url}", flush=True)
    webbrowser.open(url)
    while not got:
        srv.handle_request()
    if "code" not in got:
        sys.exit("Not approved: " + got.get("error", "unknown"))
    tok = call(TOKEN, {"client_id": c["client_id"], "client_secret": c["client_secret"],
                       "code": got["code"], "code_verifier": verifier,
                       "redirect_uri": redirect, "grant_type": "authorization_code"})
    if "refresh_token" not in tok:
        sys.exit("Google sent no lasting token. Run login again.")
    missing = set(SCOPE.split()) - set(tok.get("scope", "").split())
    if missing:
        sys.exit("Nothing saved, permission not ticked: " + ", ".join(sorted(missing)))
    try:
        query(tok["access_token"], ch, metrics="views")
    except RuntimeError as e:
        try:
            query(tok["access_token"], ch, metrics="views", ids="channel==MINE")
            why = "The chosen account is not one of our three channels."
            for other in CHANNELS:
                try:
                    query(tok["access_token"], other, metrics="views")
                except RuntimeError:
                    continue
                save(f"token_{other}.json", {"refresh_token": tok["refresh_token"]})
                sys.exit(f"Connected: {other} (you chose that channel, not '{ch}'). Run login {ch} again.")
        except RuntimeError as e2:
            why = f"The chosen account's own channel fails too: {e2}"
        sys.exit(f"Nothing saved, '{ch}' could not be read. {why} ({e})")
    save(f"token_{ch}.json", {"refresh_token": tok["refresh_token"]})
    print(f"Connected: {ch}")


def curve(ch, video, length, out):
    c, t = client(), load(f"token_{ch}.json", f"yt_retention.py login {ch}")
    access = call(TOKEN, {"client_id": c["client_id"], "client_secret": c["client_secret"],
                          "refresh_token": t["refresh_token"], "grant_type": "refresh_token"})["access_token"]
    rows = query(access, ch, dimensions="elapsedVideoTimeRatio", filters="video==" + video,
                 metrics="audienceWatchRatio,relativeRetentionPerformance")
    if not rows:
        sys.exit("No curve yet: wrong video id, or too few views.")
    rows = [(r[0], round(r[0] * length, 2) if length else "", r[1], r[2]) for r in sorted(rows)]
    f = open(out, "w", newline="") if out else sys.stdout
    w = csv.writer(f)
    w.writerow(["position", "second", "watching", "vs_similar_videos"])
    w.writerows(rows)
    if out:
        f.close()
        print(f"{len(rows)} points -> {out}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = ap.add_subparsers(dest="cmd", required=True)
    s.add_parser("setup").add_argument("json")
    s.add_parser("login").add_argument("channel", choices=CHANNELS)
    p = s.add_parser("curve")
    p.add_argument("channel", choices=CHANNELS)
    p.add_argument("video")
    p.add_argument("--len", type=float, help="video length in seconds")
    p.add_argument("--csv")
    a = ap.parse_args()
    try:
        if a.cmd == "setup":
            setup(a.json)
        elif a.cmd == "login":
            login(a.channel)
        else:
            curve(a.channel, a.video, a.len, a.csv)
    except RuntimeError as e:
        sys.exit(str(e))
