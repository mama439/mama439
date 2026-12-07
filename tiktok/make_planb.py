"""'PLAN A : / NO PLAN B' luxury edit with real stock footage. Cuts reproduce the timing of the reference
edit (so the same TikTok sound lines up), dark cinematic grade, small letter-spaced text that flips from
'PLAN A :' to 'NO PLAN B' mid-video. Silent output. Usage: python3 make_planb.py [out.mp4]"""
import json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(HERE, "_build")
import glob
ORDER = os.path.join(B, "mixkit", "order.json")
MIX = json.load(open(ORDER)) if os.path.exists(ORDER) else None   # old curated index (lost on container reset)
SP = lambda n: os.path.join(B, "mixkit", "spread", n)
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "tiktok_plan_a_no_plan_b.mp4")
WORK = os.path.join(B, "planb"); os.makedirs(WORK, exist_ok=True)
FPS = 30; LEN = 14.0
CUTS = [0.0, 1.745, 2.675, 3.54, 4.503, 5.533, 6.463, 7.328, 8.192, 9.188, 10.153, 11.083, 12.047, 13.0, LEN]
FLIP = 8.192   # 'PLAN A :' -> 'NO PLAN B'
# (source, start fraction, slow-mo factor, horizontal offset)
SHOTS = [] if MIX is None else [(MIX[2], 0.25, 1.3, 0), (MIX[93], 0.4, 1.4, 0), (MIX[41], 0.5, 1.3, -60), (MIX[25], 0.3, 1.4, 0),
         (SP("31103_bills-falling-table.mp4"), 0.3, 1.3, 0), (SP("49133_young-man-throwing-money.mp4"), 0.05, 1.2, 0),
         (MIX[29], 0.4, 1.4, 0), (MIX[44], 0.5, 1.3, 0), (MIX[3], 0.2, 1.0, 0), (MIX[33], 0.4, 1.4, 0),
         (MIX[91], 0.5, 1.4, 0), (MIX[26], 0.4, 1.3, 0), (MIX[89], 0.4, 1.4, 0), (MIX[1], 0.4, 1.2, 0)]
if os.environ.get("SEED") and MIX is None:   # daily mode on a fresh container: pool from the themed folders
    import random
    rnd = random.Random(int(os.environ["SEED"]))
    G = lambda *th: sorted(f for t in th for f in glob.glob(os.path.join(B, "mixkit", t, "*.mp4")))
    HOOKS = G("lux_cars") + [f for f in G("spread") if "throw" in f]
    # no trading charts (no crypto look), no 'broke' / budgeting shots, no dull walks, no washed-out flares
    BAN = {"47006", "47012", "18299", "18297", "18263", "23524", "46979", "18303", "44548", "4076", "64", "42037", "42039",
           "40640", "40733", "40746", "40747", "41375", "34560", "18261"}
    POOL = [f for f in G("lux_life", "lux_night", "dubai", "spread", "lux_cars") if os.path.basename(f).split("_")[0] not in BAN]
    if os.environ.get("POOLSET") == "dubai": HOOKS, POOL = G("dubai")[:4], G("dubai")[4:]
elif os.environ.get("SEED"):   # daily mode: fresh random selection from a curated pool of strong shots
    import random
    rnd = random.Random(int(os.environ["SEED"]))
    POOL = [MIX[i] for i in (0, 1, 24, 26, 27, 28, 29, 30, 31, 33, 35, 41, 43, 44, 57, 59, 61, 71, 74, 76, 79, 81, 83, 89, 91, 93, 94)]
    POOL += [SP(n) for n in ("31103_bills-falling-table.mp4", "45830_pile-of-money-throwing.mp4", "31109_money-thrown-table.mp4",
                             "24582_fanning-out-notes.mp4")]
    HOOKS = [MIX[2], MIX[3], MIX[25], SP("49133_young-man-throwing-money.mp4")]
    DXB = json.load(open(os.path.join(B, "mixkit", "dxb_order.json"))) if os.path.exists(os.path.join(B, "mixkit", "dxb_order.json")) else []
    DXB_GOOD = [DXB[i] for i in (10, 13, 14, 15, 17, 18, 21, 22, 23, 29, 38, 43, 60, 61, 62, 64, 65,
                                 69, 70, 76, 78, 0, 1, 2, 45, 57)] if len(DXB) >= 80 else []
    if os.environ.get("POOLSET") == "dubai" and DXB_GOOD:   # Dubai lifestyle only
        HOOKS = [DXB[i] for i in (19, 11)]
        POOL = [c for c in DXB_GOOD if c not in HOOKS]
    elif DXB_GOOD:                                          # daily mix: classic luxury + Dubai lifestyle
        POOL = POOL + DXB_GOOD
        HOOKS = HOOKS + [DXB[i] for i in (19, 11, 13, 17, 21)]   # more opening shots so days don't look alike
