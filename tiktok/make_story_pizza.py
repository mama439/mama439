"""Story-style TikTok: true story of the 10,000 BTC pizzas, narrated by an AI voice,
with animated counters, little characters, a forum post card and punchy captions."""
import json, math, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
TMP = os.path.join(HERE, "_build", "pizza"); os.makedirs(TMP, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 44100
OR, OR2, WHITE, GREY = (255, 122, 26), (255, 170, 60), (250, 246, 240), (150, 135, 120)
BTC = (247, 147, 26)
IB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
IBL = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
MONO = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf"
MONOB = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-ExtraBold.ttf"
F = lambda p, s: ImageFont.truetype(p, s)

# text, spoken, top title, panel, orange words
SCRIPT = [
    ("En 2010, un homme a payé deux pizzas…", "En deux mille dix, un homme a payé deux pizzas.",
     "10 000 ₿ → 2 pizzas", ("count", "PAYÉ POUR DEUX PIZZAS", 0, 10000, " ₿"), ["2010,", "pizzas…"]),
    ("avec 10 000 bitcoins.", "Avec dix mille bitcoins.",
     "10 000 ₿ → 2 pizzas", ("count", "PAYÉ POUR DEUX PIZZAS", 10000, 10000, " ₿"), ["10 000", "bitcoins."]),
    ("Il s'appelle Laszlo. Il est programmeur.", "Il s'appelle Laszlo. Il est programmeur.",
     "Le programmeur", ("none",), ["Laszlo.", "programmeur."]),
    ("Il poste sur un forum : qui m'envoie deux pizzas contre des bitcoins ?",
     "Il poste sur un forum : qui m'envoie deux pizzas, contre des bitcoins ?",
     "Le message", ("post",), ["forum", "pizzas", "bitcoins"]),
    ("Quatre jours plus tard, quelqu'un accepte.", "Quatre jours plus tard, quelqu'un accepte.",
     "L'échange", ("trade",), ["accepte."]),
    ("À l'époque, ça valait environ 41 dollars.", "À l'époque, ça valait environ quarante et un dollars.",
     "Valeur en 2010", ("count", "VALEUR EN 2010", 0, 41, " $"), ["41", "dollars."]),
    ("Aujourd'hui ? Des centaines de millions de dollars.", "Aujourd'hui ? Des centaines de millions de dollars.",
     "41 $ → une fortune", ("count", "VALEUR AUJOURD'HUI", 41, 400000000, " $+"), ["centaines", "millions"]),
    ("Chaque 22 mai, c'est devenu le Bitcoin Pizza Day.", "Chaque vingt-deux mai, c'est devenu le Bitcoin Pizza Day.",
     "22 mai", ("day",), ["22", "Pizza", "Day."]),
    ("La leçon : ce que tu dépenses aujourd'hui peut valoir une fortune demain.",
     "La leçon : ce que tu dépenses aujourd'hui, peut valoir une fortune demain.",
     "La leçon", ("none",), ["leçon", "fortune", "demain."]),
    ("Abonne-toi pour la prochaine histoire.", "Abonne-toi, pour la prochaine histoire.",
     "Partie 2 ?", ("none",), ["Abonne-toi"]),
]
GAP = 0.3

# ---------------- audio ----------------
def tts(text, i):
    p = os.path.join(TMP, f"v{i}.wav"); q = os.path.join(TMP, f"v{i}_44.wav")
    # natural French voice (Piper). VOICE="model[:speaker]" picks another one.
    voice_spec = os.environ.get("VOICE", "chatterbox")
    name, _, spk = voice_spec.partition(":")
    cmd = ["python3", "-m", "piper", "-m", os.path.join(HERE, "_build", "piper", name + ".onnx"), "-f", p,
           "--length-scale", os.environ.get("VOICE_SPEED", "1.04"), "--sentence-silence", "0.2"]
    if spk: cmd += ["-s", spk]
    pre = os.path.join(HERE, "_build", "cb", "pizza", f"c{i}.wav")  # fluid male voice from tts_chatterbox.py
    if name == "chatterbox":
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", pre, "-af",
                        "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                        "silenceremove=start_periods=1:start_threshold=-45dB,areverse", p], check=True)
    else:
        subprocess.run(cmd, input=text.encode(), check=True, stderr=subprocess.DEVNULL)
    # "narrator" polish: warm low-mids, soften harsh highs, gentle compression, tiny room reverb
    polish = ("highpass=f=75,equalizer=f=180:t=q:w=1:g=2.5,equalizer=f=3000:t=q:w=1.5:g=1.5,"
              "equalizer=f=7000:t=q:w=2:g=-4,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3"
              + ("" if name == "chatterbox" else ",aecho=0.8:0.5:35|60:0.18|0.10"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", p, "-af", polish, "-ar", str(SR), "-ac", "1", q], check=True)
    with wave.open(q) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768

NDIR = os.path.join(HERE, "_build", os.environ.get("NARR_DIR", "cb")); TEMPO = float(os.environ.get("TEMPO", "1.0"))
NARR = os.path.join(NDIR, "narration.json")  # from make_pizza_voice.py (fluid flowing voice)
if os.path.exists(NARR) and os.environ.get("VOICE", "chatterbox") == "chatterbox":
    meta = json.load(open(NARR))
    raw = os.path.join(TMP, "narr_44.wav")
    polish = ("highpass=f=70,equalizer=f=160:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1.5:g=2,equalizer=f=7500:t=q:w=2:g=-3,"
              "acompressor=threshold=-20dB:ratio=3:attack=6:release=120:makeup=3" + (f",atempo={TEMPO}" if TEMPO != 1 else ""))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(NDIR, "narration.wav"),
                    "-af", polish, "-ar", str(SR), "-ac", "1", raw], check=True)
    with wave.open(raw) as w:
        voice = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    segs = [(a / TEMPO, b / TEMPO) for a, b in meta["lines"]]
    GAP = 0.0
    TOTAL = len(voice) / SR + 0.4
    N = int(TOTAL * SR); voice = np.concatenate([voice, np.zeros(N - len(voice), np.float32)])
else:
    segs, clips, t = [], [], 0.5
    for i, r in enumerate(SCRIPT):
        a = tts(r[1], i); segs.append((t, t + len(a) / SR)); clips.append((t, a)); t += len(a) / SR + GAP
    TOTAL = t + 0.8
    N = int(TOTAL * SR)
    voice = np.zeros(N, np.float32)
    for s, a in clips: voice[int(s * SR):int(s * SR) + len(a)] += a
voice /= np.abs(voice).max()

# soft lo-fi bed: muted keys + gentle kick
music = np.zeros(N, np.float32); bpm = 84; bt = 60 / bpm
prog = [(130.8, 164.8, 196.0, 246.9), (110.0, 130.8, 164.8, 196.0), (87.3, 110.0, 130.8, 164.8), (98.0, 123.5, 146.8, 174.6)]
for k in range(int(TOTAL / (bt * 4)) + 1):
    o = int(k * bt * 4 * SR); L = int(bt * 4 * SR); x = np.arange(L) / SR
    ch = sum(np.sin(2 * np.pi * f * x) * np.exp(-x * 0.9) for f in prog[k % 4])
    seg = music[o:o + L]; seg += (ch * 0.07)[:len(seg)]
for k in range(int(TOTAL / bt)):
    o = int(k * bt * SR); L = int(0.3 * SR); x = np.arange(L) / SR
    kick = np.sin(2 * np.pi * (45 + 70 * np.exp(-x * 25)) * x) * np.exp(-x * 10) * (0.5 if k % 2 == 0 else 0.0)
    seg = music[o:o + L]; seg += kick[:len(seg)]
    hh = np.random.randn(int(0.04 * SR)) * np.exp(-np.arange(int(0.04 * SR)) / SR * 90) * 0.05
    o2 = int((k + 0.5) * bt * SR); seg = music[o2:o2 + len(hh)]; seg += hh[:len(seg)]
music /= np.abs(music).max()
env = np.convolve(np.abs(voice), np.ones(4410) / 4410, "same")
mix = voice + music * 0.2 * (1 - 0.6 * np.clip(env * 8, 0, 1))
# little "ding" sounds on key moments
def ding(at, f=1318.5, g=0.25):
    o = int(at * SR); L = int(0.5 * SR); x = np.arange(L) / SR
    d = (np.sin(2 * np.pi * f * x) + 0.5 * np.sin(2 * np.pi * f * 1.5 * x)) * np.exp(-x * 7) * g
    seg = mix[o:o + L]; seg += d[:len(seg)]
for i in (0, 4, 6, 7): ding(segs[i][0] + 0.1)
mix /= np.abs(mix).max() * 1.05
with wave.open(os.path.join(TMP, "mix.wav"), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.stack([mix, mix], 1) * 32767).astype(np.int16).tobytes())

