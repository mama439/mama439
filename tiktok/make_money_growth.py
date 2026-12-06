"""'Le vrai prix de ton café' — data-story TikTok: a gold counter and an exponential curve show what
150 EUR/month at 7%/yr becomes from age 20 to 60, then the cost of starting at 30. Narrated (Kyutai),
synced to the narration lines (_build/<NARR_DIR>/narration.json), ticking counter sound, milestone dings.
Output: tiktok_vrai_prix_du_cafe.mp4"""
import json, math, os, re, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, "_build")
NDIR = os.path.join(B, os.environ.get("NARR_DIR", "ky_cafe")); TEMPO = float(os.environ.get("TEMPO", "1.06"))
W, H, FPS, SR = 1080, 1920, 30, 44100
GOLD, GOLD2, WHITE, GREY, RED = (245, 196, 66), (255, 225, 140), (245, 245, 245), (140, 140, 150), (235, 80, 70)
F = lambda p, s: ImageFont.truetype(p, s)
FB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"; FS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
MONO = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-ExtraBold.ttf"
ns = {}; exec(open(os.path.join(HERE, "stories", "argent_cafe.py"), encoding="utf-8").read(), ns); SCRIPT = ns["SCRIPT"]
r = 0.07 / 12; M = 150
def fv(years, start=20):
    y = max(0.0, years - start); return M * ((1 + r) ** (12 * y) - 1) / r

# ---------- audio ----------
meta = json.load(open(os.path.join(NDIR, "narration.json")))
raw = os.path.join(B, "cafe_narr.wav")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(NDIR, "narration.wav"), "-af",
                f"highpass=f=70,equalizer=f=160:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:makeup=3,atempo={TEMPO}",
                "-ar", str(SR), "-ac", "1", raw], check=True)
with wave.open(raw) as w: voice = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
segs = [(a / TEMPO, b / TEMPO) for a, b in meta["lines"]]
TOTAL = len(voice) / SR + 1.6
N = int(TOTAL * SR); voice = np.concatenate([voice, np.zeros(N - len(voice), np.float32)])
mix = voice / np.abs(voice).max() * 0.85
def add(at, sig, g):
    o = int(at * SR); seg = mix[o:o + len(sig)]; seg += sig[:len(seg)] * g
# soft dark pad
x = np.arange(N) / SR
pad = sum(np.sin(2 * np.pi * f * x) for f in (55, 82.4, 110, 164.8)) * 0.02 * (0.6 + 0.4 * np.sin(2 * np.pi * x / 8))
mix += pad.astype(np.float32)
# counting ticks on the growth lines, dings on milestones
for li in (3, 4, 5, 6, 8):
    s, e = segs[li]
    for k, tt in enumerate(np.arange(s, e, 0.07)):
        n = int(0.012 * SR); tk = np.sin(2 * np.pi * (1800 + k * 25) * np.arange(n) / SR) * np.exp(-np.arange(n) / SR * 400)
        add(tt, tk, 0.08)
    n = int(0.6 * SR); xx = np.arange(n) / SR
    add(e, (np.sin(2 * np.pi * 1568 * xx) + 0.5 * np.sin(2 * np.pi * 2349 * xx)) * np.exp(-xx * 6), 0.18 if li != 6 else 0.3)
mix /= np.abs(mix).max() * 1.05
mixp = os.path.join(B, "cafe_mix.wav")
with wave.open(mixp, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.stack([mix, mix], 1) * 32767).astype(np.int16).tobytes())

def seg_at(ts):
    for k in range(len(segs) - 1):
        if ts < segs[k + 1][0] - 0.05: return k
    return len(segs) - 1
ease = lambda u: 1 - (1 - max(0, min(1, u))) ** 3
def prog(li, ts):   # 0..1 progress through line li
    s, e = segs[li]; return max(0.0, min(1.0, (ts - s) / max(0.01, e - s)))

# ---------- static background ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
g = np.clip(1 - np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - 700) / H) ** 2) * 2.0, 0, 1) ** 2
bg = np.stack([8 + 40 * g, 7 + 30 * g, 6 + 8 * g], -1) + np.random.default_rng(2).uniform(-1.2, 1.2, (H, W, 1))
BG = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8))
CX0, CX1, CY0, CY1 = 110, 990, 700, 1250
YMAX = 420000
px = lambda age: CX0 + (age - 20) / 40 * (CX1 - CX0)
py = lambda val: CY1 - val / YMAX * (CY1 - CY0)
def euro(v): return f"{int(round(v)):,}".replace(",", " ") + " €"

def cup(dr, cx, cy, s, ts):
    dr.rounded_rectangle([cx - s, cy - s * 0.9, cx + s, cy + s], int(s * 0.25), fill=(240, 235, 225))
    dr.rectangle([cx - s, cy - s * 0.15, cx + s, cy + s * 0.25], fill=(120, 75, 45))
    dr.arc([cx + s * 0.7, cy - s * 0.5, cx + s * 1.5, cy + s * 0.5], 270, 90, fill=(240, 235, 225), width=int(s * 0.18))
    for k in range(3):
        off = math.sin(ts * 3 + k) * s * 0.15
        dr.line([(cx - s * 0.5 + k * s * 0.5 + off, cy - s * 1.1), (cx - s * 0.5 + k * s * 0.5 - off, cy - s * 1.6)], fill=(200, 200, 200), width=8)

