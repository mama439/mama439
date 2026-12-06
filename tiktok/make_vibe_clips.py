"""Beat-synced luxury TikTok mixing REAL video clips (Wikimedia Commons, see _build/clips_commons/CREDITS.txt)
with luxury photos: one cut on every beat of the track, letter-spaced text line, cinematic grade.
Run with _build/cb_venv/bin/python.  Env: TRACK, TEXT, SEED, LEN, OUT_NAME, SILENT=1 (no audio)."""
import glob, os, random, subprocess
import numpy as np, librosa

HERE = os.path.dirname(os.path.abspath(__file__))
CLIPS = sorted(glob.glob(os.path.join(HERE, "_build", "clips_commons", "*.webm")))
SKIP = {"00_0", "02_0", "02_1", "06_1", "09_0", "09_1", "05_1", "14_1", "25_1", "03_0", "03_1"}
PHOTOS = [f for f in sorted(glob.glob(os.path.join(HERE, "_build", "commons", "*.jpg"))) if os.path.basename(f)[:-4] not in SKIP]
PHOTOS += [f for f in sorted(glob.glob(os.path.join(HERE, "_build", "commons2", "*.jpg"))) if os.path.basename(f)[:-4] not in {"07_1", "22_1"}]
TRACK = os.path.join(HERE, "_build", "music", os.environ.get("TRACK", "memories_129") + ".wav")
LEN = float(os.environ.get("LEN", "14")); FPS = 30
SEED = int(os.environ.get("SEED", "7")); random.seed(SEED)
WORK = os.path.join(HERE, "_build", f"vclips_{SEED}"); os.makedirs(WORK, exist_ok=True)

y, sr = librosa.load(TRACK, sr=22050)
_, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
rms = librosa.feature.rms(y=y)[0]; rt = librosa.times_like(rms, sr=sr)
if os.environ.get("START"):
    start = float(os.environ["START"]); LEN = min(LEN, len(y) / sr - start)
else:
    start = max((b for b in beats if 5 < b < len(y) / sr - LEN - 1), key=lambda b: rms[(rt >= b) & (rt < b + LEN)].mean())
bt = [b - start - 0.03 for b in beats if start < b - 0.03 < start + LEN - 0.2]
period = float(np.median(np.diff(bt))) if len(bt) > 2 else 0.5
while bt and bt[-1] + period < LEN - 0.15: bt.append(bt[-1] + period)   # keep the beat grid going to the end
if os.environ.get("PRO"):   # build-up: half-beat cuts in the last quarter
    bt = sorted(set(bt + [b + period / 2 for b in bt if b > LEN * 0.75 and b + period / 2 < LEN - 0.15]))
cuts = [0.0] + bt + [LEN]
PRO = bool(os.environ.get("PRO"))  # "real edit": slow-mo footage, punch-zoom + flash on strong beats, film grade

