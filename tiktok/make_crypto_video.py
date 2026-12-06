"""TikTok vertical video: an AI voice talks about the crypto mindset of the rich,
over a live, moving crypto chart that reacts to what is being said."""
import math, os, random, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
TMP = os.path.join(HERE, "_build"); os.makedirs(TMP, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 44100
GOLD, WHITE = (247, 196, 54), (250, 250, 250)
GREEN, RED = (22, 219, 120), (255, 64, 86)
FB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FM = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
random.seed(7); np.random.seed(7)

# (on-screen text, spoken text, chart mood, emphasis word)
SCRIPT = [
    ("Pourquoi 90 % des gens perdent en crypto ?", "Pourquoi quatre-vingt-dix pour cent des gens perdent en crypto ?", "chop", "perdent"),
    ("Ils achètent quand tout le monde en parle…", "Ils achètent quand tout le monde en parle.", "pump", "achètent"),
    ("… et ils vendent dès qu'ils ont peur.", "Et ils vendent, dès qu'ils ont peur.", "crash", "peur"),
    ("Les riches font exactement l'inverse.", "Les riches, font exactement l'inverse.", "flat", "l'inverse"),
    ("Quand le marché chute, ils achètent petit à petit.", "Quand le marché chute, ils achètent, petit à petit.", "dip", "achètent"),
    ("Quand tout le monde s'excite, ils encaissent.", "Quand tout le monde s'excite, ils encaissent leurs bénéfices.", "top", "encaissent"),
    ("Ils ne misent jamais plus que ce qu'ils peuvent perdre.", "Ils ne misent jamais plus, que ce qu'ils peuvent perdre.", "chop", "jamais"),
    ("Ils pensent en années. Pas en jours.", "Ils pensent en années. Pas en jours.", "long", "années"),
    ("La patience, c'est ça le vrai secret.", "La patience, c'est ça, le vrai secret.", "rise", "patience"),
    ("Abonne-toi pour la partie 2 !", "Abonne-toi, pour la partie deux !", "rise", "Abonne-toi"),
]
GAP = 0.25

# ---------------- voice ----------------
def tts(text, path):
    subprocess.run(["espeak-ng", "-v", "mb-fr1", "-s", "155", "-p", "38", "-w", path, text], check=True)
    out = path.replace(".wav", "_44.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-ar", str(SR), "-ac", "1", out], check=True)
    with wave.open(out) as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768

segs, clips, t = [], [], 0.4
for i, row in enumerate(SCRIPT):
    a = tts(row[1], os.path.join(TMP, f"v{i}.wav"))
    segs.append((t, t + len(a) / SR)); clips.append((t, a))
    t += len(a) / SR + GAP
TOTAL = t + 0.8
N = int(TOTAL * SR)
voice = np.zeros(N, np.float32)
for s, a in clips:
    o = int(s * SR); voice[o:o + len(a)] += a
voice /= max(1e-6, np.abs(voice).max())

# ---------------- background music (synth beat, 120 bpm) ----------------
tt = np.arange(N) / SR
music = np.zeros(N, np.float32)
beat = 0.5
for k in range(int(TOTAL / beat)):
    o = int(k * beat * SR); L = int(0.25 * SR); x = np.arange(L) / SR
    kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-x * 30)) * x) * np.exp(-x * 14)
    music[o:o + L] += kick[:len(music[o:o + L])] * 0.9
    if k % 2 == 1:  # hi-hat on off-beats
        L2 = int(0.05 * SR); hh = np.random.randn(L2) * np.exp(-np.arange(L2) / SR * 80) * 0.15
        o2 = o; music[o2:o2 + L2] += hh[:len(music[o2:o2 + L2])]
chords = [(220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7), (164.8, 207.7, 246.9)]
for k in range(int(TOTAL / 2) + 1):
    o, L = int(k * 2 * SR), int(2 * SR); x = np.arange(L) / SR
    pad = sum(np.sin(2 * np.pi * f * x) + 0.3 * np.sin(4 * np.pi * f * x) for f in chords[k % 4])
    pad *= np.minimum(1, x * 4) * np.minimum(1, (2 - x) * 4) * 0.06
    music[o:o + L] += pad[:len(music[o:o + L])]
