"""Nuitéo tip video (no filming): brand colours (night blue #1F2A44, cream #F5EFE6, terracotta #C8745A),
calm narration, hook text from the first frame, numbered tip cards with simple icons, soft moon/stars ambience.
Usage: python3 make_nuiteo.py <spec.json> <out.mp4>
spec: {"lines": [[wav, title, body, icon], ...]}  icon in: moon, phone, thermo, clock, bed, chat"""
import json, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, SR = 1080, 1920, 30, 44100
NIGHT, CREAM, TERRA = (31, 42, 68), (245, 239, 230), (200, 116, 90)
FB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"; FS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
SERIF = "/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf"
F = lambda p, s: ImageFont.truetype(p, s)
spec = json.load(open(sys.argv[1])); OUT = sys.argv[2]

# ---- audio: narration + soft pad ----
clips, segs, t = [], [], 0.3
for wav, *_ in spec["lines"]:
    q = os.path.join(HERE, wav.replace(".wav", "_44.wav"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(HERE, wav), "-af",
                    "highpass=f=80,acompressor=threshold=-20dB:ratio=3:makeup=3", "-ar", str(SR), "-ac", "1", q], check=True)
    with wave.open(q) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    idx = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, idx[0] - 600): idx[-1] + 1500]
    segs.append((t, t + len(a) / SR)); clips.append((t, a)); t += len(a) / SR + 0.35
TOTAL = t + 0.5; N = int(TOTAL * SR)
mix = np.zeros(N, np.float32)
for s, a in clips: mix[int(s * SR):int(s * SR) + len(a)] += a
x = np.arange(N) / SR
pad = sum(np.sin(2 * np.pi * f * x) for f in (110, 138.6, 164.8, 220)) * 0.012 * (0.7 + 0.3 * np.sin(2 * np.pi * x / 6))
mix = mix / np.abs(mix).max() * 0.9 + pad
mix /= np.abs(mix).max() * 1.05
mixp = os.path.join(HERE, "_build", "nuiteo", "mix.wav")
with wave.open(mixp, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.stack([mix, mix], 1) * 32767).astype(np.int16).tobytes())

# ---- visuals ----
rng = np.random.default_rng(3)
stars = [(rng.uniform(0, W), rng.uniform(0, 900), rng.uniform(1.5, 4), rng.uniform(0, 6)) for _ in range(70)]
yy = np.linspace(0, 1, H)[:, None, None]
grad = (np.array(NIGHT) * (1 - yy * 0.35) + np.array((14, 18, 32)) * yy * 0.35) * np.ones((1, W, 1))
BG = Image.fromarray(np.clip(grad + rng.uniform(-1, 1, (H, W, 1)), 0, 255).astype(np.uint8))
ease = lambda u: 1 - (1 - max(0, min(1, u))) ** 3

def icon(dr, kind, cx, cy, s, col):
    if kind == "moon":
        dr.ellipse([cx - s, cy - s, cx + s, cy + s], fill=col); dr.ellipse([cx - s * 0.45, cy - s * 1.1, cx + s * 1.4, cy + s * 0.75], fill=NIGHT)
    elif kind == "phone":
        dr.rounded_rectangle([cx - s * 0.55, cy - s, cx + s * 0.55, cy + s], int(s * 0.18), outline=col, width=int(s * 0.12))
        dr.line([(cx - s * 0.8, cy + s * 0.9), (cx + s * 0.8, cy - s * 0.9)], fill=col, width=int(s * 0.12))
    elif kind == "thermo":
        dr.rounded_rectangle([cx - s * 0.22, cy - s, cx + s * 0.22, cy + s * 0.4], int(s * 0.22), outline=col, width=int(s * 0.1))
        dr.ellipse([cx - s * 0.45, cy + s * 0.2, cx + s * 0.45, cy + s * 1.1], fill=col)
    elif kind == "clock":
        dr.ellipse([cx - s, cy - s, cx + s, cy + s], outline=col, width=int(s * 0.12))
        dr.line([(cx, cy), (cx, cy - s * 0.6)], fill=col, width=int(s * 0.12)); dr.line([(cx, cy), (cx + s * 0.45, cy + s * 0.2)], fill=col, width=int(s * 0.12))
    elif kind == "bed":
        dr.rounded_rectangle([cx - s, cy - s * 0.1, cx + s, cy + s * 0.45], int(s * 0.12), fill=col)
        dr.rounded_rectangle([cx - s, cy - s * 0.7, cx - s * 0.82, cy + s * 0.75], int(s * 0.08), fill=col)
        dr.rounded_rectangle([cx - s * 0.75, cy - s * 0.38, cx - s * 0.25, cy - s * 0.08], int(s * 0.12), fill=col)
        dr.rectangle([cx + s * 0.85, cy + s * 0.45, cx + s, cy + s * 0.75], fill=col)
    elif kind == "check":
        dr.ellipse([cx - s, cy - s, cx + s, cy + s], outline=col, width=int(s * 0.12))
        dr.line([(cx - s * 0.45, cy), (cx - s * 0.1, cy + s * 0.35), (cx + s * 0.5, cy - s * 0.35)], fill=col, width=int(s * 0.14), joint="curve")
    elif kind == "chat":
        dr.rounded_rectangle([cx - s, cy - s * 0.7, cx + s, cy + s * 0.5], int(s * 0.3), fill=col)
        dr.polygon([(cx - s * 0.4, cy + s * 0.45), (cx - s * 0.7, cy + s), (cx, cy + s * 0.45)], fill=col)
        for k in (-0.45, 0, 0.45): dr.ellipse([cx + s * k - s * 0.11, cy - s * 0.2, cx + s * k + s * 0.11, cy + 0.02 * s], fill=NIGHT)

