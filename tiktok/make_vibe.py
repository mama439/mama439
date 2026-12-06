"""'Vibe' style TikTok: fast cinematic cuts on a phonk beat (money, charts, BTC coin,
night city, light streaks), letterboxed band, film grain, serif 'notre vibe' text."""
import math, os, random, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
TMP = os.path.join(HERE, "_build", "vibe"); os.makedirs(TMP, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 44100
BW, BH = 1080, 640; BY = 560          # the cinematic band
BPM = 130; BEAT = 60 / BPM
BEATS = 28; TOTAL = BEATS * BEAT
rng = np.random.default_rng(3); random.seed(3)

# ---------------- phonk beat ----------------
N = int(TOTAL * SR); out = np.zeros(N, np.float32)
def add(at, sig, g=1.0):
    o = int(at * SR); seg = out[o:o + len(sig)]; seg += sig[:len(seg)] * g
def env(L, dec): return np.exp(-np.arange(L) / SR * dec)
def cowbell(f, L=0.22):
    n = int(L * SR); x = np.arange(n) / SR
    s = np.sign(np.sin(2 * np.pi * f * x)) * 0.5 + np.sign(np.sin(2 * np.pi * f * 1.48 * x)) * 0.5
    return np.tanh(s * env(n, 14) * 1.5) * 0.5
def kick():
    n = int(0.35 * SR); x = np.arange(n) / SR
    return np.tanh(np.sin(2 * np.pi * (42 + 120 * np.exp(-x * 35)) * x) * env(n, 9) * 3)
def b808(f, L):
    n = int(L * SR); x = np.arange(n) / SR
    fr = f * (1 + 0.5 * np.exp(-x * 20))
    return np.tanh(np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(n, 2.2) * 4) * 0.7
def clap():
    n = int(0.2 * SR); return rng.standard_normal(n).astype(np.float32) * env(n, 22) * 0.5
def hat():
    n = int(0.04 * SR); return rng.standard_normal(n).astype(np.float32) * env(n, 120) * 0.25
mel = [659, 0, 784, 659, 0, 587, 659, 0, 523, 0, 587, 523, 0, 494, 523, 0]   # 16 steps / 2 bars
bass = [82.4, 82.4, 73.4, 65.4]
for b in range(BEATS):
    t = b * BEAT
    if b >= 4:  # drop after 1 bar of intro
        if b % 4 in (0, 2) or (b % 8 == 7): add(t, kick(), 0.9)
        if b % 2 == 1: add(t, clap(), 0.6)
        if b % 4 == 0: add(t, b808(bass[(b // 4) % 4], BEAT * 4), 0.8)
    for h in range(4 if b >= 4 else 0): add(t + h * BEAT / 4, hat(), 0.6 if h % 2 else 1)
    for st in range(2):
        f = mel[(b * 2 + st) % 16]
        if f: add(t + st * BEAT / 2, cowbell(f), 0.5 if b < 4 else 0.42)
out = np.tanh(out * 1.2); out /= np.abs(out).max() * 1.05
with wave.open(os.path.join(TMP, "beat.wav"), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.stack([out, out], 1) * 32767).astype(np.int16).tobytes())

# ---------------- scenes (each draws the BW x BH band) ----------------
def bills_scene(t, seed):
    r = random.Random(seed); im = Image.new("RGB", (BW, BH), (8, 10, 8)); d = ImageDraw.Draw(im, "RGBA")
    for k in range(26):
        x0 = r.uniform(-100, BW); sp = r.uniform(90, 200); y = (r.uniform(-BH, BH) + sp * t) % (BH + 300) - 150
        ang = r.uniform(0, 360) + t * r.uniform(-60, 60); sc = r.uniform(0.6, 1.4)
        bill = Image.new("RGBA", (int(220 * sc), int(100 * sc)))
        bd = ImageDraw.Draw(bill)
        bd.rectangle([0, 0, bill.width - 1, bill.height - 1], fill=(88, 110, 80, 235), outline=(150, 170, 130, 255), width=3)
        bd.ellipse([bill.width * .38, bill.height * .15, bill.width * .62, bill.height * .85], outline=(160, 180, 140, 255), width=3)
        bd.text((10, 6), "100", fill=(190, 205, 170, 255), font=ImageFont.truetype(SERIF_B, int(26 * sc)))
        bill = bill.rotate(ang, expand=True, resample=Image.BICUBIC)
        if r.random() < 0.35: bill = bill.filter(ImageFilter.GaussianBlur(4))
        im.paste(bill, (int(x0 + 20 * math.sin(t + k)), int(y)), bill)
    return im

def chart_scene(t, seed):
    r = np.random.default_rng(seed); im = Image.new("RGB", (BW, BH), (205, 205, 200)); d = ImageDraw.Draw(im)
    p = np.cumsum(r.standard_normal(400)) ; p = (p - p.min()) / (p.max() - p.min())
    z = 1 + t * 0.25; off = t * 60
    for gy in range(0, BH, 64): d.line([(0, gy), (BW, gy)], fill=(180, 180, 175))
    for gx in range(0, BW, 90): d.line([(gx, 0), (gx, BH)], fill=(185, 185, 180))
    pts = [((i * 4 - off) * z, BH * 0.85 - p[i] * BH * 0.7 * z + (z - 1) * 120) for i in range(400)]
    d.line(pts, fill=(25, 25, 25), width=3)
    d.rectangle([BW * 0.25, BH * 0.25, BW * 0.55, BH * 0.7], fill=None, outline=(60, 60, 60), width=2)
    return im.filter(ImageFilter.GaussianBlur(0.8))

def coin_scene(t, seed):
    im = Image.new("RGB", (BW, BH), (6, 5, 3)); d = ImageDraw.Draw(im, "RGBA")
    for k in range(30):  # bokeh
        x = (k * 137 + t * 20) % BW; y = (k * 89) % BH; rr = 10 + k % 4 * 8
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 170, 60, 18))
    a = t * 2.2 + seed; sx = abs(math.cos(a)); R = 210
    coin = Image.new("RGBA", (2 * R + 20, 2 * R + 20)); cd = ImageDraw.Draw(coin)
    cd.ellipse([10, 10, 2 * R + 10, 2 * R + 10], fill=(200, 140, 30)); cd.ellipse([30, 30, 2 * R - 10, 2 * R - 10], fill=(240, 175, 50))
    cd.text((R + 10, R + 14), "₿", font=ImageFont.truetype(SANS_B, 260), fill=(255, 225, 140), anchor="mm")
    coin = coin.resize((max(8, int(coin.width * sx)), coin.height), Image.BICUBIC)
    im.paste(coin, (int(BW / 2 - coin.width / 2), int(BH / 2 - coin.height / 2)), coin)
    g = Image.new("RGBA", (BW, BH)); gd = ImageDraw.Draw(g)
    gx = (t * 500) % (BW + 400) - 200
    gd.polygon([(gx, 0), (gx + 60, 0), (gx - 140, BH), (gx - 200, BH)], fill=(255, 255, 220, 50))
    im.paste(g, (0, 0), g)
    return im

def city_scene(t, seed):
    r = random.Random(seed); im = Image.new("RGB", (BW, BH))
    a = np.linspace(0, 1, BH)[:, None, None] * np.ones((1, BW, 1))
    sky = (np.array([10, 12, 30]) * (1 - a) + np.array([60, 30, 50]) * a).astype(np.uint8)
    im = Image.fromarray(sky); d = ImageDraw.Draw(im)
    for layer, (spd, col, hmin, hmax) in enumerate([(15, (18, 18, 28), 180, 380), (35, (8, 8, 14), 250, 520)]):
        x = -((t * spd) % 120) - 100
        while x < BW + 100:
            bw = r.randint(60, 140); bh = r.randint(hmin, hmax)
            d.rectangle([x, BH - bh, x + bw, BH], fill=col)
            for wy in range(BH - bh + 15, BH - 10, 22):
                for wx in range(int(x) + 8, int(x + bw) - 8, 18):
                    if r.random() < 0.3:
                        on = 200 + int(55 * math.sin(t * 3 + wx * wy))
                        d.rectangle([wx, wy, wx + 7, wy + 10], fill=(on, int(on * 0.8), int(on * 0.45)))
            x += bw + r.randint(4, 20)
    return im

def streak_scene(t, seed):
    r = random.Random(seed); im = Image.new("RGB", (BW, BH), (3, 3, 5)); g = Image.new("RGB", (BW, BH)); d = ImageDraw.Draw(g)
    vx, vy = BW / 2, BH * 0.45
    for k in range(70):
        ang = r.uniform(-0.6, 0.6) + (math.pi if r.random() < .5 else 0); sp = r.uniform(0.4, 1.4)
        u = (r.random() + t * sp) % 1
        r0, r1 = 40 + u ** 2 * 900, 40 + (u + .08) ** 2 * 900
        col = (255, 40, 30) if math.cos(ang) > 0 else (255, 240, 220)
        d.line([(vx + math.cos(ang) * r0, vy + abs(math.sin(ang)) * r0 * 0.5 + u * 120),
                (vx + math.cos(ang) * r1, vy + abs(math.sin(ang)) * r1 * 0.5 + (u + .08) * 120)], fill=col, width=int(2 + u * 8))
    im = Image.blend(im, g.filter(ImageFilter.GaussianBlur(3)), 0.9); im = Image.composite(g, im, g.convert("L"))
    return im

def candle_scene(t, seed):
    r = np.random.default_rng(seed); im = Image.new("RGB", (BW, BH), (6, 8, 10)); d = ImageDraw.Draw(im, "RGBA")
    p = 0.0; cs = []
    for i in range(40):
        o = p; p += r.normal(0.6, 1.0); cs.append((o, p))
    vals = [v for c in cs for v in c]; lo, hi = min(vals), max(vals)
    show = int(10 + t / (BEAT * 2) * 30)
    for i, (o, c) in enumerate(cs[:show]):
        x = 60 + i * 24; yo = BH - 60 - (o - lo) / (hi - lo) * (BH - 120); yc = BH - 60 - (c - lo) / (hi - lo) * (BH - 120)
        col = (30, 230, 130) if c >= o else (255, 60, 80)
        d.line([(x, min(yo, yc) - 12), (x, max(yo, yc) + 12)], fill=col, width=2)
        d.rectangle([x - 8, min(yo, yc), x + 8, max(yo, yc) + 2], fill=col)
    return im

SERIF_I = "/usr/share/fonts/truetype/crosextra/Caladea-Italic.ttf"
SERIF_B = "/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf"
SANS_B = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
ORDER = [coin_scene, bills_scene, chart_scene, city_scene, candle_scene, streak_scene, bills_scene,
         coin_scene, chart_scene, streak_scene, city_scene, candle_scene, bills_scene, coin_scene]
CUT = BEAT * 2

def grade(im, t):
    a = np.asarray(im).astype(np.float32)
    lum = a.mean(-1, keepdims=True); a = a * 0.75 + lum * 0.25           # desaturate a bit
    a = (a - 128) * 1.12 + 118                                            # contrast, darker
    yy, xx = np.mgrid[0:BH, 0:BW]
    vig = 1 - 0.55 * (((xx - BW / 2) / (BW / 2)) ** 2 + ((yy - BH / 2) / (BH / 2)) ** 2) ** 1.2
    a *= np.clip(vig, 0.2, 1)[..., None]
    a += rng.normal(0, 9, (BH, BW, 1))                                    # film grain
    a *= 0.97 + 0.03 * math.sin(t * 40)                                   # flicker
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
VIG = None

f_txt = ImageFont.truetype(SERIF_I, 92)
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                       "-r", str(FPS), "-i", "-", "-i", os.path.join(TMP, "beat.wav"),
                       "-af", "loudnorm=I=-12:TP=-1", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p",
                       "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", "-shortest", "-movflags", "+faststart",
                       os.path.join(HERE, "tiktok_vibe.mp4")], stdin=subprocess.PIPE)
