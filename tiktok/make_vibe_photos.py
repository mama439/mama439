"""Vibe TikTok from real free-licensed photos (Wikimedia Commons, see _build/commons/CREDITS.txt):
slow cinematic push-ins cut on the phonk beat, letterboxed band, dark film grade, 'notre vibe' text."""
import glob, os, random, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "_build", "commons")
WORK = os.path.join(HERE, "_build", "vibe_photos"); os.makedirs(WORK, exist_ok=True)
BEAT_WAV = os.path.join(HERE, "_build", "vibe", "beat.wav")
SERIF_I = "/usr/share/fonts/truetype/crosextra/Caladea-Italic.ttf"
BPM = 130; BEAT = 60 / BPM; CUT = BEAT * 2; BEATS = 28
FPS = 30; FR = round(CUT * FPS)
random.seed(5)

# order: alternate themes (cars, money, city, luxury...) using first photo of each query, then the second ones
ORDER = ["11_1", "12_0", "15_0", "17_0", "01_0", "24_0", "16_1", "22_0", "03_0", "27_1", "20_0", "18_0",
         "05_0", "13_0", "23_0", "15_1", "28_1", "29_1", "12_1", "04_0", "21_1", "06_0", "22_1", "26_1",
         "24_1", "00_1", "17_1", "27_0", "03_1", "19_1", "28_0", "25_0", "01_1", "08_1", "13_1", "20_1"]
imgs = [os.path.join(SRC, f"{n}.jpg") for n in ORDER]
# cut lengths in beats: 1 beat each, then half beats for the last 8 beats (faster and faster)
LENS = [1] * 20 + [0.5] * 16
assert sum(LENS) == BEATS
segs = []
for k, nb in enumerate(LENS):
    src = imgs[k % len(imgs)]
    FR = round(sum(LENS[:k + 1]) * BEAT * FPS) - round(sum(LENS[:k]) * BEAT * FPS)
    zin = random.random() < 0.7
    z = f"1.0+{0.12 / FR:.5f}*on" if zin else f"1.12-{0.12 / FR:.5f}*on"
    px = random.choice(["iw/2-(iw/zoom/2)", "(iw-iw/zoom)*on/%d" % FR, "(iw-iw/zoom)*(1-on/%d)" % FR])
    vf = (f"scale=2160:1280:force_original_aspect_ratio=increase,crop=2160:1280,"
          f"zoompan=z='{z}':x='{px}':y='ih/2-(ih/zoom/2)':d={FR}:s=1080x640:fps={FPS},"
          f"eq=contrast=1.18:brightness=-0.07:saturation=0.65,vignette=PI/4,noise=alls=6:allf=t,"
          + (f"fade=t=in:st=0:d=0.1:color=white," if nb >= 1 and k % 4 == 0 else "") + "pad=1080:1920:0:560:black,format=yuv420p")
    seg = os.path.join(WORK, f"seg{k:02d}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-vf", vf, "-frames:v", str(FR),
                    "-c:v", "libx264", "-crf", "18", seg], check=True)
    segs.append(seg)

lst = os.path.join(WORK, "list.txt")
open(lst, "w").writelines(f"file '{s}'\n" for s in segs)
draw = (f"drawtext=fontfile={SERIF_I}:text='notre vibe':fontsize=92:fontcolor=0xF5F0E6:"
        f"shadowcolor=black@0.6:shadowx=3:shadowy=3:x=(w-text_w)/2:y=880-text_h/2:alpha='min(1,t/0.6)'")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", BEAT_WAV,
                "-vf", draw, "-af", "loudnorm=I=-12:TP=-1", "-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level", "4.1", "-b:v", "8M", "-maxrate", "10M", "-bufsize", "16M", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", "-shortest", "-movflags", "+faststart",
                os.path.join(HERE, "tiktok_vibe_vraies_photos.mp4")], check=True)
print("done", len(imgs), "photos")