music /= np.abs(music).max()
# duck the music under the voice
env = np.convolve(np.abs(voice), np.ones(4410) / 4410, mode="same")
duck = 1 - 0.6 * np.clip(env * 8, 0, 1)
mix = voice * 0.95 + music * 0.22 * duck
mix /= np.abs(mix).max() * 1.05
stereo = np.stack([mix, mix], 1)
with wave.open(os.path.join(TMP, "mix.wav"), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((stereo * 32767).astype(np.int16).tobytes())

def level(ts):
    a = int(ts * SR); c = voice[a:a + SR // FPS]
    return float(min(1, np.sqrt((c ** 2).mean()) * 6)) if len(c) else 0

def seg_at(ts):
    for i, (s, e) in enumerate(segs):
        if ts < e + GAP: return i
    return len(segs) - 1

# ---------------- price path (reacts to the script) ----------------
DRIFT = {"chop": 0.0, "pump": 2.6, "crash": -4.2, "flat": 0.05, "dip": -1.2,
         "top": 2.2, "long": 1.0, "rise": 1.3}
VOL = {"chop": 1.4, "pump": 0.9, "crash": 1.6, "flat": 0.4, "dip": 0.9,
       "top": 1.2, "long": 0.5, "rise": 0.6}
CANDLE = 0.18  # seconds per candle
HIST = 60      # candles of history before the video starts
n_c = int(TOTAL / CANDLE) + HIST + 2
price, candles, markers = 64000.0, [], {}
for c in range(n_c):
    ts = (c - HIST) * CANDLE
    mood = SCRIPT[seg_at(max(0, ts))][2] if ts >= 0 else "rise"
    if mood == "dip" and ts >= 0:  # V-shape: down, then back up
        s, e = segs[4]; mood_d = -2.4 if ts < (s + e) / 2 else 2.0
    else:
        mood_d = DRIFT[mood]
    o = price
    price *= 1 + (mood_d * 0.004 + np.random.randn() * VOL[mood] * 0.004)
    hi = max(o, price) * (1 + abs(np.random.randn()) * 0.0025)
    lo = min(o, price) * (1 - abs(np.random.randn()) * 0.0025)
    candles.append((o, hi, lo, price))
# BUY markers on the dip, SELL on the top
def mark(seg, kind, count):
    s, e = segs[seg]
    idx = [int((s + (e - s) * (k + 0.5) / count) / CANDLE) + HIST for k in range(count)]
    for k in idx: markers[k] = kind
mark(4, "BUY", 3); mark(5, "SELL", 1)

# ---------------- static layers ----------------
bg = np.zeros((H, W, 3), np.float32)
y = np.linspace(0, 1, H)[:, None]
bg[..., 0] = 6 + 6 * y; bg[..., 1] = 8 + 8 * y; bg[..., 2] = 22 + 10 * (1 - y)
BG = Image.fromarray(bg.astype(np.uint8))
f_cap = ImageFont.truetype(FB, 78); f_tick = ImageFont.truetype(FB, 64)
f_s = ImageFont.truetype(FM, 34); f_xs = ImageFont.truetype(FM, 28)
f_m = ImageFont.truetype(FB, 34); f_coin = ImageFont.truetype(FB, 46)
coins = [dict(x=random.uniform(0, W), y=random.uniform(0, H), v=random.uniform(60, 160),
              r=random.uniform(18, 34), ph=random.uniform(0, 6)) for _ in range(14)]

def wrap(text, font, maxw):
    lines, cur = [], ""
    for wd in text.split():
        test = (cur + " " + wd).strip()
        if font.getlength(test) <= maxw: cur = test
        else: lines.append(cur); cur = wd
    return lines + [cur]

CH_TOP, CH_BOT = 330, 1150  # chart area
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                       "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", os.path.join(TMP, "mix.wav"),
                       "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                       "-af", "loudnorm=I=-13:TP=-1:LRA=9", "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", "-shortest",
                       "-movflags", "+faststart", os.path.join(HERE, "tiktok_crypto_riche.mp4")],
                      stdin=subprocess.PIPE)
