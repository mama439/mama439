"""Generic story TikTok engine (same format as the pizza / hard-drive stories).
Usage: python3 make_story_generic.py stories/part3_satoshi.py
The story file defines THEME, MAIN, SECOND, SCRIPT, STAGE, DINGS (see stories/)."""
import importlib.util, json, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
STORY_PATH = sys.argv[1]
STORY = os.path.splitext(os.path.basename(STORY_PATH))[0]
_spec = importlib.util.spec_from_file_location("story", os.path.join(HERE, STORY_PATH)); ST = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(ST)
TMP = os.path.join(HERE, "_build", "story_" + STORY); os.makedirs(TMP, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 44100
OR, OR2 = ST.THEME["accent"], ST.THEME["accent2"]; WHITE, GREY = (246, 249, 252), (140, 140, 155)
BTC = (247, 147, 26)
IB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
IBL = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
MONO = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf"
MONOB = "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-ExtraBold.ttf"
F = lambda p, s: ImageFont.truetype(p, s)

# text, spoken, top title, panel, orange words
SCRIPT = ST.SCRIPT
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

NDIR = os.path.join(HERE, "_build", os.environ.get("NARR_DIR", "cb_" + STORY.split("_")[0])); TEMPO = float(os.environ.get("TEMPO", "1.0"))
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
mix = voice + (0 if os.environ.get("NO_MUSIC") else 1) * music * 0.2 * (1 - 0.6 * np.clip(env * 8, 0, 1))
# little "ding" sounds on key moments
def ding(at, f=1318.5, g=0.25):
    o = int(at * SR); L = int(0.5 * SR); x = np.arange(L) / SR
    d = (np.sin(2 * np.pi * f * x) + 0.5 * np.sin(2 * np.pi * f * 1.5 * x)) * np.exp(-x * 7) * g
    seg = mix[o:o + L]; seg += d[:len(seg)]
for i in ST.DINGS: ding(segs[i][0] + 0.1)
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
bg = np.stack([ST.THEME['bg'][c] + ST.THEME['glow'][c] * glow for c in range(3)], -1) + np.random.default_rng(1).uniform(-1.2, 1.2, (H, W, 1))  # dither: no banding
BG = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8))

