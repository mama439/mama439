"""Full-screen vibe TikTok on a REAL free-licensed track (Wikimedia Commons, see _build/music/CREDITS.txt).
Detects the beats of the track, keeps its most energetic ~14 s (the drop), and cuts a photo on
every beat (two per beat in the last stretch), with zoom punches, pan and film grade.
Run with _build/cb_venv/bin/python (needs librosa).  Usage: make_vibe_music.py <track name> [seconds]
"""
import glob, os, random, subprocess, sys
import numpy as np, librosa

HERE = os.path.dirname(os.path.abspath(__file__))
MUSIC = os.path.join(HERE, "_build", "music")
SRC = os.path.join(HERE, "_build", "commons")
NAME = sys.argv[1] if len(sys.argv) > 1 else "street_trap"
LEN = float(sys.argv[2]) if len(sys.argv) > 2 else 14.0
WORK = os.path.join(HERE, "_build", "vibe_music_" + NAME); os.makedirs(WORK, exist_ok=True)
SERIF_I = "/usr/share/fonts/truetype/crosextra/Caladea-Italic.ttf"
FPS = 30
random.seed(int(os.environ.get("SEED", "21")))

track = glob.glob(os.path.join(MUSIC, NAME + ".*"))[0]
y, sr = librosa.load(track, sr=22050, mono=True)
tempo, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
tempo = float(np.atleast_1d(tempo)[0])
rms = librosa.feature.rms(y=y)[0]; rt = librosa.times_like(rms, sr=sr)
# pick the start beat whose next LEN seconds have the most energy (skip the first 5 s of intro)
best, start = -1, beats[0]
for b in beats:
    if b < 5 or b + LEN > len(y) / sr - 1: continue
    e = rms[(rt >= b) & (rt < b + LEN)].mean()
    if e > best: best, start = e, b
if os.environ.get("START"):  # use the track from a fixed point (e.g. 0 for a clip the user sent)
    start = float(os.environ["START"]); LEN = min(LEN, len(y) / sr - start)
bt = [b - start for b in beats if start <= b < start + LEN]
if bt[0] > 0.05: bt.insert(0, 0.0)  # cover the intro before the first beat
print(f"{NAME}: tempo {tempo:.0f} bpm, using {start:.1f}s -> {start + LEN:.1f}s, {len(bt)} beats")

# cut points: every beat, then every half beat for the last 30%
DIV = int(os.environ.get("CUT_DIV", "1"))  # cuts per beat (2 = on every half beat)
period = float(np.median(np.diff(bt[1:]))) if len(bt) > 2 else 60 / tempo
while bt[-1] + period < LEN - 0.05: bt.append(bt[-1] + period)  # keep the grid going to the end
cuts = []
for i in range(len(bt)):
    a = bt[i]; b = bt[i + 1] if i + 1 < len(bt) else LEN
    n = DIV * 2 if a > LEN * 0.8 else (DIV if a > LEN * 0.7 or DIV > 1 else 1)
    if os.environ.get("EVERY_BEAT"): n = 1  # exactly one cut per beat, no speed-up
    if i == 0 and a == 0.0 and DIV > 1: n = 1  # intro shot before the first beat
    cuts += [a + (b - a) * j / n for j in range(n)]
cuts.append(LEN)
LEAD = float(os.environ.get("LEAD", "0"))  # cut a hair before the beat: feels tighter
cuts = [0.0] + [max(0.05, c - LEAD) for c in cuts[1:-1]] + [LEN]

PHOTOS = ["11_1", "12_0", "15_0", "17_0", "01_0", "24_0", "16_1", "22_0", "03_0", "27_1", "20_0", "18_0",
          "05_0", "13_0", "23_0", "15_1", "28_1", "29_1", "12_1", "04_0", "21_1", "06_0", "22_1", "26_1",
          "24_1", "00_1", "17_1", "27_0", "03_1", "19_1", "28_0", "25_0", "01_1", "08_1", "13_1", "20_1"]