dur = {c: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", c])) for c in CLIPS}
grade = "eq=contrast=1.15:brightness=-0.05:saturation=0.85,vignette=PI/5,format=yuv420p"
if PRO:  # teal shadows / warm highlights, deeper blacks
    grade = ("eq=contrast=1.22:brightness=-0.06:saturation=0.9,colorbalance=rs=-0.06:bs=0.08:rh=0.07:bh=-0.05,"
             "vignette=PI/4.5,format=yuv420p")
segs = []
photos = random.sample(PHOTOS, len(PHOTOS))
# clip rotation: cars first and most often, the rest for variety
pref = ["ferrari_drone", "liberty_walk", "city_night", "ferrari_drone", "liberty_walk", "helicopter_london", "speedboat"]
by = {os.path.basename(c)[:-5]: c for c in CLIPS}
clips = [by[n] for n in pref if n in by] + [c for c in CLIPS if os.path.basename(c)[:-5] not in pref]
ci = 0
for k in range(len(cuts) - 1):
    FR = max(1, round(cuts[k + 1] * FPS) - round(cuts[k] * FPS))
    seg = os.path.join(WORK, f"s{k:03d}.mp4")
    strong = PRO and k > 0 and k % 4 == 0   # every 4th beat: punch-in zoom + white flash
    punch = (f",zoompan=z='max(1,1.22-{0.22 / max(1, FR * 0.5):.4f}*on)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS},"
             f"fade=t=in:st=0:d=0.12:color=white") if strong else ""
    if k % 5 in (1, 3) or k == 0 or not CLIPS:   # luxury photo with a slow push-in
        src = photos[k % len(photos)]
        if k == 0 and os.environ.get("INTRO"): src = os.path.join(HERE, "_build", os.environ["INTRO"] + ".jpg")
        vf = (f"scale=-2:2880,crop='min(iw,1620)':2880,zoompan=z='1.02+{0.07 / FR:.5f}*on':"
              f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={FR}:s=1080x1920:fps={FPS}{punch},{grade}")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", vf, "-frames:v", str(FR)]
    else:                              # real moving footage, cropped to 9:16
        c = clips[ci % len(clips)]; ci += 1
        t0 = random.uniform(1, max(1.1, dur[c] - 2))
        slow = "setpts=1.6*PTS," if PRO else ""   # cinematic slow motion
        vf = f"{slow}scale=-2:1920,crop=1080:1920:(iw-1080)/2+{random.randint(-200, 200)}:0,fps={FPS}{punch},{grade}"
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t0:.2f}", "-i", c, "-vf", vf, "-frames:v", str(FR), "-an"]
    subprocess.run(cmd + ["-c:v", "libx264", "-crf", "18", seg], check=True)
    segs.append(seg)
lst = os.path.join(WORK, "list.txt"); open(lst, "w").writelines(f"file '{s}'\n" for s in segs)

tf = os.path.join(WORK, "text.txt")
open(tf, "w", encoding="utf-8").write("  ".join(" ".join(w) for w in os.environ.get("TEXT", "toi & moi dans 3 ans").upper().split()))
hook_end = cuts[min(4, len(cuts) - 1)] if PRO else 0
draw = (f"drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-Medium.otf:textfile={tf}:fontsize=34:fontcolor=white:"
        f"shadowcolor=black@0.6:shadowx=2:shadowy=2:x=(w-text_w)/2:y=h*0.42:enable='gte(t,{hook_end:.2f})':alpha='min(1,(t-{hook_end:.2f})/0.4)'")
if PRO:
    hf = os.path.join(WORK, "hook.txt"); open(hf, "w", encoding="utf-8").write(os.environ.get("HOOK", "TOI & MOI\nDANS 3 ANS").replace("\\n", "\n"))
    draw = (f"drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-Black.otf:textfile={hf}:fontsize=110:fontcolor=white:line_spacing=10:"
            f"text_align=C:shadowcolor=black@0.7:shadowx=4:shadowy=4:x=(w-text_w)/2:y=(h-text_h)/2:enable='lt(t,{hook_end:.2f})':"
            f"alpha='min(1,t/0.25)*min(1,({hook_end:.2f}-t)/0.2)'," + draw)
if os.environ.get("CENTER_TEXT"):   # one bold line in the middle for the whole video
    cf = os.path.join(WORK, "center.txt"); open(cf, "w", encoding="utf-8").write(os.environ["CENTER_TEXT"].upper())
    draw = (f"drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-Black.otf:textfile={cf}:fontsize=120:fontcolor=white:"
            f"shadowcolor=black@0.75:shadowx=5:shadowy=5:x=(w-text_w)/2:y=(h-text_h)/2:alpha='min(1,t/0.3)'")
out = os.path.join(HERE, os.environ.get("OUT_NAME", "tiktok_vibe_clips.mp4"))
enc = ["-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level", "4.1", "-b:v", "8M", "-maxrate", "10M",
       "-bufsize", "16M", "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
if os.environ.get("SILENT"):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-vf", draw, "-an"] + enc + [out], check=True)
else:
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-ss", f"{start:.3f}", "-t", f"{LEN:.3f}", "-i", TRACK, "-vf", draw,
                    "-af", f"afade=t=out:st={LEN - 0.8:.2f}:d=0.8,loudnorm=I=-12:TP=-1", "-map", "0:v", "-map", "1:a"] + enc +
                   ["-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", "-shortest", out], check=True)
print("done", out, len(segs), "cuts,", len(CLIPS), "clips")
