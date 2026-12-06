"""Single continuous shot + POV text (the 'one clip, one sentence' viral format).
Usage: python3 make_single_shot.py <clip> <out.mp4> "<text line 1|line 2>" [start_s] [len_s] [slow]
Vertical 9:16 crop, sharpened upscale, cinematic grade, small clean text upper third, silent output."""
import os, subprocess, sys

clip, out, text = sys.argv[1], sys.argv[2], sys.argv[3]
start = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
length = float(sys.argv[5]) if len(sys.argv) > 5 else 12.0
slow = float(sys.argv[6]) if len(sys.argv) > 6 else 1.25
xoff = int(os.environ.get("XOFF", "0"))
work = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_build", "single"); os.makedirs(work, exist_ok=True)
tf = os.path.join(work, os.path.basename(out) + ".txt"); open(tf, "w", encoding="utf-8").write(text.replace("|", "\n"))
FONT = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
vf = (f"setpts={slow}*PTS,crop=ih*9/16:ih:(iw-ih*9/16)/2+{xoff}:0,scale=1080:1920:flags=lanczos,fps=30,"
      "eq=contrast=1.18:brightness=-0.03:saturation=1.0,colorbalance=rs=-0.05:bs=0.07:rh=0.06:bh=-0.04,"
      "unsharp=5:5:0.9,vignette=PI/4.5,noise=alls=4:allf=t,"
      f"drawtext=fontfile={FONT}:textfile={tf}:fontsize=54:fontcolor=white:line_spacing=14:text_align=C:"
      "shadowcolor=black@0.75:shadowx=3:shadowy=3:x=(w-text_w)/2:y=h*0.2:alpha='min(1,t/0.6)',"
      f"fade=t=out:st={length - 0.4:.2f}:d=0.4,format=yuv420p")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{start:.2f}", "-i", clip, "-vf", vf, "-t", f"{length:.2f}", "-an",
                "-c:v", "libx264", "-preset", "slow", "-profile:v", "high", "-level", "4.1", "-b:v", "9M", "-maxrate", "11M",
                "-bufsize", "18M", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], check=True)
print("done", out)
