import os, subprocess
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "_build", "voices"); os.makedirs(D, exist_ok=True); P = os.path.join(HERE, "_build", "piper")
T = "En deux mille dix, un homme a payé deux pizzas, avec dix mille bitcoins. Aujourd'hui, ces bitcoins valent une fortune."
V = [("1", "fr_FR-siwis-medium", None, "Voix femme douce"), ("2", "fr_FR-upmc-medium", "0", "Voix femme posée"),
     ("3", "fr_FR-upmc-medium", "1", "Voix homme posée"), ("4", "fr_FR-gilles-low", None, "Voix homme grave"),
     ("5", "fr_FR-mls-medium", "3", "Voix narrateur")]
polish = ("highpass=f=75,equalizer=f=180:t=q:w=1:g=2.5,equalizer=f=3000:t=q:w=1.5:g=1.5,equalizer=f=7000:t=q:w=2:g=-4,"
          "acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3,aecho=0.8:0.5:35|60:0.18|0.10,"
          "apad=pad_dur=0.8,loudnorm=I=-14:TP=-1")
parts = []
fb = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", 300)
fs = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", 70)
for num, m, spk, lab in V:
    raw = os.path.join(D, f"raw{num}.wav")
    cmd = ["python3", "-m", "piper", "-m", os.path.join(P, m + ".onnx"), "-f", raw, "--length-scale", "1.04"]
    if spk: cmd += ["-s", spk]
    subprocess.run(cmd, input=T.encode(), check=True, stderr=subprocess.DEVNULL)
    im = Image.new("RGB", (1080, 1920), (14, 9, 6)); d = ImageDraw.Draw(im)
    d.text((540, 800), num, font=fb, fill=(255, 122, 26), anchor="mm")
    d.text((540, 1080), lab, font=fs, fill=(250, 246, 240), anchor="mm")
    d.text((540, 300), "QUELLE VOIX ?", font=fs, fill=(150, 135, 120), anchor="mm")
    png = os.path.join(D, f"c{num}.png"); im.save(png)
    seg = os.path.join(D, f"s{num}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png, "-i", raw, "-af", polish,
                    "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2", "-shortest", seg], check=True)
    parts.append(seg)
open(os.path.join(D, "l.txt"), "w").writelines(f"file '{p}'\n" for p in parts)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(D, "l.txt"),
                "-c", "copy", "-movflags", "+faststart", os.path.join(HERE, "choix_des_voix.mp4")], check=True)
print("ok")
