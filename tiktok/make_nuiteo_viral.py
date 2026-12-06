"""Nuitéo 'viral' format: real stock footage (bedrooms, sleep, hotels), warm hotel grade, quick cuts, a big hook
label from the first frame, TikTok-style popping word captions synced to the narration, soft pad + whooshes.
Usage: python3 make_nuiteo_viral.py <key> [out.mp4]   (scripts in nuiteo/viral/specs.py, narration nuiteo/viral/<key>_l<i>.wav)"""
import math, os, re, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); VD = os.path.join(HERE, "nuiteo", "viral")
MIX = os.path.join(HERE, "_build", "mixkit"); WORK = os.path.join(HERE, "_build", "nuiteo_viral"); os.makedirs(WORK, exist_ok=True)
W, H, FPS, SR = 1080, 1920, 30, 44100
NIGHT, CREAM, TERRA, TERRA_L = (31, 42, 68), (245, 239, 230), (200, 116, 90), (240, 150, 115)
FB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"; SERIF = "/usr/share/fonts/truetype/crosextra/Caladea-Bold.ttf"
TEMPO = float(os.environ.get("TEMPO", "1.08"))
ns = {}; exec(open(os.path.join(VD, "specs.py"), encoding="utf-8").read(), ns)
KEY = sys.argv[1]; SPEC = ns["V"][KEY]; OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "nuiteo", f"nuiteo_{KEY}.mp4")
noemo = lambda s: re.sub(r"[\U0001F000-\U0001FFFF☀-➿️]", "", s).strip()

# ---------- audio ----------
clips, segs, t = [], [], 0.15
for i, line in enumerate(SPEC["lines"]):
    src = os.path.join(VD, f"{KEY}_l{i}.wav"); q = os.path.join(WORK, f"l{i}.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af",
                    f"highpass=f=80,acompressor=threshold=-20dB:ratio=3:makeup=3,atempo={TEMPO}", "-ar", str(SR), "-ac", "1", q], check=True)
    with wave.open(q) as w: a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    idx = np.where(np.abs(a) > 0.02)[0]; a = a[max(0, idx[0] - 400): idx[-1] + 1200]
    segs.append((t, t + len(a) / SR)); clips.append((t, a)); t += len(a) / SR + 0.12
TOTAL = t + 0.6; N = int(TOTAL * SR)
mix = np.zeros(N, np.float32)
for s, a in clips: mix[int(s * SR):int(s * SR) + len(a)] += a
mix = mix / np.abs(mix).max() * 0.9
x = np.arange(N) / SR
mix += sum(np.sin(2 * np.pi * f * x) for f in (130.8, 164.8, 196, 261.6)) * 0.01 * (0.7 + 0.3 * np.sin(2 * np.pi * x / 5))
# cut points: each line's duration split evenly over its clips
cuts = []
for (s, e), line in zip(segs, SPEC["lines"]):
    n = len(line[2]); st = s if not cuts else cuts[-1][1]
    end = e + 0.12 if line is not SPEC["lines"][-1] else TOTAL
    for k in range(n): cuts.append((line[2][k], st + (end - st) * k / n, st + (end - st) * (k + 1) / n))
rng = np.random.default_rng(7)
for _, c0, _ in cuts[1:]:   # soft whoosh on each cut
    n = int(0.35 * SR); env = np.sin(np.linspace(0, np.pi, n)) ** 2
    wh = np.convolve(rng.standard_normal(n), np.ones(40) / 40, "same") * env * 0.05
    o = int(max(0, c0 - 0.15) * SR); mix[o:o + n] += wh[:len(mix[o:o + n])]
mix /= np.abs(mix).max() * 1.05
mixp = os.path.join(WORK, "mix.wav")
with wave.open(mixp, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.stack([mix, mix], 1) * 32767).astype(np.int16).tobytes())

# ---------- footage: one graded segment per cut ----------
GRADE = "eq=contrast=1.06:brightness=0.02:saturation=1.08,colorbalance=rm=0.05:gm=0.01:bm=-0.05:rh=0.04:bh=-0.04,vignette=PI/6"
used = {}
segfiles = []
for k, (clip, c0, c1) in enumerate(cuts):
    src = os.path.join(MIX, clip); n = round(c1 * FPS) - round(c0 * FPS)
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
    frac = 0.15 + 0.4 * used.get(clip, 0); used[clip] = used.get(clip, 0) + 1
    t0 = min(d * frac, max(0, d - n / FPS / 1.1 - 0.1))
    zin = k % 2 == 0
    z = f"1.0+{0.06 / n:.5f}*on" if zin else f"1.06-{0.06 / n:.5f}*on"
    seg = os.path.join(WORK, f"s{k:02d}.mp4")
    vf = (f"setpts=1.1*PTS,crop=ih*9/16:ih:(iw-ih*9/16)/2:0,scale=1080:1920:flags=lanczos,fps={FPS},"
          f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS},{GRADE},format=rgb24")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t0:.2f}", "-i", src, "-vf", vf, "-frames:v", str(n),
                    "-an", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", seg], check=True)
    segfiles.append(seg)