def level(ts):
    a = int(ts * SR); c = voice[a:a + SR // FPS]
    return float(min(1, np.sqrt((c ** 2).mean()) * 6)) if len(c) else 0.0

def seg_at(ts):  # a line stays on screen until the next one starts
    for i in range(len(segs) - 1):
        if ts < segs[i + 1][0] - 0.05: return i
    return len(segs) - 1

ease = lambda x: 1 - (1 - max(0, min(1, x))) ** 3
def pop(x):  # 0 -> overshoot -> 1
    x = max(0, min(1, x)); return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2

# ---------------- background ----------------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
d = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - 1050) / H) ** 2)
glow = np.clip(1 - d * 1.9, 0, 1) ** 2
bg = np.stack([14 + 70 * glow, 9 + 30 * glow, 6 + 8 * glow], -1)
BG = Image.fromarray(bg.astype(np.uint8))

# ---------------- characters (drawn at 2x then downscaled) ----------------
def person(kind, t, talk=0.0, s=1.0):
    S = 2; im = Image.new("RGBA", (260 * S, 360 * S)); d = ImageDraw.Draw(im)
    sk = (240, 196, 160); cx = 130 * S
    bob = math.sin(t * 3) * 3 * S
    if kind == "laszlo":  # hoodie + laptop
        d.rounded_rectangle([cx - 70 * S, 190 * S + bob, cx + 70 * S, 330 * S], 40 * S, fill=(70, 90, 130))
        d.ellipse([cx - 55 * S, 70 * S + bob, cx + 55 * S, 180 * S + bob], fill=sk)
        d.chord([cx - 58 * S, 60 * S + bob, cx + 58 * S, 150 * S + bob], 180, 360, fill=(90, 55, 30))
        d.rectangle([cx - 90 * S, 250 * S, cx + 90 * S, 262 * S], fill=(180, 180, 190))
        d.polygon([(cx - 75 * S, 250 * S), (cx + 75 * S, 250 * S), (cx + 60 * S, 170 * S + 20 * S), (cx - 60 * S, 190 * S)], fill=(200, 200, 210))
        d.ellipse([cx - 8 * S, 205 * S, cx + 8 * S, 221 * S], fill=(255, 255, 255))
    else:  # pizza delivery guy with red cap
        d.rounded_rectangle([cx - 70 * S, 190 * S + bob, cx + 70 * S, 330 * S], 40 * S, fill=(200, 40, 40))
        d.ellipse([cx - 55 * S, 70 * S + bob, cx + 55 * S, 180 * S + bob], fill=(200, 150, 110))
        d.chord([cx - 60 * S, 55 * S + bob, cx + 60 * S, 140 * S + bob], 180, 360, fill=(230, 30, 30))
        d.rectangle([cx - 10 * S, 92 * S + bob, cx + 85 * S, 104 * S + bob], fill=(230, 30, 30))
    # eyes + mouth
    blink = 1 if (t % 3.2) < 0.12 else 6
    for ex in (-20, 20):
        d.ellipse([cx + (ex - 6) * S, 120 * S + bob, cx + (ex + 6) * S, (120 + 2 * blink) * S + bob], fill=(30, 20, 15))
    m = 4 + talk * 16
    d.ellipse([cx - 14 * S, 150 * S + bob, cx + 14 * S, (150 + m) * S + bob], fill=(120, 40, 40))
    return im.resize((int(260 * s), int(360 * s)), Image.LANCZOS)