lo_s = hi_s = None; sm = 0
for n in range(int(TOTAL * FPS)):
    ts = n / FPS; si = seg_at(ts); mood = SCRIPT[si][2]
    sm = sm * 0.55 + level(ts) * 0.45
    im = BG.copy(); dr = ImageDraw.Draw(im, "RGBA")

    # --- floating coins in the background ---
    for c in coins:
        yy = (c["y"] - c["v"] * ts) % (H + 100) - 50
        xx = c["x"] + 30 * math.sin(ts * 1.3 + c["ph"])
        a = 22 + int(12 * math.sin(ts * 2 + c["ph"]))
        dr.ellipse([xx - c["r"], yy - c["r"], xx + c["r"], yy + c["r"]], outline=GOLD + (a,), width=3)
        dr.text((xx, yy), "₿", font=ImageFont.truetype(FB, int(c["r"] * 1.2)), fill=GOLD + (a,), anchor="mm")

    # --- grid ---
    for gy in range(CH_TOP, CH_BOT + 1, 82):
        dr.line([(40, gy), (W - 40, gy)], fill=(255, 255, 255, 14), width=1)
    shift = ((ts / CANDLE) % 1)
    for gx in range(0, 14):
        x = W - 40 - (gx + shift) * 80
        dr.line([(x, CH_TOP), (x, CH_BOT)], fill=(255, 255, 255, 10), width=1)

    # --- candles: zoomed out for "long", otherwise ~44 visible ---
    cur = ts / CANDLE + HIST
    span = 44 + (int(min(1, (ts - segs[7][0]) / 1.2) * 60) if mood == "long" or si > 7 else 0)
    first = max(0, int(cur) - span)
    vis = candles[first:int(cur) + 1]
    lo_t = min(c[2] for c in vis); hi_t = max(c[1] for c in vis)
    pad = (hi_t - lo_t) * 0.12 + 1
    lo_s = lo_t - pad if lo_s is None else lo_s + (lo_t - pad - lo_s) * 0.15
    hi_s = hi_t + pad if hi_s is None else hi_s + (hi_t + pad - hi_s) * 0.15
    py = lambda p: CH_BOT - (p - lo_s) / (hi_s - lo_s) * (CH_BOT - CH_TOP)
    cw = (W - 120) / span
    pts = []
    for k, c in enumerate(vis):
        idx = first + k
        x = W - 70 - (cur - idx) * cw
        o, h_, l, cl = c
        if idx == int(cur):  # candle being formed: interpolate
            f = cur - int(cur); cl = o + (cl - o) * f; h_ = max(o, cl); l = min(o, cl)
        col = GREEN if cl >= o else RED
        dr.line([(x, py(h_)), (x, py(l))], fill=col + (200,), width=max(2, int(cw * 0.15)))
        y1, y2 = sorted([py(o), py(cl)])
        dr.rectangle([x - cw * 0.33, y1, x + cw * 0.33, max(y2, y1 + 3)], fill=col + (235,))
        pts.append((x, py(cl)))
        if idx in markers and idx <= int(cur):
            kind = markers[idx]
            mc = GREEN if kind == "BUY" else RED
            my = py(l) + 70 if kind == "BUY" else py(h_) - 70
            dr.polygon([(x, my - 30), (x - 18, my - 2), (x + 18, my - 2)] if kind == "BUY"
                       else [(x, my + 30), (x - 18, my + 2), (x + 18, my + 2)], fill=mc)
            dr.rounded_rectangle([x - 52, my + (4 if kind == "BUY" else -46), x + 52, my + (46 if kind == "BUY" else -4)], 10, fill=mc)
            dr.text((x, my + (25 if kind == "BUY" else -25)), kind, font=f_m, fill=(10, 10, 10), anchor="mm")
    # glowing trend line
    if len(pts) > 1:
        glow = Image.new("RGBA", (W, H)); gd = ImageDraw.Draw(glow)
        gd.line(pts, fill=GOLD + (160,), width=12, joint="curve")
        im.paste(glow.filter(ImageFilter.GaussianBlur(9)), (0, 0), glow.filter(ImageFilter.GaussianBlur(9)))
        dr = ImageDraw.Draw(im, "RGBA")
        dr.line(pts, fill=GOLD + (255,), width=4, joint="curve")
        lx, ly = pts[-1]
        pr = 10 + 6 * abs(math.sin(ts * 6))
        dr.ellipse([lx - pr, ly - pr, lx + pr, ly + pr], fill=GOLD)
        # current price tag
        dr.line([(40, ly), (W - 40, ly)], fill=GOLD + (60,), width=2)

    # --- ticker header ---
    p_now = candles[int(cur)][0] + (candles[int(cur)][3] - candles[int(cur)][0]) * (cur - int(cur))
    p_ref = candles[max(0, int(cur) - 30)][3]
    chg = (p_now / p_ref - 1) * 100
    ccol = GREEN if chg >= 0 else RED
    dr.rounded_rectangle([40, 120, W - 40, 290], 28, fill=(255, 255, 255, 16), outline=(255, 255, 255, 40), width=2)
    dr.ellipse([70, 150, 180, 260], fill=GOLD)
    dr.text((125, 205), "₿", font=f_tick, fill=(20, 14, 0), anchor="mm")
    dr.text((205, 170), "BTC / USD", font=f_s, fill=(190, 195, 210), anchor="lm")
    dr.text((205, 235), f"${p_now:,.0f}".replace(",", " "), font=f_tick, fill=WHITE, anchor="lm")
    dr.rounded_rectangle([W - 280, 172, W - 70, 238], 18, fill=ccol + (50,))
    dr.text((W - 175, 205), f"{'▲' if chg >= 0 else '▼'} {abs(chg):.1f} %", font=f_m, fill=ccol, anchor="mm")

    # --- red flash on the crash ---
    if mood == "crash":
        s, e = segs[2]; k = max(0, 1 - (ts - s) / 0.6)
        dr.rectangle([0, 0, W, H], fill=(255, 0, 40, int(70 * k + 18 * abs(math.sin(ts * 9)))))

    # --- AI speaker (bottom) ---
    cx, cy = W / 2, 1650
    for r_i in range(3, 0, -1):
        r = 70 + r_i * 26 + sm * 40 * r_i / 2
        dr.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD + (60 + 40 * (3 - r_i),), width=4)
    dr.ellipse([cx - 72, cy - 72, cx + 72, cy + 72], fill=(18, 14, 4), outline=GOLD, width=5)
    for b in range(5):
        hh = 14 + sm * 80 * (0.5 + 0.5 * math.sin(ts * 15 + b * 1.9)) * (1 - abs(b - 2) / 4)
        x = cx - 48 + b * 24
        dr.rounded_rectangle([x - 7, cy - hh / 2, x + 7, cy + hh / 2], 7, fill=GOLD)
    dr.text((cx, cy + 130), "IA • MINDSET CRYPTO", font=f_s, fill=(200, 200, 215), anchor="mm")

    # --- caption with pop-in words ---
    s, e = segs[si]
    words = SCRIPT[si][0].split()
    prog = (ts - s) / max(0.01, e - s)
    shown = max(1, min(len(words), int(prog * len(words)) + 1)) if ts >= s - 0.05 else 0
    lines = wrap(SCRIPT[si][0], f_cap, W - 120)
    y0 = 1330 - (len(lines) - 1) * 48
    box_h = len(lines) * 96 + 40
    dr.rounded_rectangle([30, y0 - 70, W - 30, y0 - 70 + box_h], 30, fill=(0, 0, 0, 150))
    idx = 0
    for li, line in enumerate(lines):
        x = W / 2 - f_cap.getlength(line) / 2
        for wd in line.split():
            if idx < shown:
                emph = SCRIPT[si][3].lower() in wd.lower()
                col = (GOLD if emph else WHITE)
                if idx == shown - 1 and ts < e:
                    col = GREEN if not emph else GOLD
                dr.text((x + 4, y0 + li * 96 + 4), wd, font=f_cap, fill=(0, 0, 0, 200), anchor="ls")
                dr.text((x, y0 + li * 96), wd, font=f_cap, fill=col, anchor="ls")
            x += f_cap.getlength(wd + " "); idx += 1

    dr.text((W / 2, H - 50), "Ceci n'est pas un conseil financier", font=f_xs, fill=(150, 150, 165), anchor="mm")
    dr.rectangle([0, H - 12, W * ts / TOTAL, H], fill=GOLD)

    # punchy zoom on the hook and on the beat
    z = 1 + 0.035 * max(0, 1 - ts / 0.5) + 0.008 * math.exp(-((ts % 0.5) * 12))
    if z > 1.001:
        zw, zh = int(W * z), int(H * z)
        im = im.resize((zw, zh), Image.BILINEAR).crop(((zw - W) // 2, (zh - H) // 2, (zw - W) // 2 + W, (zh - H) // 2 + H))
    ff.stdin.write(im.convert("RGB").tobytes())
ff.stdin.close(); ff.wait()
print("ok", round(TOTAL, 1), "s")
