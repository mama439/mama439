"""Silent 'notre vibe' TikToks (the user adds the sound in TikTok). Cuts follow the beat grid of
the track the user likes (_build/music/ta_musique.wav) so the same TikTok sound lines up.

  python3 make_vibe_silent.py story   -> text story over luxury photos (serif text, line by line)
  python3 make_vibe_silent.py vibe    -> fast cuts, new photo order, 'notre vibe'
Run with _build/cb_venv/bin/python (librosa for the beat grid).
"""
import os, random, subprocess, sys
import numpy as np, librosa

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "_build", os.environ.get("PHOTO_DIR", "commons"))
MODE = sys.argv[1] if len(sys.argv) > 1 else "vibe"
WORK = os.path.join(HERE, "_build", "silent_" + MODE + os.environ.get("SEED", "")); os.makedirs(WORK, exist_ok=True)
SERIF_I = "/usr/share/fonts/truetype/crosextra/Caladea-Italic.ttf"
FPS = 30
random.seed(int(os.environ.get("SEED", 77 if MODE == "story" else 99)))

# beat grid of the user's favourite track
y, sr = librosa.load(os.path.join(HERE, "_build", "music", "ta_musique.wav"), sr=22050)
_, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
period = float(np.median(np.diff(beats)))
first = float(beats[0])

STORY = ["À 19 ans, on m'a dit que je n'y arriverais jamais.",
         "Pas de diplôme. Pas d'argent. Pas de contacts.",
         "Alors j'ai appris. Chaque soir. Seul.",
         "Le business. La crypto. L'investissement.",
         "Pendant qu'ils sortaient, je construisais.",
         "Aujourd'hui…",
         "notre vibe."]
BEATS_PER_LINE = 4

if MODE == "story":
    LEN = first + period * BEATS_PER_LINE * len(STORY) + period * 2
    div = 1                      # one photo per beat: calm enough to read
elif MODE == "calm":            # calm cinematic style: one photo every 2 beats (~1.25 s)
    LEN = float(os.environ.get("LEN", "15"))
    div = 1
else:
    LEN = 14.0
    div = 2                      # two photos per beat
grid = [0.0] + list(np.arange(first, LEN, period))
cuts = []
for i, a in enumerate(grid):
    b = grid[i + 1] if i + 1 < len(grid) else LEN
    n = 1 if i == 0 else (div * 2 if (MODE == "vibe" and a > LEN * 0.8) else div)
    cuts += [a + (b - a) * j / n for j in range(n)]
cuts.append(LEN)
if MODE == "calm":
    cuts = [0.0] + [c for c in cuts[1:-1]][1::2] + [LEN]

PHOTOS = ["11_1", "12_0", "15_0", "17_0", "01_0", "24_0", "16_1", "22_0", "03_0", "27_1", "20_0", "18_0",
          "05_0", "13_0", "23_0", "15_1", "28_1", "29_1", "12_1", "04_0", "21_1", "06_0", "22_1", "26_1",
          "24_1", "00_1", "17_1", "27_0", "03_1", "19_1", "28_0", "25_0", "01_1", "08_1", "13_1", "20_1",
          "16_0", "19_0", "23_1", "29_0", "18_1", "21_0", "14_0", "26_0"]
if os.environ.get("PHOTO_DIR"):  # use every photo of that folder, minus rejects
    import glob
    skip = set(os.environ.get("SKIP", "").split(","))
    PHOTOS = []
    for dname in os.environ["PHOTO_DIR"].split(","):  # several folders allowed, entries become full paths
        PHOTOS += [os.path.splitext(f)[0] for f in sorted(glob.glob(os.path.join(HERE, "_build", dname, "*.jpg")))
                   if f"{dname}/{os.path.splitext(os.path.basename(f))[0]}" not in skip and os.path.splitext(os.path.basename(f))[0] not in skip]
order = random.sample(PHOTOS, len(PHOTOS)) * 3