if os.environ.get("SEED"):
    hook = rnd.choice(HOOKS)
    h3 = MIX[3] if MIX else None
    SHOTS = [(hook, 0.05 if "49133" in hook else (0.2 if hook == h3 else 0.3), 1.2 if hook != h3 else 1.0, 0)]
    # no repeats: drop the hook and duplicate files (same clip saved under two themes) from the pool
    seen, uniq = {os.path.basename(hook)}, []
    for c in POOL:
        if os.path.basename(c) not in seen: seen.add(os.path.basename(c)); uniq.append(c)
    # at most one Burj Khalifa shot per video (counting the hook)
    burj = lambda c: "burj" in os.path.basename(c).lower() or os.path.basename(c).split("_")[0] in ("30992", "20211")   # Burj visible
    picks, has_burj = [], burj(hook)
    for c in rnd.sample(uniq, len(uniq)):
        if burj(c):
            if has_burj: continue
            has_burj = True
        picks.append(c)
        if len(picks) == 20: break
    SHOTS += [(c, rnd.uniform(0.2, 0.6), rnd.choice([1.2, 1.3, 1.4]), 0) for c in picks]
STORY = [l for l in os.environ.get("STORY", "").split("|") if l]   # story mode: one line every 2 cuts
if STORY:
    period = (CUTS[-2] - CUTS[1]) / (len(CUTS) - 3)
    while len(CUTS) - 1 < 2 * len(STORY) + 1:
        CUTS.insert(-1, CUTS[-2] + period)
    LEN = CUTS[-2] + period; CUTS[-1] = LEN
    SHOTS += [(SP("45830_pile-of-money-throwing.mp4"), 0.3, 1.3, 0), (MIX[24], 0.3, 1.4, 0), (MIX[0], 0.5, 1.3, 0),
              (SP("31109_money-thrown-table.mp4"), 0.3, 1.3, 0), (MIX[43], 0.4, 1.4, 0), (MIX[35], 0.4, 1.3, 0)]
GRADE = ("eq=contrast=1.12:brightness=0.0:saturation=1.12,colorbalance=rm=0.04:bm=-0.04:rh=0.06:bh=-0.06,unsharp=5:5:0.9,vignette=PI/5,noise=alls=3:allf=t,format=yuv420p"
         if os.environ.get("POOLSET") == "dubai" else "eq=contrast=1.22:brightness=-0.07:saturation=0.95,colorbalance=rs=-0.06:bs=0.08:rh=0.05:bh=-0.04,"
         "unsharp=5:5:0.9,vignette=PI/4,noise=alls=4:allf=t,format=yuv420p")
segs = []
for k in range(len(CUTS) - 1):
    src, frac, slow, off = SHOTS[k % len(SHOTS)]
    n = round(CUTS[k + 1] * FPS) - round(CUTS[k] * FPS)
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src]))
    t0 = min(d * frac, max(0, d - n / FPS / slow - 0.2))
    seg = os.path.join(WORK, f"s{k:02d}.mp4")
    vf = (f"setpts={slow}*PTS,crop=ih*9/16:ih:(iw-ih*9/16)/2+{off}:0,scale=1080:1920:flags=lanczos,fps={FPS},"
          f"zoompan=z='1.02+{0.04 / n:.5f}*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps={FPS},{GRADE}")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t0:.2f}", "-i", src, "-vf", vf, "-frames:v", str(n),
                    "-an", "-c:v", "libx264", "-crf", "17", seg], check=True)
    segs.append(seg)
lst = os.path.join(WORK, "list.txt"); open(lst, "w").writelines(f"file '{s}'\n" for s in segs)
F = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
def spaced(t): return "  ".join(" ".join(w) for w in t.split())
a, b = os.path.join(WORK, "a.txt"), os.path.join(WORK, "b.txt")
TA, TB = os.environ.get("TEXT_A", "PLAN A :"), os.environ.get("TEXT_B", "NO PLAN B")
open(a, "w", encoding="utf-8").write(spaced(TA.upper())); open(b, "w", encoding="utf-8").write(spaced((TB or TA).upper()))
txt = lambda f, en: (f"drawtext=fontfile={F}:textfile={f}:fontsize=36:fontcolor=white:shadowcolor=black@0.7:shadowx=2:shadowy=2:"
                     f"x=(w-text_w)/2:y=h*0.43:enable='{en}'")
vf = txt(a, f"lt(t,{FLIP})") + "," + txt(b, f"gte(t,{FLIP})")
if STORY:
    parts = []
    FS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; FB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
    for i, line in enumerate(STORY):
        t0, t1 = CUTS[2 * i], CUTS[2 * i + 2] if 2 * i + 2 < len(CUTS) else LEN
        last = i == len(STORY) - 1
        if last: t1 = LEN
        lf = os.path.join(WORK, f"line{i}.txt"); open(lf, "w", encoding="utf-8").write(line.replace("/", "\n"))
        parts.append(f"drawtext=fontfile={FB if last else FS}:textfile={lf}:fontsize={96 if last else 52}:fontcolor=white:"
                     f"line_spacing=12:text_align=C:shadowcolor=black@0.8:shadowx=3:shadowy=3:x=(w-text_w)/2:y=(h-text_h)/2:"
                     f"enable='between(t,{t0:.3f},{t1:.3f})':alpha='min(1,(t-{t0:.3f})/0.25)'")
    vf = ",".join(parts)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-vf", vf + f",fps={FPS}", "-an",
                "-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level", "4.1", "-b:v", "9M", "-maxrate", "11M",
                "-bufsize", "18M", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT], check=True)
print("done", OUT)
