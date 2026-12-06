"""Talking-fruits drama TikTok: cartoon fruits drawn in code, one voice per character (Kyutai TTS),
mouths animated by each line's audio, eyes looking at the speaker, mood eyebrows, speaker bounce,
subtitles with the speaker's name, story props (banana turning ripe, blender, human hand).
Lines: _build/fruits/lines.tsv + _build/fruits/lNN.wav. Output: tiktok_fruits_drame.mp4"""
import math, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "_build", "fruits")
W, H, FPS, SR = 1080, 1920, 30, 44100
FB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"; FX = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
F = lambda p, s: ImageFont.truetype(p, s)
LINES = [l.rstrip("\n").split("\t") for l in open(os.path.join(D, "lines.tsv"), encoding="utf-8")]
NAMES = {"fraise": ("FRAISE", (255, 80, 90)), "banane": ("BANANE", (255, 215, 60)), "kiwi": ("KIWI", (150, 200, 80)),
         "pomme": ("POMME", (255, 120, 90)), "humain": ("L'HUMAIN", (200, 200, 210))}
PITCH = {"fraise": 1.08, "banane": 1.06, "kiwi": 0.97, "pomme": 1.0, "humain": 0.96}  # light cartoon pitch
MOOD = {0: {"fraise": "angry"}, 1: {"banane": "panic"}, 2: {"kiwi": "smug"}, 3: {"fraise": "angry"}, 4: {"banane": "panic"},
        5: {"pomme": "calm"}, 6: {"fraise": "shock"}, 7: {"pomme": "calm"}, 8: {"banane": "panic", "fraise": "shock", "kiwi": "shock"},
        9: {"kiwi": "smug"}, 10: {"kiwi": "shock"}, 11: {"kiwi": "panic"}}

# ---------------- audio ----------------
def load(path, pitch):
    q = path.replace(".wav", "_44.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-af",
                    f"asetrate=24000*{pitch},aresample={SR},atempo={1 / pitch:.4f},highpass=f=80,"
                    "acompressor=threshold=-18dB:ratio=3:makeup=3", "-ar", str(SR), "-ac", "1", q], check=True)
    with wave.open(q) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    idx = np.where(np.abs(a) > 0.01)[0]
    return a[max(0, idx[0] - 800): idx[-1] + 2000] if len(idx) else a

segs, clips, t = [], [], 0.6
for i, who, txt in LINES:
    a = load(os.path.join(D, f"l{int(i):02d}.wav"), PITCH[who])
    segs.append((t, t + len(a) / SR, who, txt)); clips.append((t, a))
    t += len(a) / SR + (0.55 if int(i) in (4, 6, 9) else 0.3)
END_CARD = 2.2
TOTAL = t + END_CARD
N = int(TOTAL * SR); voice = np.zeros(N, np.float32)
for s, a in clips: voice[int(s * SR):int(s * SR) + len(a)] += a
mix = voice / max(1e-6, np.abs(voice).max()) * 0.9

def add(at, sig, g):
    o = int(at * SR); seg = mix[o:o + len(sig)]; seg += sig[:len(seg)] * g
x = np.arange(int(1.6 * SR)) / SR
add(segs[7][0] - 0.1, (np.sin(2 * np.pi * 55 * x) + 0.6 * np.sin(2 * np.pi * 65.4 * x)) * np.exp(-x * 1.5), 0.35)   # dramatic sting
blend = np.random.default_rng(1).standard_normal(int(2.2 * SR)) * 0.5
blend = np.convolve(blend, np.ones(30) / 30, "same") * (0.5 + 0.5 * np.sin(np.arange(len(blend)) / SR * 2 * np.pi * 40))
add(segs[8][0], blend * np.minimum(1, np.arange(len(blend)) / SR * 4) * np.exp(-np.arange(len(blend)) / SR * 0.8), 0.25)  # blender
mix /= np.abs(mix).max() * 1.05
with wave.open(os.path.join(D, "mix.wav"), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.stack([mix, mix], 1) * 32767).astype(np.int16).tobytes())

