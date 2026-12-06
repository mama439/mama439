"""Download free stock video clips from Mixkit (Mixkit Free License: free for social media videos,
no attribution required) for the luxury montages. 720p files into _build/mixkit/<theme>/."""
import json, os, re, sys, time, urllib.request
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_build", "mixkit")
UA = {"User-Agent": "Mozilla/5.0 (tiktok-vibe-maker personal project)"}
THEMES = json.loads(sys.argv[1]) if len(sys.argv) > 1 else {}
PER = int(os.environ.get("PER", "8"))
BAN = re.compile(r"3d|render|animation|cartoon|illustration|toy|cleaning|camaro|dashboard-of-a-car", re.I)
index = {}
for theme, slugs in THEMES.items():
    os.makedirs(os.path.join(OUT, theme), exist_ok=True)
    got = 0
    for slug in slugs:
        try:
            req = urllib.request.Request(f"https://mixkit.co/free-stock-video/discover/{slug}/", headers=UA)
            html = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "ignore")
        except Exception as e:
            print("skip", slug, e); continue
        seen = []
        for m in re.finditer(r'href="/free-stock-video/([a-z0-9-]+)-(\d+)/"', html):
            if m.group(2) not in [s[0] for s in seen] and not BAN.search(m.group(1)): seen.append((m.group(2), m.group(1)))
        for vid, title in seen:
            if got >= PER: break
            dst = os.path.join(OUT, theme, f"{vid}_{title[:40]}.mp4")
            if not os.path.exists(dst):
                try:
                    data = urllib.request.urlopen(urllib.request.Request(f"https://assets.mixkit.co/videos/{vid}/{vid}-720.mp4", headers=UA), timeout=120).read()
                except Exception as e:
                    print("fail", vid, e); continue
                open(dst, "wb").write(data); time.sleep(0.5)
            index[dst] = {"theme": theme, "id": vid, "title": title}; got += 1
        if got >= PER: break
    print(theme, got, flush=True)
json.dump(index, open(os.path.join(OUT, "index.json"), "w"), indent=1)
