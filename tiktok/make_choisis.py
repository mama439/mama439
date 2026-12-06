"""Interactive 'CHOISIS TA VIE' TikTok: split-screen duels (top = 1, bottom = 2) with a 3-2-1 countdown on
the beats, round counter, hook title and a 'comment your choices' end card. Real stock footage (Mixkit)
and photos (Wikimedia Commons). Silent export (add the song in TikTok) + preview with the track.
Run with _build/cb_venv/bin/python."""
import json, os, subprocess
import numpy as np, librosa

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, "_build")
MIX = json.load(open(os.path.join(B, "mixkit", "order.json")))
TRACK = os.path.join(B, "music", os.environ.get("TRACK", "ta_musique") + ".wav")
LEN = 14.0; FPS = 30
WORK = os.path.join(B, "choisis"); os.makedirs(WORK, exist_ok=True)
FB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"; FS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
GOLD = "0xF5C542"

def M(n, t=0.3): return ("clip", MIX[n], t)
def P(path): return ("photo", os.path.join(B, path + ".jpg"), 0)
ROUNDS = [  # (title, (label1, source1), (label2, source2))
    ("VOITURE", ("LAFERRARI", P("commons2/05_0")), ("LAMBORGHINI", P("commons2/16_0"))),
    ("VILLE", ("DUBAÏ", M(26)), ("SINGAPOUR", P("commons2/09_1"))),
    ("MONTRE", ("ROLEX", P("commons2/12_0")), ("AUDEMARS PIGUET", P("commons/24_0"))),
    ("VOYAGE", ("JET PRIVÉ", M(36, 0.45)), ("YACHT", M(93))),
    ("DÉTENTE", ("PISCINE", M(74)), ("PLAGE", M(76))),
    ("FORTUNE", ("CASH", M(61)), ("LINGOTS D'OR", P("commons/15_1"))),
]

y, sr = librosa.load(TRACK, sr=22050, duration=LEN)
_, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
beats = [float(b) - 0.03 for b in beats if b > 0.5]
period = float(np.median(np.diff(beats)))
while len(beats) < 3 * len(ROUNDS) + 1: beats.append(beats[-1] + period)
r_start = [beats[3 * i] for i in range(len(ROUNDS))]
r_end = r_start[1:] + [beats[3 * len(ROUNDS)]]
END0 = r_end[-1]
print(f"beat {period:.3f}s, hook 0-{r_start[0]:.2f}s, duels until {END0:.2f}s, end card until {LEN}s")

def esc(t): return t.replace("'", "’").replace(":", "\\:")

def half(src, dur, out, h=950):
    kind, f, frac = src
    if kind == "clip":
        d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
        inp = ["-ss", f"{d * frac:.2f}", "-i", f]; pre = "setpts=1.3*PTS,"
    else:
        inp = ["-loop", "1", "-i", f]; pre = ""
    n = int(round(dur * FPS))
    vf = (f"{pre}scale=1080:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:{h},"
          f"zoompan=z='1.0+{0.06 / n:.5f}*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x{h}:fps={FPS},"
          f"eq=contrast=1.15:saturation=1.05,unsharp=5:5:0.8,format=yuv420p")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error"] + inp + ["-vf", vf, "-frames:v", str(n), "-an",
                    "-c:v", "libx264", "-crf", "17", out], check=True)

segs = []
# hook: full-screen tunnel shot + big title
hook = os.path.join(WORK, "hook.mp4"); n = int(round(r_start[0] * FPS))
d3 = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", MIX[3]]))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{d3 * 0.2:.2f}", "-i", MIX[3], "-vf",
                f"fps={FPS},crop=ih*9/16:ih,scale=1080:1920:flags=lanczos,eq=brightness=-0.12:contrast=1.2,unsharp=5:5:0.8,"
                f"drawtext=fontfile={FB}:text='CHOISIS':fontsize=170:fontcolor=white:x=(w-text_w)/2:y=h*0.36:shadowcolor=black@0.7:shadowx=5:shadowy=5,"
                f"drawtext=fontfile={FB}:text='TA VIE':fontsize=170:fontcolor={GOLD}:x=(w-text_w)/2:y=h*0.36+180:shadowcolor=black@0.7:shadowx=5:shadowy=5,"
                f"drawtext=fontfile={FS}:text='{esc('6 duels · tu ne gardes qu’un des deux')}':fontsize=44:fontcolor=white:x=(w-text_w)/2:y=h*0.36+400,"
                "format=yuv420p", "-frames:v", str(n), "-an", "-c:v", "libx264", "-crf", "17", hook], check=True)
