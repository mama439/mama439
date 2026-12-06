"""Generate a vertical TikTok video: an AI voice explains the rich mindset."""
import math, os, subprocess, wave, struct
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
GOLD = (245, 197, 66)
WHITE = (245, 245, 245)
FONT_B = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FONT_M = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"

# (text shown on screen, text spoken)
SCRIPT = [
    ("Les riches ne travaillent pas plus que toi.", "Les riches ne travaillent pas plus que toi."),
    ("Ils pensent différemment.", "Ils pensent différemment."),
    ("Toi, tu échanges ton temps contre de l'argent.", "Toi, tu échanges ton temps contre de l'argent."),
    ("Eux, ils construisent des choses qui rapportent même quand ils dorment.", "Eux, ils construisent des choses qui rapportent, même quand ils dorment."),
    ("Toi, tu demandes : combien ça coûte ?", "Toi, tu demandes : combien ça coûte ?"),
    ("Eux, ils demandent : combien ça va me rapporter ?", "Eux, ils demandent : combien ça va me rapporter ?"),
    ("Toi, tu dépenses d'abord et tu épargnes ce qui reste.", "Toi, tu dépenses d'abord, et tu épargnes ce qui reste."),
    ("Eux, ils investissent d'abord et vivent avec le reste.", "Eux, ils investissent d'abord, et vivent avec le reste."),
    ("Change ta façon de penser… ton compte en banque suivra.", "Change ta façon de penser, et ton compte en banque suivra."),
    ("Abonne-toi pour la partie 2 !", "Abonne-toi pour la partie deux."),
]
GAP = 0.35  # seconds of silence between lines

# ---------- audio ----------
segments, t = [], 0.6
samples_all = []
rate = None
for i, (_, spoken) in enumerate(SCRIPT):
    f = os.path.join(OUT, f"seg{i}.wav")
    subprocess.run(["espeak-ng", "-v", "mb-fr1", "-s", "148", "-p", "40", "-w", f, spoken], check=True)
    with wave.open(f) as w:
        rate = w.getframerate()
        data = struct.unpack(f"<{w.getnframes()}h", w.readframes(w.getnframes()))
    dur = len(data) / rate
    segments.append((t, t + dur))
    samples_all.append((t, data))
    t += dur + GAP
TOTAL = t + 1.0

pcm = [0] * int(TOTAL * rate)
for start, data in samples_all:
    o = int(start * rate)
    for k, s in enumerate(data):
        pcm[o + k] = s
with wave.open(os.path.join(OUT, "voice.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
    w.writeframes(struct.pack(f"<{len(pcm)}h", *pcm))

def level(ts):
    a, b = int(ts * rate), int((ts + 1 / FPS) * rate)
    chunk = pcm[a:b] or [0]
    return min(1.0, math.sqrt(sum(x * x for x in chunk) / len(chunk)) / 6000)

# ---------- visuals ----------
bg = Image.new("RGB", (W, H))
d = ImageDraw.Draw(bg)
for y in range(H):
    k = y / H
    d.line([(0, y), (W, y)], fill=(int(8 + 10 * k), int(8 + 6 * k), int(18 + 22 * (1 - k))))
glow = Image.new("RGB", (W, H), 0)
ImageDraw.Draw(glow).ellipse([W/2-420, 560-420, W/2+420, 560+420], fill=(70, 50, 10))
bg = Image.blend(bg, Image.composite(glow, bg, glow.convert("L").filter(ImageFilter.GaussianBlur(140))), 0.9)
fb = ImageFont.truetype(FONT_B, 76)
fs = ImageFont.truetype(FONT_M, 40)
ft = ImageFont.truetype(FONT_B, 44)

def wrap(text, font, maxw):
    lines, cur = [], ""
    for word in text.split():
        test = (cur + " " + word).strip()
        if font.getlength(test) <= maxw: cur = test
        else: lines.append(cur); cur = word
    lines.append(cur)
    return lines

frames_dir = os.path.join(OUT, "frames"); os.makedirs(frames_dir, exist_ok=True)
smooth = 0
for n in range(int(TOTAL * FPS)):
    ts = n / FPS
    smooth = smooth * 0.6 + level(ts) * 0.4
    im = bg.copy(); dr = ImageDraw.Draw(im)
    # header
    dr.rounded_rectangle([W/2-260, 150, W/2+260, 230], 40, outline=GOLD, width=4)
    dr.text((W/2, 190), "MINDSET DE RICHE", font=ft, fill=GOLD, anchor="mm")
    # AI orb, pulsing with the voice
    cx, cy = W/2, 560
    for r_i in range(4, 0, -1):
        r = 130 + r_i * 38 + smooth * 70 * r_i / 2 + 6 * math.sin(ts * 2 + r_i)
        c = tuple(int(v * (0.25 + 0.12 * (4 - r_i))) for v in GOLD)
        dr.ellipse([cx-r, cy-r, cx+r, cy+r], outline=c, width=5)
    core = 130 + smooth * 25
    dr.ellipse([cx-core, cy-core, cx+core, cy+core], fill=(25, 20, 8), outline=GOLD, width=6)
    # equalizer bars inside the orb
    for b in range(7):
        h = 18 + smooth * 110 * (0.5 + 0.5 * math.sin(ts * 14 + b * 1.7)) * (1 - abs(b - 3) / 5)
        x = cx - 90 + b * 30
        dr.rounded_rectangle([x-9, cy-h/2, x+9, cy+h/2], 9, fill=GOLD)
    dr.text((cx, cy + 250), "IA • COACH BUSINESS", font=fs, fill=(200, 200, 210), anchor="mm")
    # caption: word-by-word for the current line
    for i, (s, e) in enumerate(segments):
        if s - 0.05 <= ts < e + GAP:
            words = SCRIPT[i][0].split()
            shown = max(1, min(len(words), int((ts - s) / (e - s) * len(words)) + 1))
            lines = wrap(SCRIPT[i][0], fb, W - 140)
            y0 = 1230 - (len(lines) - 1) * 50
            idx = 0
            for li, line in enumerate(lines):
                lw = line.split()
                x = W/2 - fb.getlength(line) / 2
                for wd in lw:
                    if idx < shown:
                        col = GOLD if idx == shown - 1 and ts < e else WHITE
                        dr.text((x+4, y0 + li*100 + 4), wd, font=fb, fill=(0, 0, 0))
                        dr.text((x, y0 + li*100), wd, font=fb, fill=col)
                    x += fb.getlength(wd + " ")
                    idx += 1
            break
    # progress bar
    dr.rectangle([0, H-14, W * ts / TOTAL, H], fill=GOLD)
    im.save(os.path.join(frames_dir, f"f{n:05d}.png"), compress_level=1)

subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
                "-i", os.path.join(frames_dir, "f%05d.png"), "-i", os.path.join(OUT, "voice.wav"),
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-b:a", "160k",
                "-shortest", os.path.join(OUT, "tiktok_mindset_riche.mp4")], check=True)
print("done", TOTAL)
