"""Viral-style luxury montage from real stock footage (Mixkit, free licence for social media).
Hook shot + big title, one cut per beat of the track (half beats at the end), theme rotation
(cars / money / Dubai / jets / watches / yachts / night drive), speed ramps, punch zooms + flashes on
every bar, teal-orange grade, sharpened 9:16 crops. Exports a silent file (add the song in TikTok)
and a preview with the track. Run with _build/cb_venv/bin/python.
Env: TRACK (in _build/music), START, LEN, SEQ (comma list of clip numbers from _build/mixkit/order.json),
TITLE, LINE, OUT (basename), SEED."""
import json, os, random, subprocess
import numpy as np, librosa

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = json.load(open(os.path.join(HERE, "_build", "mixkit", "order.json")))
TRACK = os.path.join(HERE, "_build", "music", os.environ.get("TRACK", "ta_musique") + ".wav")
START = float(os.environ.get("START", "0")); LEN = float(os.environ.get("LEN", "14")); FPS = 30
random.seed(int(os.environ.get("SEED", "5")))
SEQ = [int(x) for x in os.environ.get("SEQ", "3,40,24,2,61,25,33,41,79,26,43,16,57,30,47,37,71,27,83,19,59,31,1,91,81,28,0,93,46,42,77,29,20,58,4,89").split(",")]
FAST = {2, 3, 13, 15, 16, 19, 20, 67, 68, 70, 1, 0}   # tunnels / night drives keep real speed
OUT = os.environ.get("OUT", "tiktok_montage_viral")
WORK = os.path.join(HERE, "_build", "montage_" + OUT); os.makedirs(WORK, exist_ok=True)

# ---- beat grid ----
y, sr = librosa.load(TRACK, sr=22050, offset=START, duration=LEN)
_, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
beats = [b - 0.03 for b in beats if 0.2 < b < LEN - 0.2]
period = float(np.median(np.diff(beats)))
while beats[-1] + period < LEN - 0.15: beats.append(beats[-1] + period)
late = [b + period / 2 for b in beats if b > LEN * 0.72 and b + period / 2 < LEN - 0.15]
cuts = [0.0] + sorted(beats + late) + [LEN]
bar_cuts = {round(b, 3) for i, b in enumerate(beats) if i % 4 == 0}     # first beat of each bar

def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
GRADE = ("eq=contrast=1.2:brightness=-0.04:saturation=1.05,colorbalance=rs=-0.07:bs=0.09:rh=0.08:bh=-0.06,"
         "unsharp=5:5:0.9,vignette=PI/4.5,noise=alls=4:allf=t,format=yuv420p")
segs = []
for k in range(len(cuts) - 1):
    FR = max(1, round(cuts[k + 1] * FPS) - round(cuts[k] * FPS))
    n = SEQ[k % len(SEQ)]; src = FILES[n]; d = dur(src)
    speed = 1.0 if n in FAST else 1.5                        # slow-mo for the luxury shots
    need = FR / FPS / speed
    t0 = random.uniform(d * 0.2, max(d * 0.2, d * 0.8 - need))
    if k == 0: t0 = d * float(os.environ.get("HOOK_T", "0.2"))   # hook: a hand-picked moment
    strong = round(cuts[k], 3) in bar_cuts or k == 1
    zoom = (f",zoompan=z='max(1,1.25-{0.25 / max(1, FR * 0.45):.4f}*on)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f"d=1:s=1080x1920:fps={FPS},fade=t=in:st=0:d=0.1:color=white") if strong else \
           f",zoompan=z='1.03+{0.05 / FR:.5f}*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS}"
    off = 0 if k == 0 else random.randint(-120, 120)
    vf = (f"setpts={speed}*PTS,crop=ih*9/16:ih:(iw-ih*9/16)/2+{off}:0,scale=1080:1920:flags=lanczos,fps={FPS}{zoom},{GRADE}")
    seg = os.path.join(WORK, f"s{k:03d}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t0:.2f}", "-i", src, "-vf", vf, "-frames:v", str(FR),
                    "-an", "-c:v", "libx264", "-crf", "17", seg], check=True)
    segs.append(seg)
lst = os.path.join(WORK, "list.txt"); open(lst, "w").writelines(f"file '{s}'\n" for s in segs)

# ---- text: big hook title over the first shot, then a small letter-spaced line ----
hook_end = cuts[1]
tf = os.path.join(WORK, "title.txt"); open(tf, "w", encoding="utf-8").write(os.environ.get("TITLE", "BORN\nTO WIN"))
lf = os.path.join(WORK, "line.txt"); open(lf, "w", encoding="utf-8").write("  ".join(" ".join(w) for w in os.environ.get("LINE", "born to win").upper().split()))
draw = (f"drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-Black.otf:textfile={tf}:fontsize=150:fontcolor=white:"
        f"line_spacing=0:text_align=C:shadowcolor=black@0.7:shadowx=5:shadowy=5:x=(w-text_w)/2:y=(h-text_h)/2:"
        f"enable='lt(t,{hook_end:.2f})':alpha='min(1,t/0.2)*min(1,({hook_end:.2f}-t)/0.12)',"
        f"drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-SemiBold.otf:textfile={lf}:fontsize=40:fontcolor=white:"
        f"shadowcolor=black@0.7:shadowx=2:shadowy=2:x=(w-text_w)/2:y=h*0.42:enable='gte(t,{hook_end:.2f})'")
enc = ["-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level", "4.1", "-b:v", "9M", "-maxrate", "11M",
       "-bufsize", "18M", "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
silent = os.path.join(HERE, OUT + "_sans_son.mp4")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-vf", draw, "-an"] + enc + [silent], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-ss", f"{START:.3f}", "-t", f"{LEN:.3f}", "-i", TRACK,
                "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-12:TP=-1", "-c:a", "aac", "-b:a", "192k",
                "-ar", "44100", "-shortest", os.path.join(HERE, OUT + "_apercu_avec_son.mp4")], check=True)
print("done", len(segs), "cuts")