def wrap(text, font, maxw):
    lines, cur = [], ""
    for w_ in text.split():
        t_ = (cur + " " + w_).strip()
        if font.getlength(t_) <= maxw: cur = t_
        else: lines.append(cur); cur = w_
    return lines + [cur]

f_brand = F(SERIF, 52); f_title = F(FB, 92); f_body = F(FS, 52); f_hook = F(FB, 104)
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                       "-i", "-", "-i", mixp, "-af", "loudnorm=I=-14:TP=-1", "-c:v", "libx264", "-crf", "19", "-maxrate", "10M",
                       "-bufsize", "16M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT],
                      stdin=subprocess.PIPE)
for n in range(int(TOTAL * FPS)):
    ts = n / FPS
    k = max(i for i, (s, e) in enumerate(segs) if ts >= s - 0.3 or i == 0)
    _, title, body, ic = spec["lines"][k]; lt = ts - segs[k][0]
    im = BG.copy(); dr = ImageDraw.Draw(im, "RGBA")
    for sx, sy, sr, ph in stars:
        a = int(90 + 80 * math.sin(ts * 1.5 + ph)); dr.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=CREAM + (a,))
    # brand header
    dr.text((W / 2, 150), "Nuitéo", font=f_brand, fill=CREAM, anchor="mm")
    dr.line([(W / 2 - 60, 195), (W / 2 + 60, 195)], fill=TERRA, width=4)
    u = ease(lt / 0.45)
    if k == 0:   # hook: text from frame 1, big moon
        icon(dr, "moon", W / 2, 620, 150, CREAM)
        for i, line in enumerate(wrap(title, f_hook, W - 140)):
            dr.text((W / 2, 980 + i * 120), line, font=f_hook, fill=CREAM, anchor="mm")
        for i, line in enumerate(wrap(body, f_body, W - 180)):
            dr.text((W / 2, 1010 + len(wrap(title, f_hook, W - 140)) * 120 + 40 + i * 70), line, font=f_body, fill=TERRA, anchor="mm")
    else:        # card slides up
        y0 = 520 + (1 - u) * 120
        card = [80, y0, W - 80, y0 + 900]
        dr.rounded_rectangle(card, 48, fill=CREAM + (int(255 * u),))
        icon(dr, ic, W / 2, y0 + 190, 95, TERRA)
        tl = wrap(title, f_title, W - 260)
        for i, line in enumerate(tl):
            dr.text((W / 2, y0 + 400 + i * 105), line, font=f_title, fill=NIGHT + (int(255 * u),), anchor="mm")
        for i, line in enumerate(wrap(body, f_body, W - 280)):
            dr.text((W / 2, y0 + 420 + len(tl) * 105 + i * 68), line, font=f_body, fill=(70, 78, 100, int(255 * u)), anchor="mm")
    # progress dots
    tot = len(spec["lines"])
    for i in range(tot):
        cx = W / 2 + (i - (tot - 1) / 2) * 44
        dr.ellipse([cx - 9, 1720 - 9, cx + 9, 1720 + 9], fill=(TERRA if i <= k else (90, 100, 125)))
    ff.stdin.write(im.convert("RGB").tobytes())
ff.stdin.close(); ff.wait()
print("done", round(TOTAL, 1))