def pizza_img(s=1.0):
    S = 4; r = 60 * S; im = Image.new("RGBA", (2 * r + 8, 2 * r + 8)); d = ImageDraw.Draw(im)
    d.ellipse([4, 4, 2 * r + 4, 2 * r + 4], fill=(225, 160, 70))
    d.ellipse([4 + 12 * S, 4 + 12 * S, 2 * r + 4 - 12 * S, 2 * r + 4 - 12 * S], fill=(230, 70, 40))
    for a in range(0, 360, 60):
        x = r + 4 + math.cos(math.radians(a + 20)) * 30 * S; y = r + 4 + math.sin(math.radians(a + 20)) * 30 * S
        d.ellipse([x - 9 * S, y - 9 * S, x + 9 * S, y + 9 * S], fill=(170, 30, 30))
    for a in range(0, 360, 45):
        d.line([(r + 4, r + 4), (r + 4 + math.cos(math.radians(a)) * r, r + 4 + math.sin(math.radians(a)) * r)], fill=(200, 120, 50), width=S)
    return im.resize((int(130 * s), int(130 * s)), Image.LANCZOS)

def coin_img(s=1.0):
    S = 4; r = 40 * S; im = Image.new("RGBA", (2 * r + 8, 2 * r + 8)); d = ImageDraw.Draw(im)
    d.ellipse([4, 4, 2 * r + 4, 2 * r + 4], fill=BTC); d.ellipse([4 + 6 * S, 4 + 6 * S, 2 * r + 4 - 6 * S, 2 * r + 4 - 6 * S], outline=(255, 200, 120), width=2 * S)
    d.text((r + 4, r + 4), "₿", font=F(IB, 52 * S), fill=(255, 255, 255), anchor="mm")
    return im.resize((int(84 * s), int(84 * s)), Image.LANCZOS)