lst = os.path.join(WORK, "list.txt"); open(lst, "w").writelines(f"file '{s}'\n" for s in segfiles)
base = os.path.join(WORK, "base.mp4")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", base], check=True)

# ---------- captions: 2-3 word chunks timed by character length ----------
chunks = []   # (t0, t1, words, highlights)
for (s, e), (_, cap, _, hl) in zip(segs, SPEC["lines"]):
    words = noemo(cap).split(); groups, cur = [], []
    for wd in words:
        cur.append(wd)
        if len(cur) == 3 or len(" ".join(cur)) >= 14 or wd[-1] in ".?!:,…": groups.append(cur); cur = []
    if cur: groups.append(cur)
    tot = sum(len(" ".join(g)) + 3 for g in groups); tt = s
    for g in groups:
        dt = (e - s) * (len(" ".join(g)) + 3) / tot; chunks.append((tt, tt + dt, g, hl)); tt += dt
def render_chunk(words, hl):
    size = 104
    while ImageFont.truetype(FB, size).getlength(" ".join(words)) > W - 140: size -= 4
    f = ImageFont.truetype(FB, size); sw = max(6, size // 12)
    wd_ = int(f.getlength(" ".join(words))) + 2 * sw + 20; im = Image.new("RGBA", (wd_, size + 2 * sw + 40), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im); x0 = sw + 10
    for w_ in words:
        key = w_.strip(".,!?:…").lower()
        col = TERRA_L if any(key == h.lower() for h in hl) else (255, 255, 255)
        dr.text((x0, sw + 10), w_, font=f, fill=col, stroke_width=sw, stroke_fill=(15, 15, 22))
        x0 += f.getlength(w_ + " ")
    return im
cache = {}
f_hook = ImageFont.truetype(FB, 70); f_brand = ImageFont.truetype(SERIF, 46)
def wrap(text, font, maxw):
    out, cur = [], ""
    for w_ in text.split():
        tt = (cur + " " + w_).strip()
        if font.getlength(tt) <= maxw: cur = tt
        else: out.append(cur); cur = w_
    return out + [cur]
hook_lines = wrap(noemo(SPEC["hook"]), f_hook, W - 220)
HOOK_END = segs[0][1] + 0.6

dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", base, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-i", mixp, "-af", "loudnorm=I=-14:TP=-1", "-c:v", "libx264", "-crf", "19", "-maxrate", "10M",
                        "-bufsize", "16M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", OUT],
                       stdin=subprocess.PIPE)
nfr = int(TOTAL * FPS); fr = 0
while fr < nfr:
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    ts = fr / FPS; fr += 1
    im = Image.frombuffer("RGB", (W, H), buf).convert("RGBA"); dr = ImageDraw.Draw(im, "RGBA")
    # top gradient for readability + brand
    dr.text((W / 2, 110), "Nuitéo", font=f_brand, fill=CREAM + (210,), anchor="mm")
    # hook label (from frame 1, like a TikTok text box)
    if ts < HOOK_END:
        lh = 88; bh = len(hook_lines) * lh + 50; y0 = 300
        bw = max(f_hook.getlength(l) for l in hook_lines) + 80
        dr.rounded_rectangle([W / 2 - bw / 2, y0, W / 2 + bw / 2, y0 + bh], 28, fill=CREAM + (245,))
        for i, l in enumerate(hook_lines): dr.text((W / 2, y0 + 25 + lh / 2 + i * lh), l, font=f_hook, fill=NIGHT, anchor="mm")
    # popping caption
    cur = next((c for c in chunks if c[0] <= ts < c[1]), None)
    if cur:
        k = id(cur)
        if k not in cache: cache[k] = render_chunk(cur[2], cur[3])
        ci = cache[k]; u = min(1, (ts - cur[0]) / 0.1); sc = 1.18 - 0.18 * u
        cw, chh = int(ci.width * sc), int(ci.height * sc)
        im.alpha_composite(ci.resize((cw, chh), Image.BILINEAR), (int(W / 2 - cw / 2), int(1180 - chh / 2)))
    enc.stdin.write(im.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); dec.wait()
print("done", OUT, round(TOTAL, 1))