def level(ts):
    a = int(ts * SR); c = voice[a:a + SR // FPS]
    return float(min(1, np.sqrt((c ** 2).mean()) * 7)) if len(c) else 0.0

def seg_at(ts):
    for k in range(len(segs) - 1):
        if ts < segs[k + 1][0] - 0.05: return k
    return len(segs) - 1

# ---------------- background: kitchen ----------------
bg = Image.new("RGB", (W, H)); d = ImageDraw.Draw(bg)
for yy in range(H):
    k = yy / H; d.line([(0, yy), (W, yy)], fill=(int(250 - 40 * k), int(236 - 50 * k), int(214 - 70 * k)))
for yy in range(0, 1250, 90):                                  # wall tiles
    for xx in range(0 if (yy // 90) % 2 else 45, W, 90):
        d.rounded_rectangle([xx + 4, yy + 4, xx + 86, yy + 86], 8, fill=(244, 238, 228), outline=(225, 215, 200), width=2)
d.rectangle([0, 1250, W, H], fill=(150, 105, 70))              # wooden counter
for yy in range(1270, H, 46): d.line([(0, yy), (W, yy + 8)], fill=(135, 92, 60), width=3)
d.rectangle([0, 1238, W, 1262], fill=(120, 80, 50))
d.rounded_rectangle([700, 180, 1040, 640], 20, fill=(200, 225, 240), outline=(170, 150, 130), width=10)  # window
d.line([(870, 180), (870, 640)], fill=(170, 150, 130), width=8); d.line([(700, 410), (1040, 410)], fill=(170, 150, 130), width=8)
BG = bg.filter(ImageFilter.GaussianBlur(3))

# ---------------- characters ----------------
def face(dr, cx, cy, s, mood, talk, look, blink):
    ex = 0.32 * s; ey = cy - 0.08 * s; er = 0.16 * s
    for sx in (-1, 1):
        x0 = cx + sx * ex
        dr.ellipse([x0 - er, ey - er * (0.15 if blink else 1.15), x0 + er, ey + er * (0.15 if blink else 1.15)], fill="white", outline=(40, 30, 30), width=max(2, int(s * 0.02)))
        if not blink:
            pr = er * 0.5; px = x0 + look * er * 0.45
            dr.ellipse([px - pr, ey - pr, px + pr, ey + pr], fill=(30, 25, 25))
            dr.ellipse([px - pr * 0.35 + pr * 0.3, ey - pr * 0.6, px + pr * 0.35 + pr * 0.3, ey - pr * 0.0], fill="white")
        # eyebrows by mood
        bw = er * 1.1; by = ey - er * 1.5
        tilt = {"angry": 0.45, "smug": -0.15, "panic": -0.45, "shock": -0.2, "calm": 0.0}.get(mood, 0.0) * er
        dr.line([(x0 - bw, by - sx * tilt), (x0 + bw, by + sx * tilt)], fill=(40, 25, 20), width=max(4, int(s * 0.05)))
    my = cy + 0.28 * s; mw = 0.22 * s
    if mood == "smug" and talk < 0.15:
        dr.arc([cx - mw, my - mw * 0.6, cx + mw, my + mw * 0.6], 10, 170, fill=(60, 20, 20), width=max(4, int(s * 0.04)))
    else:
        mh = 0.03 * s + talk * 0.22 * s + (0.12 * s if mood in ("shock", "panic") else 0)
        dr.ellipse([cx - mw * (0.7 + 0.3 * talk), my - mh / 2, cx + mw * (0.7 + 0.3 * talk), my + mh / 2], fill=(110, 25, 35), outline=(60, 15, 20), width=3)
        if mh > 0.1 * s: dr.ellipse([cx - mw * 0.4, my + mh * 0.05, cx + mw * 0.4, my + mh / 2 - 2], fill=(230, 90, 100))

def draw_fruit(kind, s, mood, talk, look, blink, ripe=0.0):
    im = Image.new("RGBA", (int(s * 2.2), int(s * 2.6))); dr = ImageDraw.Draw(im); cx, cy = s * 1.1, s * 1.4
    if kind == "fraise":
        dr.polygon([(cx - s * 0.85, cy - s * 0.55), (cx + s * 0.85, cy - s * 0.55), (cx + s * 0.6, cy + s * 0.5), (cx, cy + s * 1.05), (cx - s * 0.6, cy + s * 0.5)], fill=(225, 35, 55))
        dr.ellipse([cx - s * 0.9, cy - s * 0.95, cx + s * 0.9, cy + s * 0.55], fill=(225, 35, 55))
        for k in range(18):
            a = k * 2.4; r = 0.35 + (k % 5) / 5 * 0.45
            px, py = cx + math.cos(a) * s * r * 0.8, cy + s * 0.25 + abs(math.sin(a)) * s * r * 0.6
            dr.ellipse([px - s * 0.03, py - s * 0.05, px + s * 0.03, py + s * 0.05], fill=(255, 220, 90))
        for a in range(-60, 61, 30):
            dr.polygon([(cx, cy - s * 0.85), (cx + math.sin(math.radians(a)) * s * 0.6, cy - s * 0.95 - math.cos(math.radians(a)) * s * 0.25), (cx + math.sin(math.radians(a + 15)) * s * 0.3, cy - s * 0.8)], fill=(60, 160, 60))
        face(dr, cx, cy - s * 0.1, s, mood, talk, look, blink)
    elif kind == "banane":   # proper crescent banana, face in the belly
        col = tuple(int(c * (1 - ripe) + r * ripe) for c, r in zip((255, 220, 60), (205, 150, 45)))
        ocx, ocy = cx, cy - s * 1.25
        outer = [(ocx + math.cos(math.radians(a)) * s * 1.75, ocy + math.sin(math.radians(a)) * s * 1.75) for a in range(30, 151, 4)]
        inner = [(ocx + math.cos(math.radians(a)) * s * 1.15, ocy + s * 0.12 + math.sin(math.radians(a)) * s * 1.05) for a in range(150, 29, -4)]
        dr.polygon(outer + inner, fill=col, outline=(150, 105, 25))
        dr.line(outer[3:-3], fill=tuple(max(0, c - 40) for c in col), width=max(3, int(s * 0.03)))
        for tip in (outer[0], outer[-1]):
            dr.ellipse([tip[0] - s * 0.09, tip[1] - s * 0.09, tip[0] + s * 0.09, tip[1] + s * 0.09], fill=(90, 65, 25))
        dr.rectangle([outer[-1][0] - s * 0.06, outer[-1][1] - s * 0.3, outer[-1][0] + s * 0.06, outer[-1][1]], fill=(110, 80, 30))
        for k in range(int(ripe * 16)):
            a = 40 + k * 7; r = 1.45
            px, py = ocx + math.cos(math.radians(a)) * s * r, ocy + math.sin(math.radians(a)) * s * r
            dr.ellipse([px - s * 0.05, py - s * 0.04, px + s * 0.05, py + s * 0.04], fill=(95, 65, 25))
        face(dr, cx, ocy + s * 1.42, s * 0.75, mood, talk, look, blink)
    elif kind == "kiwi":
        dr.ellipse([cx - s * 0.85, cy - s * 0.95, cx + s * 0.85, cy + s * 0.85], fill=(140, 95, 55), outline=(100, 65, 35), width=6)
        for k in range(60):
            a = k * 0.7; r = 0.3 + (k % 5) * 0.12
            px, py = cx + math.cos(a) * s * r * 0.8, cy + math.sin(a) * s * r * 0.85
            dr.line([(px, py), (px + 4, py + 6)], fill=(110, 75, 40), width=2)
        face(dr, cx, cy - s * 0.05, s, mood, talk, look, blink)
    elif kind == "pomme":
        dr.ellipse([cx - s * 0.95, cy - s * 0.8, cx + s * 0.05, cy + s * 0.9], fill=(200, 30, 40))
        dr.ellipse([cx - s * 0.05, cy - s * 0.8, cx + s * 0.95, cy + s * 0.9], fill=(200, 30, 40))
        dr.ellipse([cx - s * 0.6, cy - s * 0.6, cx - s * 0.3, cy - s * 0.3], fill=(240, 110, 110))
        dr.line([(cx, cy - s * 0.75), (cx + s * 0.1, cy - s * 1.1)], fill=(100, 60, 30), width=int(s * 0.08))
        dr.ellipse([cx + s * 0.1, cy - s * 1.15, cx + s * 0.5, cy - s * 0.95], fill=(70, 170, 70))
        face(dr, cx, cy, s, mood, talk, look, blink)
        for sx in (-1, 1):   # glasses: the wise one
            x0 = cx + sx * 0.32 * s
            dr.ellipse([x0 - s * 0.22, cy - s * 0.3, x0 + s * 0.22, cy + s * 0.14], outline=(40, 30, 30), width=int(s * 0.035))
        dr.line([(cx - s * 0.1, cy - s * 0.1), (cx + s * 0.1, cy - s * 0.1)], fill=(40, 30, 30), width=int(s * 0.035))
    return im

def blender(t_rel):
    im = Image.new("RGBA", (360, 640)); dr = ImageDraw.Draw(im)
    shake = int(6 * math.sin(t_rel * 60))
    dr.polygon([(60 + shake, 60), (300 + shake, 60), (270 + shake, 430), (90 + shake, 430)], fill=(200, 230, 245, 170), outline=(120, 150, 170), width=6)
    dr.rounded_rectangle([40 + shake, 30, 320 + shake, 70], 12, fill=(60, 60, 70))
    dr.rounded_rectangle([50 + shake, 430, 310 + shake, 620], 24, fill=(70, 70, 80))
    dr.ellipse([150 + shake, 490, 210 + shake, 550], fill=(220, 50, 50))
    for k in range(3):
        a = t_rel * 25 + k * 2.1
        dr.line([(180 + shake, 380), (180 + shake + math.cos(a) * 70, 380 + math.sin(a) * 15)], fill=(150, 150, 160), width=8)
    return im

# positions on the counter
POS = {"fraise": 190, "banane": 540, "kiwi": 890, "pomme": 540}
BASE_S = {"fraise": 175, "banane": 200, "kiwi": 165, "pomme": 160}
POS4 = {"fraise": 150, "banane": 405, "pomme": 670, "kiwi": 930}
f_sub = F(FB, 62); f_name = F(FX, 44); f_end = F(FB, 120)

def wrap(text, font, maxw):
    lines, cur = [], ""
    for wd in text.split():
        tst = (cur + " " + wd).strip()
        if font.getlength(tst) <= maxw: cur = tst
        else: lines.append(cur); cur = wd
    return lines + [cur]

out = os.path.join(HERE, "tiktok_fruits_drame.mp4")
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                       "-i", "-", "-i", os.path.join(D, "mix.wav"), "-af", "loudnorm=I=-13:TP=-1", "-c:v", "libx264", "-crf", "19",
                       "-maxrate", "10M", "-bufsize", "16M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
                       "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for n in range(int(TOTAL * FPS)):
    ts = n / FPS; k = seg_at(ts); s0, e0, who, txt = segs[k]
    speaking = s0 - 0.02 <= ts <= e0
    lv = level(ts) if speaking else 0.0
    im = BG.copy()
    # who is on screen: pomme drops in at line 5; human hand at line 10+
    cast = ["fraise", "banane", "kiwi"]
    if k >= 5 and k < 8: cast = ["fraise", "banane", "kiwi", "pomme"]
    if k >= 8: cast = ["kiwi"] if k >= 9 else ["fraise", "banane", "kiwi", "pomme"]
    ripe = 0.0 if k < 3 else min(1.0, (ts - segs[3][0]) / 2.5)
    shake_all = 8 * math.sin(ts * 45) if k == 8 else 0
    if k == 7 or k == 8:      # blender appears (behind the fruits)
        bl = blender(ts).resize((270, 480)); u = min(1, (ts - segs[7][0]) / 0.5)
        im.paste(bl, (int(W - 330 + (1 - u) * 400), 1250 - 470 - 330), bl)
    for c in cast:
        mood = MOOD.get(k, {}).get(c, "calm" if c == "pomme" else "neutral")
        sz = BASE_S[c]; xx = POS[c]
        if "pomme" in cast: xx = POS4[c]; sz = int(sz * 0.78)
        if c == "pomme" and k == 5:   # drops from the top
            u = min(1, (ts - segs[5][0] + 0.4) / 0.5); yoff = -900 * (1 - u) ** 2
        else:
            yoff = 0
        if k == 8 and c != "kiwi":   # everybody runs away to the left
            run = min(1, max(0, (ts - segs[8][0]) / 1.2)); xx -= run * 900
        if k >= 9 and c == "kiwi": xx = 540; sz = 240
        talk = lv if c == who and speaking else 0.0
        bounce = -abs(math.sin(ts * 9)) * 18 * talk if talk else math.sin(ts * 2 + xx) * 4
        look = (POS.get(who, 540) - xx) / 400 if c != who else 0
        blink = ((ts + xx * 0.01) % 3.3) < 0.1
        fr = draw_fruit(c, sz * (1.06 if c == who and speaking else 1.0), mood, talk, max(-1, min(1, look)), blink, ripe if c == "banane" else 0)
        im.paste(fr, (int(xx - fr.width / 2 + shake_all), int(1250 - fr.height + 40 + bounce + yoff)), fr)
    if k >= 10:               # the human hand reaches for Kiwi
        u = min(1, max(0, (ts - segs[10][0]) / 1.5))
        dr = ImageDraw.Draw(im); hx, hy = 540, int(-300 + u * 900)
        dr.rounded_rectangle([hx - 90, hy - 600, hx + 90, hy], 70, fill=(235, 190, 150), outline=(190, 140, 110), width=6)
        for f_ in range(4): dr.rounded_rectangle([hx - 95 + f_ * 50, hy - 40, hx - 55 + f_ * 50, hy + 90], 20, fill=(235, 190, 150), outline=(190, 140, 110), width=4)
    dr = ImageDraw.Draw(im, "RGBA")
    # subtitle box
    if speaking or ts < e0 + 0.3:
        name, col = NAMES[who]
        lines = wrap(txt, f_sub, W - 160)
        top = 1380; hgt = 90 + 76 * len(lines)
        dr.rounded_rectangle([50, top, W - 50, top + hgt], 34, fill=(255, 255, 255, 235), outline=col + (255,), width=8)
        dr.rounded_rectangle([90, top - 36, 90 + f_name.getlength(name) + 50, top + 30], 24, fill=col + (255,))
        dr.text((115, top - 3), name, font=f_name, fill=(30, 25, 25), anchor="lm")
        for li, line in enumerate(lines):
            dr.text((W / 2, top + 80 + li * 76), line, font=f_sub, fill=(30, 25, 25), anchor="mm")
    # title
    dr.rounded_rectangle([W / 2 - 330, 90, W / 2 + 330, 190], 40, fill=(30, 25, 25, 220))
    dr.text((W / 2, 140), "DRAME DANS LA CUISINE", font=F(FB, 46), fill=(255, 215, 60), anchor="mm")
    if ts > TOTAL - END_CARD + 0.2:   # end card
        dr.rectangle([0, 0, W, H], fill=(0, 0, 0, 170))
        dr.text((W / 2, 800), "PARTIE 2 ?", font=f_end, fill=(255, 215, 60), anchor="mm")
        dr.text((W / 2, 950), "Abonne-toi", font=F(FB, 80), fill="white", anchor="mm")
    ff.stdin.write(im.convert("RGB").tobytes())
ff.stdin.close(); ff.wait()
print("done", round(TOTAL, 1), "s")