PIZZA, COIN = pizza_img(), coin_img()

def wrap(text, font, maxw):
    lines, cur = [], ""
    for wd in text.split():
        tst = (cur + " " + wd).strip()
        if font.getlength(tst) <= maxw: cur = tst
        else: lines.append(cur); cur = wd
    return lines + [cur]

def chunks(words, n=3):
    return [words[i:i + n] for i in range(0, len(words), n)]

def fmt(v): return f"{int(v):,}".replace(",", " ")

f_title = F(IBL, 74); f_big = F(MONOB, 150); f_lab = F(MONO, 30); f_small = F(MONO, 22)
f_cap = F(IBL, 86); f_name = F(MONO, 24); f_card = F(IB, 40); f_cardm = F(MONO, 28)

ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                       "-r", str(FPS), "-i", "-", "-i", os.path.join(TMP, "mix.wav"),
                       "-af", "loudnorm=I=-13:TP=-1:LRA=9", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p",
                       "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", "-shortest", "-movflags", "+faststart",
                       os.path.join(HERE, "tiktok_histoire_pizza.mp4")], stdin=subprocess.PIPE)
sm = 0
for n in range(int(TOTAL * FPS)):
    ts = n / FPS; si = seg_at(ts); s, e = segs[si]; lt = ts - s
    sm = sm * 0.5 + level(ts) * 0.5
    text, _, title, panel, hl = SCRIPT[si]
    im = BG.copy(); dr = ImageDraw.Draw(im, "RGBA")

    # title (pops when it changes)
    first_of_title = si == 0 or SCRIPT[si - 1][2] != title
    sc = pop(lt / 0.35) if first_of_title else 1
    tw = f_title.getlength(title)
    timg = Image.new("RGBA", (int(tw) + 40, 110)); ImageDraw.Draw(timg).text((20, 55), title, font=f_title, fill=OR, anchor="lm")
    if sc > 0.02:
        timg = timg.resize((max(1, int(timg.width * sc)), max(1, int(110 * sc))))
        im.paste(timg, (int(W / 2 - timg.width / 2), int(200 - timg.height / 2)), timg)

    # center panel
    kind = panel[0]
    if kind == "count":
        _, lab, a, b, suf = panel
        dr.text((W / 2, 400), lab, font=f_lab, fill=(220, 200, 180), anchor="mm")
        v = a + (b - a) * ease(lt / max(0.6, (e - s) * 0.8))
        txt = fmt(v) + suf
        size = 150 if len(txt) < 10 else int(150 * 10 / len(txt) * 1.05)
        fb = F(MONOB, size)
        col = OR2 if (si == 6 and v > 1e6) else WHITE
        dr.text((W / 2 + 4, 530 + 4), txt, font=fb, fill=(0, 0, 0, 120), anchor="mm")
        dr.text((W / 2, 530), txt, font=fb, fill=col, anchor="mm")
        dr.text((W / 2, 640), "histoire vraie · pas un conseil financier", font=f_small, fill=GREY, anchor="mm")
    elif kind == "post":
        k = ease(lt / 0.4); y0 = 330 + (1 - k) * 60
        dr.rounded_rectangle([60, y0, W - 60, y0 + 380], 26, fill=(22, 18, 16, int(235 * k)), outline=(80, 60, 45, int(255 * k)), width=2)
        dr.ellipse([95, y0 + 35, 165, y0 + 105], fill=(70, 90, 130))
        dr.text((185, y0 + 55), "laszlo", font=f_card, fill=WHITE, anchor="lm")
        dr.text((185, y0 + 95), "forum bitcoin · 18 mai 2010", font=f_name, fill=GREY, anchor="lm")
        msg = "Je paie 10 000 bitcoins pour deux grandes pizzas."
        shown = msg[:int(len(msg) * min(1, max(0, lt - 0.3) / 2.2))]
        for li, line in enumerate(wrap(shown, F(IB, 46), W - 220)):
            dr.text((100, y0 + 175 + li * 62), line, font=F(IB, 46), fill=WHITE, anchor="lm")
    elif kind == "trade":
        dr.rounded_rectangle([110, 340, W - 110, 640], 30, fill=(30, 20, 12, 220), outline=OR, width=3)
        dr.text((W / 2, 395), "ÉCHANGE CONCLU", font=f_lab, fill=OR, anchor="mm")
        dr.text((W / 2, 470), "10 000 ₿", font=F(MONOB, 70), fill=WHITE, anchor="mm")
        dr.text((W / 2, 540), "contre 2 pizzas", font=F(MONOB, 44), fill=OR2, anchor="mm")
        dr.text((W / 2, 585), "22 mai 2010 · Jacksonville, Floride", font=f_name, fill=GREY, anchor="mm")
    elif kind == "day":
        k = pop(lt / 0.4)
        r = 220 * k
        dr.ellipse([W / 2 - r, 520 - r, W / 2 + r, 520 + r], fill=(40, 25, 12), outline=OR, width=6)
        dr.text((W / 2, 470), "22", font=F(MONOB, int(150 * max(k, .05))), fill=WHITE, anchor="mm")
        dr.text((W / 2, 580), "MAI", font=F(MONOB, int(60 * max(k, .05))), fill=OR, anchor="mm")
        dr.text((W / 2, 790), "BITCOIN PIZZA DAY", font=F(MONOB, 46), fill=OR2, anchor="mm")
        for j in range(8):  # orbiting pizzas
            a = ts * 1.2 + j * math.pi / 4
            px, py = W / 2 + math.cos(a) * 330 - 45, 520 + math.sin(a) * 200 - 45
            im.paste(PIZZA.resize((90, 90)), (int(px), int(py)), PIZZA.resize((90, 90)))

    # captions: 3-word chunks
    words = text.split(); chs = chunks(words, 3)
    prog = (ts - s) / max(0.01, e - s)
    ci = min(len(chs) - 1, int(max(0, prog) * len(chs)))
    if ts >= s - 0.05:
        cap = chs[ci]; line = " ".join(cap)
        fsz = 86
        while F(IBL, fsz).getlength(line) > W - 100: fsz -= 4
        fc = F(IBL, fsz)
        lp = ((prog * len(chs)) % 1) if prog < 1 else 1
        sc = 0.85 + 0.15 * ease(lp / 0.15)
        x = W / 2 - fc.getlength(line) / 2
        for wd in cap:
            col = OR if any(h.lower().strip(".,:?…") == wd.lower().strip(".,:?…") for h in hl) else WHITE
            dr.text((x + 5, 1065 + 5), wd, font=fc, fill=(0, 0, 0, 160), anchor="ls")
            dr.text((x, 1065), wd, font=fc, fill=col, anchor="ls")
            x += fc.getlength(wd + " ")

    # characters (bottom stage)
    stage_y = 1180
    talk = sm
    showL = si >= 0
    showP = si in (3, 4, 5, 6)
    lx = 260 if showP else W / 2 - 130
    if si == 2: lx = W / 2 - 130
    L = person("laszlo", ts, talk if si in (2, 3) else 0.15 * sm)
    im.paste(L, (int(lx - (0 if showP else 0)), stage_y), L)
    dr.text((lx + 130, stage_y + 380), "laszlo · programmeur", font=f_name, fill=GREY, anchor="mm")
    if showP:
        k = ease((ts - segs[3][0]) / 0.6) if si == 3 else 1
        px = W + 50 - (W + 50 - (W - 360)) * k
        P = person("pizza", ts + 1, 0.2 * sm)
        im.paste(P, (int(px), stage_y), P)
        dr.text((px + 130, stage_y + 380), "le livreur", font=f_name, fill=GREY, anchor="mm")
    # trade animation: coins fly right, pizzas fly left
    if si == 4:
        for j in range(5):
            u = ((lt - j * 0.25) / 1.4)
            if 0 <= u <= 1:
                x = 400 + (W - 520 - 400) * ease(u); y = stage_y + 120 - math.sin(u * math.pi) * 220
                im.paste(COIN, (int(x), int(y)), COIN)
        for j in range(2):
            u = ((lt - 0.8 - j * 0.4) / 1.4)
            if 0 <= u <= 1:
                x = W - 440 - (W - 440 - 300) * ease(u); y = stage_y + 60 - math.sin(u * math.pi) * 260
                im.paste(PIZZA, (int(x), int(y)), PIZZA)
    if si in (0, 1):  # coins pile near Laszlo
        for j in range(min(12, int(lt * 6) if si == 0 else 12)):
            im.paste(COIN, (int(lx + 250 + (j % 4) * 40), int(stage_y + 280 - (j // 4) * 34)), COIN)
    if si in (5, 6, 7) or si >= 4 and lt > 2:
        pass
    if si >= 5:
        for j in range(2):
            im.paste(PIZZA, (int(lx + 230 + j * 60), int(stage_y + 230)), PIZZA)

    dr = ImageDraw.Draw(im, "RGBA")
    dr.text((W / 2, H - 60), "histoire vraie · contenu créé avec une IA", font=f_small, fill=(120, 105, 95), anchor="mm")
    ff.stdin.write(im.convert("RGB").tobytes())
ff.stdin.close(); ff.wait()
print("ok", round(TOTAL, 1))
