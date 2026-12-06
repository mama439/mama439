"""Download free-licensed photos from Wikimedia Commons for the vibe video and write credits."""
import json, os, sys, urllib.error, urllib.parse, urllib.request

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_build", os.environ.get("PHOTO_DIR", "commons")); os.makedirs(OUT, exist_ok=True)
UA = {"User-Agent": "tiktok-vibe-maker/1.0 (https://github.com/mama439/mama439; personal project)"}
QUERIES = ["Ferrari night", "Lamborghini Aventador", "US dollar banknotes stack", "Bitcoin coin gold",
           "Dubai Marina night", "Rolex Submariner", "lion portrait", "stock market ticker screen",
           "Monaco yachts harbour", "private jet Gulfstream", "Manhattan skyline night", "Porsche 911 night",
           # extra batch for faster cuts
           "Bugatti Chiron", "McLaren 720S", "Rolls-Royce Phantom", "gold bars", "Burj Khalifa night",
           "Las Vegas Strip night", "Mercedes-AMG G 63", "Hong Kong skyline night", "Monte Carlo Casino night",
           "Lamborghini Urus", "Ferrari SF90", "Times Square night", "Audemars Piguet Royal Oak",
           "champagne bottle", "Shanghai skyline night", "Ferrari 488", "Lamborghini Huracan", "superyacht"]
if os.environ.get("QUERIES"): QUERIES = json.loads(os.environ["QUERIES"])
OK_LIC = ("cc0", "public domain", "pd", "cc by", "cc-by")

def get(params):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    import time
    for attempt in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(5 * (attempt + 1))
    return {}

credits = []
import glob
for qi, q in enumerate(QUERIES):
    if glob.glob(os.path.join(OUT, f"{qi:02d}_*.jpg")) or (qi in (7, 10) and not os.environ.get("QUERIES")):
        continue
    data = get({"action": "query", "format": "json", "generator": "search", "gsrsearch": f"{q} filetype:bitmap",
                "gsrnamespace": 6, "gsrlimit": 15, "prop": "imageinfo", "iiprop": "url|size|extmetadata",
                "iiurlwidth": 1280})
    pages = sorted(data.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99))
    got = 0
    for p in pages:
        ii = p["imageinfo"][0]; md = ii.get("extmetadata", {})
        lic = md.get("LicenseShortName", {}).get("value", "").lower()
        if ii["width"] < 1200 or ii["width"] < ii["height"] or not lic.startswith(OK_LIC):
            continue
        fn = os.path.join(OUT, f"{qi:02d}_{got}.jpg")
        import time
        for attempt in range(4):
            try:
                with urllib.request.urlopen(urllib.request.Request(ii["thumburl"].replace("://thumb.wikimedia.org/", "://upload.wikimedia.org/").split("?")[0], headers=UA), timeout=60) as r:
                    blob = r.read()
                break
            except urllib.error.HTTPError as e:
                if e.code != 429: raise
                time.sleep(6 * (attempt + 1))
        else:
            continue
        open(fn, "wb").write(blob); time.sleep(2.5)
        artist = md.get("Artist", {}).get("value", "unknown")
        import re; artist = re.sub("<[^>]+>", "", artist).strip()
        credits.append(f"{os.path.basename(fn)}: {p['title']} — {artist} — {md.get('LicenseShortName', {}).get('value')} — {ii['descriptionurl']}")
        got += 1
        if got == 2: break
    import time; time.sleep(3)
    print(q, got)
open(os.path.join(OUT, "CREDITS.txt"), "a").write("\n".join(credits) + "\n")
