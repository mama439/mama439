"""Fast vibe TikTok: 150 bpm phonk, real free-licensed photos (Wikimedia Commons) cut every
half beat (quarter beat in the finale), zoom punches, shake, letterboxed band, film grade."""
import os, random, subprocess
from vibe_beat import make_beat

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "_build", "commons")
WORK = os.path.join(HERE, "_build", "vibe_fast"); os.makedirs(WORK, exist_ok=True)
SERIF_I = "/usr/share/fonts/truetype/crosextra/Caladea-Italic.ttf"
BPM, BEATS, FPS = 150, 32, 30; BEAT = 60 / BPM
random.seed(11)
BEAT_WAV = os.path.join(WORK, "beat.wav"); make_beat(BEAT_WAV, BPM, BEATS)

PHOTOS = ["11_1", "12_0", "15_0", "17_0", "01_0", "24_0", "16_1", "22_0", "03_0", "27_1", "20_0", "18_0",
          "05_0", "13_0", "23_0", "15_1", "28_1", "29_1", "12_1", "04_0", "21_1", "06_0", "22_1", "26_1",
          "24_1", "00_1", "17_1", "27_0", "03_1", "19_1", "28_0", "25_0", "01_1", "08_1", "13_1", "20_1"]
# second pass in a different order so repeats don't look the same
order = PHOTOS + random.sample(PHOTOS, len(PHOTOS))
LENS = [1] * 4 + [0.5] * 48 + [0.25] * 16          # beats per cut: 4 + 24 + 4 = 32 beats
assert abs(sum(LENS) - BEATS) < 1e-9

segs, acc = [], 0.0
for k, nb in enumerate(LENS):
    f0, f1 = round(acc * BEAT * FPS), round((acc + nb) * BEAT * FPS); acc += nb
    FR = max(1, f1 - f0)
    src = os.path.join(SRC, order[k % len(order)] + ".jpg")
    # zoom punch: starts zoomed in and snaps out, plus a small shake
    z0 = random.uniform(1.18, 1.30)
    z = f"max(1.04,{z0:.3f}-{(z0 - 1.04) / max(1, FR * 0.6):.4f}*on)"
    sx, sy = random.choice([-1, 1]) * 14, random.choice([-1, 1]) * 9
    x = f"iw/2-(iw/zoom/2)+{sx}*sin(on*2.1)"
    y = f"ih/2-(ih/zoom/2)+{sy}*cos(on*1.7)"
    sat = random.choice([0.55, 0.65, 0.75])
    # full-screen vertical 9:16: cover-crop the photo, then pan across it so wide cars stay visible
    pan = random.choice(["(iw-iw/zoom)*on/%d" % FR, "(iw-iw/zoom)*(1-on/%d)" % FR, "iw/2-(iw/zoom/2)"])
    x = f"{pan}+{sx}*sin(on*2.1)"
    vf = (f"scale=-2:2880,crop='min(iw,1620)':2880,"
          f"zoompan=z='{z}':x='{x}':y='{y}':d={FR}:s=1080x1920:fps={FPS},"
          f"eq=contrast=1.2:brightness=-0.07:saturation={sat},vignette=PI/4,noise=alls=6:allf=t,"
          + ("fade=t=in:st=0:d=0.1:color=white," if nb >= 0.5 and k % 8 == 4 else "")
          + "format=yuv420p")
    seg = os.path.join(WORK, f"seg{k:02d}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", vf, "-frames:v", str(FR),
                    "-c:v", "libx264", "-crf", "18", seg], check=True)
    segs.append(seg)

lst = os.path.join(WORK, "list.txt")
open(lst, "w").writelines(f"file '{s}'\n" for s in segs)
draw = (f"drawtext=fontfile={SERIF_I}:text='notre vibe':fontsize=110:fontcolor=0xF5F0E6:"
        f"shadowcolor=black@0.6:shadowx=3:shadowy=3:x=(w-text_w)/2:y=(h-text_h)/2:alpha='min(1,t/0.4)'")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", BEAT_WAV,
                "-vf", draw, "-af", "loudnorm=I=-12:TP=-1", "-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level", "4.1", "-b:v", "8M", "-maxrate", "10M", "-bufsize", "16M", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", "-shortest", "-movflags", "+faststart",
                os.path.join(HERE, "tiktok_vibe_plein_ecran.mp4")], check=True)
print("done", len(segs), "cuts")
