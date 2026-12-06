"""Download free-licensed music tracks from Wikimedia Commons (with credits)."""
import json, os, re, time, urllib.error, urllib.parse, urllib.request
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_build", "music"); os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "tiktok-vibe-maker/1.0 (https://github.com/mama439/mama439; personal project)"}
TITLES = {"street_trap": "File:WinnieTheMoog - Street Trap (cc-by) (filmmusic).mp3",
          "arabian_riches": "File:Audial - Arabian Riches.ogg",
          "gangsta_synth": "File:Friendly Evil Gangsta Synth Hip Hop.ogg"}
if os.environ.get("TRACKS"):  # e.g. TRACKS='{"name": "File:..."}'
    TITLES = json.loads(os.environ["TRACKS"])
def fetch(url, tries=6):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r: return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(int(e.headers.get("Retry-After", 6 * (k + 1))) + 5)
    raise RuntimeError("rate limited: " + url)
credits = []
for name, title in TITLES.items():
    q = urllib.parse.urlencode({"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url|extmetadata", "titles": title, "viprop": "derivatives"})
    q = q.replace("prop=imageinfo", "prop=imageinfo%7Cvideoinfo")
    p = list(json.loads(fetch("https://commons.wikimedia.org/w/api.php?" + q))["query"]["pages"].values())[0]
    ii = p["imageinfo"][0]; md = ii["extmetadata"]
    # originals are often rate-limited; the transcoded derivative (mp3/ogg) downloads fine
    ders = p.get("videoinfo", [{}])[0].get("derivatives", [])
    url = (ders[0]["src"] if ders else ii["url"]).split("?")[0]
    open(os.path.join(OUT, name + os.path.splitext(url)[1]), "wb").write(fetch(url))
    artist = re.sub("<[^>]+>", "", md.get("Artist", {}).get("value", "")).strip()
    credits.append(f"{name}: {p['title']} — {artist} — {md['LicenseShortName']['value']} — {ii['descriptionurl']}")
    print(credits[-1], flush=True); time.sleep(8)
open(os.path.join(OUT, "CREDITS.txt"), "a").write("\n".join(credits) + "\n")