segs.append(hook)

for i, (title, (l1, s1), (l2, s2)) in enumerate(ROUNDS):
    dur = r_end[i] - r_start[i]; n = int(round(r_end[i] * FPS)) - int(round(r_start[i] * FPS)); dur = n / FPS
    top, bot = os.path.join(WORK, f"r{i}a.mp4"), os.path.join(WORK, f"r{i}b.mp4")
    half(s1, dur, top); half(s2, dur, bot)
    b1, b2 = beats[3 * i + 1] - r_start[i], beats[3 * i + 2] - r_start[i]   # countdown switches on the beats
    cd = (f"drawtext=fontfile={FB}:text='3':fontsize=150:fontcolor=white:x=w-150:y=h/2-text_h/2:enable='lt(t,{b1:.3f})',"
          f"drawtext=fontfile={FB}:text='2':fontsize=150:fontcolor=white:x=w-150:y=h/2-text_h/2:enable='between(t,{b1:.3f},{b2:.3f})',"
          f"drawtext=fontfile={FB}:text='1':fontsize=150:fontcolor={GOLD}:x=w-150:y=h/2-text_h/2:enable='gte(t,{b2:.3f})'")
    lab = lambda txt, num, yy: (f"drawtext=fontfile={FB}:text='{num}':fontsize=96:fontcolor={GOLD}:x=50:y={yy}:shadowcolor=black@0.8:shadowx=4:shadowy=4,"
                                f"drawtext=fontfile={FB}:text='{esc(txt)}':fontsize=64:fontcolor=white:x=140:y={yy}+18:shadowcolor=black@0.8:shadowx=3:shadowy=3")
    fc = (f"[0:v][1:v]vstack=inputs=2,pad=1080:1920:0:10:black[v];"
          f"[v]drawbox=x=0:y=955:w=1080:h=10:color={GOLD}@1:t=fill,"
          f"drawbox=x=410:y=900:w=260:h=120:color=black@0.85:t=fill,"
          f"drawtext=fontfile={FB}:text='OU':fontsize=80:fontcolor={GOLD}:x=(w-text_w)/2:y=960-text_h/2,"
          f"drawtext=fontfile={FS}:text='DUEL {i + 1}/6 · {esc(title)}':fontsize=40:fontcolor=white:x=(w-text_w)/2:y=70:box=1:boxcolor=black@0.55:boxborderw=18,"
          + lab(l1, "1", 820) + "," + lab(l2, "2", 1010) + "," + cd +
          ",fade=t=in:st=0:d=0.08:color=white,format=yuv420p")
    seg = os.path.join(WORK, f"round{i}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", top, "-i", bot, "-filter_complex", fc, "-frames:v", str(n),
                    "-c:v", "libx264", "-crf", "17", seg], check=True)
    segs.append(seg)

# end card: blurred last duel + call to action
endc = os.path.join(WORK, "end.mp4"); n = int(round(LEN * FPS)) - int(round(END0 * FPS))
last = os.path.join(WORK, "last.png")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-sseof", "-0.1", "-i", segs[-1], "-frames:v", "1", "-update", "1", last], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", str(FPS), "-i", last, "-vf",
                "boxblur=20:2,eq=brightness=-0.25,"
                f"drawtext=fontfile={FB}:text='COMMENTE':fontsize=130:fontcolor=white:x=(w-text_w)/2:y=h*0.36,"
                f"drawtext=fontfile={FB}:text='TES 6 CHOIX':fontsize=130:fontcolor={GOLD}:x=(w-text_w)/2:y=h*0.36+150,"
                f"drawtext=fontfile={FS}:text='ex \\: 1 2 2 1 1 2':fontsize=60:fontcolor=white:x=(w-text_w)/2:y=h*0.36+340,"
                "format=yuv420p", "-frames:v", str(max(1, n)), "-an", "-c:v", "libx264", "-crf", "17", endc], check=True)
segs.append(endc)

lst = os.path.join(WORK, "list.txt"); open(lst, "w").writelines(f"file '{s}'\n" for s in segs)
enc = ["-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level", "4.1", "-b:v", "9M", "-maxrate", "11M",
       "-bufsize", "18M", "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
silent = os.path.join(HERE, "tiktok_choisis_ta_vie_sans_son.mp4")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-vf", f"fps={FPS}"] + enc + ["-an", silent], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", TRACK, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-af", "loudnorm=I=-12:TP=-1", "-c:a", "aac", "-b:a", "192k", "-shortest",
                os.path.join(HERE, "tiktok_choisis_ta_vie_apercu_avec_son.mp4")], check=True)
print("done")