for n in range(int(TOTAL * FPS)):
    t = n / FPS; k = int(t / CUT); lt = t - k * CUT
    band = ORDER[k % len(ORDER)](lt + 0.3, k * 7 + 1)
    # slow push-in + beat punch
    z = 1.04 + lt * 0.03 + (0.03 * math.exp(-((t % BEAT) * 14)) if t > 4 * BEAT else 0)
    bw, bh = int(BW * z), int(BH * z)
    band = band.resize((bw, bh), Image.BILINEAR).crop(((bw - BW) // 2, (bh - BH) // 2, (bw - BW) // 2 + BW, (bh - BH) // 2 + BH))
    band = grade(band, t)
    if lt < 0.06 and k > 0:  # white flash on cut
        band = Image.blend(band, Image.new("RGB", (BW, BH), (255, 255, 255)), 0.35)
    frame = Image.new("RGB", (W, H), (0, 0, 0)); frame.paste(band, (0, BY))
    d = ImageDraw.Draw(frame, "RGBA")
    txt = "notre vibe"
    alpha = int(255 * min(1, t / 0.6))
    d.text((W / 2 + 3, BY + BH / 2 + 3), txt, font=f_txt, fill=(0, 0, 0, alpha // 2), anchor="mm")
    d.text((W / 2, BY + BH / 2), txt, font=f_txt, fill=(245, 240, 230, alpha), anchor="mm")
    ff.stdin.write(frame.tobytes())
ff.stdin.close(); ff.wait()
print("ok", round(TOTAL, 1))