# ---------------- characters (drawn at 2x then downscaled) ----------------
def person(kind, t, talk=0.0, s=1.0):
    S = 2; im = Image.new("RGBA", (260 * S, 360 * S)); d = ImageDraw.Draw(im)
    sk = (240, 196, 160); cx = 130 * S
    bob = math.sin(t * 3) * 3 * S
    if kind == "laszlo":  # James: green hoodie + laptop + glasses
        d.rounded_rectangle([cx - 70 * S, 190 * S + bob, cx + 70 * S, 330 * S], 40 * S, fill=(50, 120, 90))
        d.ellipse([cx - 55 * S, 70 * S + bob, cx + 55 * S, 180 * S + bob], fill=sk)
        d.chord([cx - 58 * S, 60 * S + bob, cx + 58 * S, 150 * S + bob], 180, 360, fill=(90, 55, 30))
        d.rectangle([cx - 90 * S, 250 * S, cx + 90 * S, 262 * S], fill=(180, 180, 190))
        d.polygon([(cx - 75 * S, 250 * S), (cx + 75 * S, 250 * S), (cx + 60 * S, 170 * S + 20 * S), (cx - 60 * S, 190 * S)], fill=(200, 200, 210))
        d.ellipse([cx - 8 * S, 205 * S, cx + 8 * S, 221 * S], fill=(255, 255, 255))
    else:  # council officer: dark suit, white shirt, red tie, grey hair
        d.rounded_rectangle([cx - 70 * S, 190 * S + bob, cx + 70 * S, 330 * S], 40 * S, fill=(40, 48, 70))
        d.polygon([(cx - 22 * S, 192 * S + bob), (cx + 22 * S, 192 * S + bob), (cx, 260 * S + bob)], fill=(240, 240, 240))
        d.polygon([(cx - 8 * S, 198 * S + bob), (cx + 8 * S, 198 * S + bob), (cx + 6 * S, 250 * S + bob), (cx - 6 * S, 250 * S + bob)], fill=(200, 30, 40))
        d.ellipse([cx - 55 * S, 70 * S + bob, cx + 55 * S, 180 * S + bob], fill=(225, 185, 150))
        d.chord([cx - 58 * S, 62 * S + bob, cx + 58 * S, 140 * S + bob], 180, 360, fill=(170, 170, 175))
    if kind == "woman":   # long hair, pink top
        d.rounded_rectangle([cx - 66 * S, 60 * S + bob, cx + 66 * S, 250 * S + bob], 50 * S, fill=(120, 70, 35))
        d.rounded_rectangle([cx - 70 * S, 190 * S + bob, cx + 70 * S, 330 * S], 40 * S, fill=(235, 90, 140))
        d.ellipse([cx - 55 * S, 70 * S + bob, cx + 55 * S, 180 * S + bob], fill=sk)
        d.chord([cx - 58 * S, 60 * S + bob, cx + 58 * S, 140 * S + bob], 180, 360, fill=(120, 70, 35))
        for ex in (-20, 20):
            d.line([(cx + (ex - 8) * S, 117 * S + bob), (cx + (ex - 11) * S, 112 * S + bob)], fill=(30, 20, 15), width=2 * S)
    if kind == "satoshi":
        d.rounded_rectangle([cx - 70 * S, 190 * S + bob, cx + 70 * S, 330 * S], 40 * S, fill=(30, 28, 38))
        d.ellipse([cx - 66 * S, 52 * S + bob, cx + 66 * S, 196 * S + bob], fill=(30, 28, 38))
        d.ellipse([cx - 46 * S, 80 * S + bob, cx + 46 * S, 178 * S + bob], fill=(8, 8, 12))
        d.text((cx, 130 * S + bob), "?", font=F(IBL, 70 * S), fill=OR, anchor="mm")
        d.rectangle([cx - 90 * S, 250 * S, cx + 90 * S, 262 * S], fill=(180, 180, 190))
        d.polygon([(cx - 75 * S, 250 * S), (cx + 75 * S, 250 * S), (cx + 60 * S, 190 * S), (cx - 60 * S, 190 * S)], fill=(200, 200, 210))
        return im.resize((int(260 * s), int(360 * s)), Image.LANCZOS)
    # eyes + mouth
    blink = 1 if (t % 3.2) < 0.12 else 6
    for ex in (-20, 20):
        d.ellipse([cx + (ex - 6) * S, 120 * S + bob, cx + (ex + 6) * S, (120 + 2 * blink) * S + bob], fill=(30, 20, 15))
    if kind == "laszlo":  # glasses
        for ex in (-20, 20):
            d.ellipse([cx + (ex - 15) * S, 112 * S + bob, cx + (ex + 15) * S, 140 * S + bob], outline=(25, 25, 30), width=3 * S)
        d.line([(cx - 5 * S, 126 * S + bob), (cx + 5 * S, 126 * S + bob)], fill=(25, 25, 30), width=3 * S)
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
    d.text((r + 4, r + 4), ST.THEME.get("coin", "₿"), font=F(IB, 52 * S), fill=(255, 255, 255), anchor="mm")
    return im.resize((int(84 * s), int(84 * s)), Image.LANCZOS)

