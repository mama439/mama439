"""Download free-licensed video clips (Wikimedia Commons, 720p/1080p transcodes) + credits."""
import json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_build", "clips_commons"); os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "tiktok-vibe-maker/1.0 (https://github.com/mama439/mama439; personal project)"}
TITLES = json.loads(sys.argv[1])
def get(url, tries=6):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r: return r.read()
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503): raise
            time.sleep(min(120, int(e.headers.get("Retry-After", 10)) + 5))
    raise RuntimeError("rate limited " + url)
cred = open(os.path.join(OUT, "CREDITS.txt"), "a")
for name, title in TITLES.items():
    out = os.path.join(OUT, name + ".webm")
    if os.path.exists(out) and os.path.getsize(out) > 100000: continue
    q = urllib.parse.urlencode({"action": "query", "format": "json", "titles": title, "prop": "imageinfo|videoinfo",
                                "iiprop": "url|extmetadata", "viprop": "derivatives"})
    p = list(json.loads(get("https://commons.wikimedia.org/w/api.php?" + q))["query"]["pages"].values())[0]
    ders = [d for d in p.get("videoinfo", [{}])[0].get("derivatives", []) if d.get("height") in (720, 1080) or d.get("width") in (720, 1080)]
    ders.sort(key=lambda d: abs((d.get("height") or 0) - 1080))
    if not ders: print("no derivative", title); continue
    open(out, "wb").write(get(ders[0]["src"].split("?")[0]))
    md = p["imageinfo"][0]["extmetadata"]
    artist = re.sub("<[^>]+>", "", md.get("Artist", {}).get("value", "")).strip()
    cred.write(f"{name}: {p['title']} — {artist} — {md['LicenseShortName']['value']} — {p['imageinfo'][0]['descriptionurl']}\n"); cred.flush()
    print("ok", name, ders[0].get("width"), ders[0].get("height"), flush=True); time.sleep(6)