segs = []
for k in range(len(cuts) - 1):
    FR = max(1, round(cuts[k + 1] * FPS) - round(cuts[k] * FPS))
    src = (order[k] if os.path.isabs(order[k]) else os.path.join(SRC, order[k])) + ".jpg"
    if MODE in ("story", "calm"):   # slow, smooth push-in so the text stays readable
        z = f"1.0+{0.08 / FR:.5f}*on"; sx = sy = 0
    else:                 # zoom punch + shake
        z0 = random.uniform(1.18, 1.3); z = f"max(1.04,{z0:.3f}-{(z0 - 1.04) / max(1, FR * 0.6):.4f}*on)"
        sx, sy = random.choice([-1, 1]) * 14, random.choice([-1, 1]) * 9
    pan = random.choice(["(iw-iw/zoom)*on/%d" % FR, "(iw-iw/zoom)*(1-on/%d)" % FR, "iw/2-(iw/zoom/2)"])
    dark = -0.16 if MODE == "story" else (-0.1 if MODE == "calm" else -0.07)   # darker under text
    vf = (f"scale=-2:2880,crop='min(iw,1620)':2880,"
          f"zoompan=z='{z}':x='{pan}+{sx}*sin(on*2.1)':y='ih/2-(ih/zoom/2)+{sy}*cos(on*1.7)':d={FR}:s=1080x1920:fps={FPS},"
          f"eq=contrast=1.2:brightness={dark}:saturation={random.choice([0.55, 0.65, 0.75])},vignette=PI/4,noise=alls=6:allf=t,"
          f"format=yuv420p")
    seg = os.path.join(WORK, f"seg{k:03d}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", vf, "-frames:v", str(FR),
                    "-c:v", "libx264", "-crf", "18", seg], check=True)
    segs.append(seg)
lst = os.path.join(WORK, "list.txt")
open(lst, "w").writelines(f"file '{s}'\n" for s in segs)

def text_filter(path, t0, t1, size, y="(h-text_h)/2"):
    return (f"drawtext=fontfile={SERIF_I}:textfile={path}:fontsize={size}:fontcolor=0xF5F0E6:line_spacing=18:"
            f"shadowcolor=black@0.7:shadowx=3:shadowy=3:x=(w-text_w)/2:y={y}:text_align=C:"
            + ("box=1:boxcolor=black@0.45:boxborderw=40:" if MODE == "story" else "") +
            f"enable='between(t,{t0:.3f},{t1:.3f})':alpha='min(1,(t-{t0:.3f})/0.35)*min(1,({t1:.3f}-t)/0.25)'")

def wrap(t, n=22):
    out, cur = [], ""
    for w in t.split():
        if len(cur) + len(w) + 1 > n and cur: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return "\n".join(out + [cur])

filters = []
if MODE == "story":
    for i, line in enumerate(STORY):
        t0 = first + i * BEATS_PER_LINE * period; t1 = t0 + BEATS_PER_LINE * period - 0.1
        if i == len(STORY) - 1: t1 = LEN
        p = os.path.join(WORK, f"line{i}.txt"); open(p, "w", encoding="utf-8").write(wrap(line))
        filters.append(text_filter(p, t0, t1, 120 if i == len(STORY) - 1 else 84))
elif MODE == "calm":
    style = os.environ.get("STYLE", "sans"); text = os.environ.get("TEXT", "Ces millions, je les aurai.")
    if style == "spaced":   # small uppercase, wide letter spacing, centred (OUR FUTURE… look)
        text = " ".join(text.upper()); font, size, ypos = "/usr/share/fonts/opentype/inter/Inter-Medium.otf", 34, "(h-text_h)/2"
    else:                   # small clean sans sentence, upper-middle (LuxAura look)
        font, size, ypos = "/usr/share/fonts/opentype/inter/Inter-Medium.otf", 50, "h*0.42"
    p = os.path.join(WORK, "title.txt"); open(p, "w", encoding="utf-8").write(text)
    filters.append(f"drawtext=fontfile={font}:textfile={p}:fontsize={size}:fontcolor=white:shadowcolor=black@0.6:"
                   f"shadowx=2:shadowy=2:x=(w-text_w)/2:y={ypos}:alpha='min(1,t/0.6)'")
else:
    p = os.path.join(WORK, "title.txt"); open(p, "w").write("notre vibe")
    filters.append(text_filter(p, 0.0, LEN, 110))
out = os.path.join(HERE, os.environ.get("OUT_NAME", f"tiktok_vibe_{'histoire' if MODE == 'story' else 'nouvelle'}_sans_son.mp4"))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-vf", ",".join(filters),
                "-an", "-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level", "4.1",
                "-b:v", "8M", "-maxrate", "10M", "-bufsize", "16M", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], check=True)
print("done", out, f"{LEN:.1f}s", len(segs), "cuts")