def drive_img(s=1.0):  # 3.5" hard drive
    S = 4; im = Image.new("RGBA", (110 * S, 150 * S)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([2, 2, 110 * S - 2, 150 * S - 2], 10 * S, fill=(150, 156, 165), outline=(90, 95, 105), width=2 * S)
    d.ellipse([15 * S, 15 * S, 95 * S, 95 * S], fill=(205, 210, 218), outline=(120, 125, 135), width=2 * S)
    d.ellipse([47 * S, 47 * S, 63 * S, 63 * S], fill=(110, 115, 125))
    d.line([(85 * S, 115 * S), (50 * S, 60 * S)], fill=(60, 64, 72), width=5 * S)
    d.rectangle([20 * S, 125 * S, 90 * S, 140 * S], fill=(60, 64, 72))
    return im.resize((int(110 * s), int(150 * s)), Image.LANCZOS)

def bin_img(s=1.0):  # green wheelie bin
    S = 3; im = Image.new("RGBA", (160 * S, 220 * S)); d = ImageDraw.Draw(im)
    d.polygon([(15 * S, 40 * S), (145 * S, 40 * S), (130 * S, 205 * S), (30 * S, 205 * S)], fill=(40, 110, 60))
    d.rounded_rectangle([5 * S, 22 * S, 155 * S, 44 * S], 6 * S, fill=(30, 90, 50))
    for x in (55, 80, 105): d.line([(x * S, 60 * S), (x * S, 185 * S)], fill=(30, 85, 48), width=4 * S)
    for x in (40, 120): d.ellipse([(x - 14) * S, 192 * S, (x + 14) * S, 218 * S], fill=(25, 25, 25))
    return im.resize((int(160 * s), int(220 * s)), Image.LANCZOS)

def key_img(s=1.0):
    S = 4; im = Image.new("RGBA", (220 * S, 100 * S)); d = ImageDraw.Draw(im)
    d.ellipse([4 * S, 10 * S, 84 * S, 90 * S], outline=OR, width=14 * S)
    d.rectangle([80 * S, 42 * S, 210 * S, 58 * S], fill=OR)
    for x in (165, 195): d.rectangle([x * S, 58 * S, (x + 14) * S, 82 * S], fill=OR)
    return im.resize((int(220 * s), int(100 * s)), Image.LANCZOS)

COIN = coin_img(); DRIVE = drive_img(); BIN = bin_img(); KEY = key_img()
random_trash = np.random.default_rng(5)
TRASH = [(random_trash.uniform(60, W - 60), random_trash.uniform(0, 1), random_trash.integers(0, 4),
          random_trash.uniform(30, 70), random_trash.uniform(0, 360)) for _ in range(70)]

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
                       "-af", "loudnorm=I=-13:TP=-1:LRA=9", "-c:v", "libx264", "-crf", "19", "-maxrate", "10M", "-bufsize", "16M", "-pix_fmt", "yuv420p",
                       "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-ac", "2", "-shortest", "-movflags", "+faststart",
                       os.path.join(HERE, os.environ.get("OUT_NAME", f"tiktok_histoire_{STORY}.mp4"))], stdin=subprocess.PIPE)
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
        col = OR2 if v > 1e6 else WHITE
        dr.text((W / 2 + 4, 530 + 4), txt, font=fb, fill=(0, 0, 0, 120), anchor="mm")
        dr.text((W / 2, 530), txt, font=fb, fill=col, anchor="mm")
        dr.text((W / 2, 640), ST.THEME.get("tagline", "histoire vraie · pas un conseil financier"), font=f_small, fill=GREY, anchor="mm")
    elif kind == "drive":
        k = pop(lt / 0.4); im.paste(DRIVE.resize((int(165 * max(k, .05)), int(225 * max(k, .05)))),
                                    (int(W / 2 - 82 * k), int(380 - 20 * k)), DRIVE.resize((int(165 * max(k, .05)), int(225 * max(k, .05)))))
        dr = ImageDraw.Draw(im, "RGBA")
        dr.text((W / 2, 680), "DISQUE DUR · 8 000 ₿", font=f_lab, fill=OR2, anchor="mm")
    elif kind == "landfill":
        u = min(1, max(0, (lt - 0.3) / 1.4)); dsz = 0.7   # the drive falls and gets buried
        dd = DRIVE.resize((int(110 * dsz), int(150 * dsz)))
        im.paste(dd, (int(W / 2 - 38), int(250 + ease(u) * 420)), dd); dr = ImageDraw.Draw(im, "RGBA")
        grow = ease(lt / 2.0)
        mound = [(x, 830 - 360 * grow * math.exp(-((x - W / 2) / 300) ** 2) + 10 * math.sin(x / 23)) for x in range(40, W - 39, 20)]
        dr.polygon([(40, 830)] + mound + [(W - 40, 830)], fill=(52, 46, 40, 255))
        for (tx, ty, tk, tsz, ta) in TRASH:  # trash raining into a growing pile
            fall = ease(min(1, max(0, (lt - ty * 1.8) / 0.5)))
            land = 830 - 380 * math.exp(-((tx - W / 2) / 300) ** 2) * (0.55 + 0.45 * ((tx * 7.3) % 1))
            yv = 250 + fall * (land - 250)
            col = [(90, 80, 70), (70, 100, 80), (120, 110, 90), (80, 85, 100)][tk]
            r = tsz * 0.6
            dr.polygon([(tx + r * math.cos(math.radians(ta + j * 120)), yv + r * math.sin(math.radians(ta + j * 120))) for j in range(3)], fill=col + (230,))
        dr.text((W / 2, 880), "DÉCHARGE DE NEWPORT · PAYS DE GALLES", font=f_name, fill=GREY, anchor="mm")
        for j in range(3):  # seagulls
            gx = (ts * 120 + j * 300) % (W + 200) - 100; gy = 420 + 40 * math.sin(ts * 2 + j)
            dr.line([(gx - 30, gy), (gx, gy + 12), (gx + 30, gy)], fill=(220, 225, 235), width=5)
    elif kind == "card":
        _, head, body, foot = panel
        k = ease(lt / 0.4); y0 = 330 + (1 - k) * 60; hgt = 170 + 64 * len(body)
        dr.rounded_rectangle([80, y0, W - 80, y0 + hgt], 26, fill=(20, 20, 28, int(235 * k)), outline=OR + (int(255 * k),), width=3)
        dr.text((W / 2, y0 + 55), head, font=f_lab, fill=OR, anchor="mm")
        typed = int(sum(len(l) for l in body) * min(1, max(0, lt - 0.2) / 1.6)); c = 0
        for li, line in enumerate(body):
            part = line[:max(0, typed - c)]; c += len(line)
            dr.text((W / 2, y0 + 125 + li * 64), part, font=F(IB, 50), fill=WHITE, anchor="mm")
        dr.text((W / 2, y0 + hgt - 40), foot, font=f_name, fill=GREY, anchor="mm")
    elif kind in ("letter", "stamp"):
        k = ease(lt / 0.4) if kind == "letter" else 1; y0 = 320 + (1 - k) * 60
        dr.rounded_rectangle([90, y0, W - 90, y0 + 400], 22, fill=(238, 240, 245, int(245 * k)))
        dr.text((140, y0 + 60), "À l'attention de la mairie", font=f_card, fill=(30, 35, 45), anchor="lm")
        dr.text((140, y0 + 110), "Newport City Council", font=f_name, fill=(90, 95, 110), anchor="lm")
        for li, line in enumerate(["Je demande l'autorisation de fouiller", "la décharge pour retrouver mon", "disque dur. — James"]):
            dr.text((140, y0 + 190 + li * 52), line, font=F(IB, 38), fill=(40, 45, 55), anchor="lm")
        if kind == "stamp":
            k2 = pop(lt / 0.3); sz = int(150 * max(k2, 0.05) * (1 + 0.6 * max(0, 1 - lt / 0.3)))
            st = Image.new("RGBA", (900, 300)); sd = ImageDraw.Draw(st)
            sd.rounded_rectangle([20, 40, 880, 260], 30, outline=(230, 40, 50, 235), width=18)
            sd.text((450, 150), "REFUSÉ", font=F(IBL, sz), fill=(230, 40, 50, 235), anchor="mm")
            st = st.rotate(-12, expand=True, resample=Image.BICUBIC)
            shake = int(8 * math.sin(lt * 50) * max(0, 1 - lt / 0.5))
            im.paste(st, (int(W / 2 - st.width / 2 + shake), int(y0 + 200 - st.height / 2)), st)
            dr = ImageDraw.Draw(im, "RGBA")
    elif kind == "key":
        k = pop(lt / 0.4); kk = KEY.rotate(math.sin(ts * 2) * 8, expand=True, resample=Image.BICUBIC)
        kk = kk.resize((max(1, int(kk.width * 1.6 * max(k, .05))), max(1, int(kk.height * 1.6 * max(k, .05)))))
        im.paste(kk, (int(W / 2 - kk.width / 2), int(520 - kk.height / 2)), kk)
        dr = ImageDraw.Draw(im, "RGBA")
        dr.text((W / 2, 760), panel[1] if len(panel) > 1 else "CLÉS PRIVÉES · SAUVEGARDES · COPIES", font=f_lab, fill=OR2, anchor="mm")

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

    # characters (bottom stage), driven by the story's STAGE config
    stage_y = 1180
    showP = ST.SECOND is not None and si in ST.STAGE.get("second", [])
    lx = 220 if (showP or si in ST.STAGE.get("burst", [])) else W / 2 - 130
    L = person(ST.MAIN[0], ts, sm if si in (1, 2) else 0.15 * sm)
    im.paste(L, (int(lx), stage_y), L)
    dr.text((lx + 130, stage_y + 380), ST.MAIN[1], font=f_name, fill=GREY, anchor="mm")
    if showP:
        first_p = min(ST.STAGE["second"])
        k = ease((ts - segs[first_p][0]) / 0.6) if si == first_p else 1
        px = W + 50 - (W + 50 - (W - 360)) * k
        P = person(ST.SECOND[0], ts + 1, 0.2 * sm)
        im.paste(P, (int(px), stage_y), P)
        dr.text((px + 130, stage_y + 380), ST.SECOND[1], font=f_name, fill=GREY, anchor="mm")
    if si in ST.STAGE.get("burst", []):  # coins burst upward
        for j in range(10):
            u = ((lt - j * 0.15) % 1.6) / 1.6
            x = W - 300 + math.cos(j * 1.3) * 240 * u; y = stage_y + 200 - math.sin(u * math.pi) * 200
            im.paste(COIN, (int(x), int(y)), COIN)
    if si in ST.STAGE.get("pile", []):  # coin pile next to the main character
        first_pile = min(ST.STAGE["pile"])
        for j in range(min(12, int(lt * 6) if si == first_pile else 12)):
            im.paste(COIN, (int(lx + 250 + (j % 4) * 40), int(stage_y + 280 - (j // 4) * 34)), COIN)

    dr = ImageDraw.Draw(im, "RGBA")
    dr.text((W / 2, H - 60), "histoire vraie · contenu créé avec une IA", font=f_small, fill=(95, 110, 130), anchor="mm")
    ff.stdin.write(im.convert("RGB").tobytes())
ff.stdin.close(); ff.wait()
print("ok", round(TOTAL, 1))