if os.environ.get("PHOTO_DIR"):
    skip = set(os.environ.get("SKIP", "").split(","))
    PHOTOS = []
    for dname in os.environ["PHOTO_DIR"].split(","):
        PHOTOS += [os.path.splitext(f)[0] for f in sorted(glob.glob(os.path.join(HERE, "_build", dname, "*.jpg")))
                   if f"{dname}/{os.path.splitext(os.path.basename(f))[0]}" not in skip]
    order = random.sample(PHOTOS, len(PHOTOS)) * 3
else:
    order = PHOTOS + random.sample(PHOTOS, len(PHOTOS))
GENTLE = bool(os.environ.get("GENTLE"))
segs = []
for k in range(len(cuts) - 1):
    f0, f1 = round(cuts[k] * FPS), round(cuts[k + 1] * FPS); FR = max(1, f1 - f0)
    src = (order[k % len(order)] if os.path.isabs(order[k % len(order)]) else os.path.join(SRC, order[k % len(order)])) + ".jpg"
    if GENTLE:   # smooth push-in, no shake (cinematic stock-footage feel)
        z = f"1.02+{0.07 / FR:.5f}*on"; sx = sy = 0
    else:
        z0 = random.uniform(1.18, 1.3)
        z = f"max(1.04,{z0:.3f}-{(z0 - 1.04) / max(1, FR * 0.6):.4f}*on)"
        sx, sy = random.choice([-1, 1]) * 14, random.choice([-1, 1]) * 9
    pan = random.choice(["(iw-iw/zoom)*on/%d" % FR, "(iw-iw/zoom)*(1-on/%d)" % FR, "iw/2-(iw/zoom/2)"])
    vf = (f"scale=-2:2880,crop='min(iw,1620)':2880,"
          f"zoompan=z='{z}':x='{pan}+{sx}*sin(on*2.1)':y='ih/2-(ih/zoom/2)+{sy}*cos(on*1.7)':d={FR}:s=1080x1920:fps={FPS},"
          f"eq=contrast=1.2:brightness=-0.07:saturation={random.choice([0.55, 0.65, 0.75])},vignette=PI/4,noise=alls=6:allf=t,"
          + ("fade=t=in:st=0:d=0.1:color=white," if k % 8 == 4 and FR > 6 and not GENTLE else "") + "format=yuv420p")
    seg = os.path.join(WORK, f"seg{k:03d}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", vf, "-frames:v", str(FR),
                    "-c:v", "libx264", "-crf", "18", seg], check=True)
    segs.append(seg)

lst = os.path.join(WORK, "list.txt")
open(lst, "w").writelines(f"file '{s}'\n" for s in segs)
if os.environ.get("TEXT"):   # small letter-spaced uppercase line (ME & YOU IN 3 YEARS look)
    tf = os.path.join(WORK, "text.txt")
    open(tf, "w", encoding="utf-8").write("  ".join(" ".join(w) for w in os.environ["TEXT"].upper().split()))
    draw = (f"drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-Medium.otf:textfile={tf}:fontsize=34:fontcolor=white:"
            f"shadowcolor=black@0.6:shadowx=2:shadowy=2:x=(w-text_w)/2:y=h*{os.environ.get('TEXT_Y', '0.42')}:alpha='min(1,t/0.5)'")
else:
    draw = (f"drawtext=fontfile={SERIF_I}:text='notre vibe':fontsize=110:fontcolor=0xF5F0E6:"
            f"shadowcolor=black@0.6:shadowx=3:shadowy=3:x=(w-text_w)/2:y=(h-text_h)/2:alpha='min(1,t/0.4)'")
out = os.path.join(HERE, os.environ.get("OUT_NAME", f"tiktok_vibe_{NAME}.mp4"))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                "-ss", f"{start:.3f}", "-t", f"{LEN:.3f}", "-i", track, "-vf", draw,
                "-af", f"afade=t=out:st={LEN - 0.8:.2f}:d=0.8,loudnorm=I=-12:TP=-1",
                "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level", "4.1", "-b:v", "8M", "-maxrate", "10M", "-bufsize", "16M", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", "-shortest", "-movflags", "+faststart", out], check=True)
print("done", out, len(segs), "cuts")