f_title = F(FB, 54); f_cnt = F(MONO, 150); f_age = F(FS, 46); f_cap = F(FB, 80); f_small = F(FS, 26); f_lab = F(FS, 32)
out = os.path.join(HERE, "tiktok_vrai_prix_du_cafe.mp4")
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                       "-i", "-", "-i", mixp, "-af", "loudnorm=I=-13:TP=-1", "-c:v", "libx264", "-crf", "19", "-maxrate", "10M",
                       "-bufsize", "16M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out],
                      stdin=subprocess.PIPE)
for n in range(int(TOTAL * FPS)):
    ts = n / FPS; k = seg_at(ts)
    im = BG.copy(); dr = ImageDraw.Draw(im, "RGBA")
    dr.text((W / 2, 150), "LE VRAI PRIX DE TON CAFÉ", font=f_title, fill=GOLD, anchor="mm")
    # current age along the main curve
    if k <= 2: age = 20
    elif k <= 6: age = 20 + 10 * (k - 3) + 10 * ease(prog(k, ts))
    else: age = 60
    if k <= 1:   # hook: the coffee cup
        cup(dr, W / 2 - 40, 560, 170, ts)
        dr.text((W / 2, 900), "5 €" if k == 0 else "150 € / mois", font=f_cnt if k == 0 else F(MONO, 110), fill=WHITE, anchor="mm")
    else:
        val = fv(age)
        big = val if k != 9 else fv(age)
        dr.text((W / 2, 400), euro(big), font=f_cnt, fill=GOLD2 if age >= 60 else GOLD, anchor="mm")
        dr.text((W / 2, 520), f"à {int(age)} ans", font=f_age, fill=WHITE, anchor="mm")
        # axes
        dr.line([(CX0, CY1), (CX1, CY1)], fill=(90, 85, 80), width=3)
        for a in (20, 30, 40, 50, 60):
            dr.line([(px(a), CY1), (px(a), CY1 + 12)], fill=(90, 85, 80), width=3)
            dr.text((px(a), CY1 + 40), f"{a} ans", font=f_lab, fill=GREY, anchor="mm")
        # main curve with gold fill
        pts = [(px(a), py(fv(a))) for a in np.linspace(20, age, max(2, int((age - 20) * 3) + 2))]
        if len(pts) > 1:
            dr.polygon(pts + [(pts[-1][0], CY1), (pts[0][0], CY1)], fill=GOLD + (55,))
            dr.line(pts, fill=GOLD, width=8, joint="curve")
            dr.ellipse([pts[-1][0] - 14, pts[-1][1] - 14, pts[-1][0] + 14, pts[-1][1] + 14], fill=GOLD2)
        # contributions vs interest
        if k >= 7:
            paid = M * 12 * (age - 20)
            dr.rectangle([px(60) - 60, py(paid), px(60) - 20, CY1], fill=(200, 200, 210, 220))
            dr.text((px(60) - 80, py(paid) - 10), "versé : 72 000 €", font=f_lab, fill=WHITE, anchor="rb")
            dr.text((px(60) - 80, py(fv(60)) + 40), "intérêts : 321 722 €", font=f_lab, fill=GOLD2, anchor="rt")
        # late start comparison
        if k >= 8:
            a2 = 30 + 30 * (ease(prog(8, ts)) if k == 8 else 1)
            pts2 = [(px(a), py(fv(a, 30))) for a in np.linspace(30, a2, max(2, int((a2 - 30) * 3) + 2))]
            dr.line(pts2, fill=RED, width=7, joint="curve")
            dr.text((px(30), CY1 - 30), "départ à 30 ans", font=f_lab, fill=RED, anchor="lb")
            if k >= 9:
                dr.text((px(60) - 10, py(fv(60, 30)) - 20), "183 000 €", font=F(FB, 40), fill=RED, anchor="rb")
                dr.text((W / 2, 610), "÷ 2", font=F(FB, 70), fill=RED, anchor="mm")
        if k == 10:
            dr.rectangle([0, 0, W, H], fill=(0, 0, 0, 120))
            dr.text((W / 2, 900), "COMMENCE", font=F(FB, 140), fill=WHITE, anchor="mm")
            dr.text((W / 2, 1050), "AUJOURD'HUI.", font=F(FB, 140), fill=GOLD, anchor="mm")
    # captions: 3-word chunks of the current line
    s, e = segs[k]; words = re.sub(r"(\d) (\d{3})", "\\1\u00a0\\2", SCRIPT[k][0]).split(" "); chs = [words[i:i + 3] for i in range(0, len(words), 3)]
    if ts >= s - 0.05 and k != 10:
        ci = min(len(chs) - 1, int(max(0, (ts - s) / max(0.01, e - s)) * len(chs)))
        line = " ".join(chs[ci]); fsz = 80
        while F(FB, fsz).getlength(line) > W - 100: fsz -= 4
        fc = F(FB, fsz); x0 = W / 2 - fc.getlength(line) / 2
        for wd in chs[ci]:
            col = GOLD if any(ch.isdigit() for ch in wd) or wd.strip(".,…?") in ("intérêts", "moitié", "temps") else WHITE
            dr.text((x0 + 4, 1480 + 4), wd, font=fc, fill=(0, 0, 0, 170), anchor="ls"); dr.text((x0, 1480), wd, font=fc, fill=col, anchor="ls")
            x0 += fc.getlength(wd + " ")
    dr.text((W / 2, H - 70), "Exemple théorique : 150 €/mois placés à 7 %/an · pas un conseil financier", font=f_small, fill=(130, 125, 115), anchor="mm")
    ff.stdin.write(im.convert("RGB").tobytes())
ff.stdin.close(); ff.wait()
print("done", round(TOTAL, 1))
