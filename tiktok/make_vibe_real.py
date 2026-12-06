"""Vibe TikTok from real stock clips: download free Pexels videos for each theme,
cut them on the phonk beat, letterbox them in a cinematic band with a dark film grade,
add the serif 'notre vibe' text and the phonk beat from make_vibe.py.

Usage: python3 make_vibe_real.py   (needs the Pexels key injected by the proxy)
"""
import json, os, subprocess, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = os.path.join(HERE, "_build", "clips"); os.makedirs(CLIPS, exist_ok=True)
BEAT_WAV = os.path.join(HERE, "_build", "vibe", "beat.wav")
SERIF_I = "/usr/share/fonts/truetype/crosextra/Caladea-Italic.ttf"
BPM = 130; BEAT = 60 / BPM; CUT = BEAT * 2; BEATS = 28; TOTAL = BEATS * BEAT
THEMES = ["sports car night", "money cash counting", "stock market chart screen", "luxury car wheel",
          "city skyline night", "bitcoin", "lion", "private jet", "luxury watch", "car headlights night",
          "trading screen", "dubai night", "supercar", "dollar bills"]
TEXT = "notre vibe"

def api(url):
    req = urllib.request.Request(url, headers={"User-Agent": "tiktok-vibe-maker/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def fetch(theme, i):
    out = os.path.join(CLIPS, f"{i:02d}.mp4")
    if os.path.exists(out) and os.path.getsize(out) > 10000:
        return out
    q = urllib.parse.quote(theme)
    data = api(f"https://api.pexels.com/videos/search?query={q}&per_page=8&orientation=landscape&size=medium")
    for v in data.get("videos", []):
        if v["duration"] < 3:
            continue
        files = sorted([f for f in v["video_files"] if f.get("width") and f["width"] <= 1920 and f.get("file_type") == "video/mp4"],
                       key=lambda f: -f["width"])
        if not files:
            continue
        req = urllib.request.Request(files[0]["link"], headers={"User-Agent": "tiktok-vibe-maker/1.0"})
        with urllib.request.urlopen(req, timeout=120) as r, open(out, "wb") as f:
            f.write(r.read())
        with open(out + ".credit.txt", "w") as f:
            f.write(f"{v['url']} by {v['user']['name']} (Pexels License)\n")
        return out
    return None

n_cuts = int(round(TOTAL / CUT))
paths = []
for i, th in enumerate(THEMES):
    p = fetch(th, i)
    print(("ok  " if p else "--  ") + th)
    if p: paths.append(p)
assert paths, "no clips downloaded"

# one graded, letterboxed segment per cut
segs = []
for k in range(n_cuts):
    src = paths[k % len(paths)]
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
    start = min(max(0.0, dur * 0.3), max(0.0, dur - CUT - 0.1))
    seg = os.path.join(CLIPS, f"seg{k:02d}.mp4")
    vf = (f"scale=1080:640:force_original_aspect_ratio=increase,crop=1080:640,"
          f"zoompan=z='1.04+0.0015*on':d=1:s=1080x640:fps=30,"
          f"eq=contrast=1.15:brightness=-0.06:saturation=0.7,vignette=PI/4,noise=alls=14:allf=t,"
          f"fade=t=in:st=0:d=0.08:color=white,"
          f"pad=1080:1920:0:560:black")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{start:.2f}", "-t", f"{CUT:.4f}", "-i", src,
                    "-vf", vf, "-an", "-r", "30", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", seg], check=True)
    segs.append(seg)

lst = os.path.join(CLIPS, "list.txt")
with open(lst, "w") as f:
    f.writelines(f"file '{s}'\n" for s in segs)
draw = (f"drawtext=fontfile={SERIF_I}:text='{TEXT}':fontsize=92:fontcolor=0xF5F0E6:"
        f"shadowcolor=black@0.6:shadowx=3:shadowy=3:x=(w-text_w)/2:y=560+320-text_h/2:alpha='min(1,t/0.6)'")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", BEAT_WAV,
                "-vf", draw, "-af", "loudnorm=I=-12:TP=-1", "-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level", "4.1", "-b:v", "8M", "-maxrate", "10M", "-bufsize", "16M", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", "-shortest", "-movflags", "+faststart",
                os.path.join(HERE, "tiktok_vibe_vraies_images.mp4")], check=True)
print("done")
