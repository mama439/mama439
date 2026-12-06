"""French TTS with Kyutai TTS 1.6B en_fr (CC-BY-4.0 model; voices from kyutai/tts-voices, e.g. CC0 voice
donations). Run with _build/cb_venv/bin/python.
Usage: tts_kyutai.py <voice path in kyutai/tts-voices> <out.wav> <text>   (or several "out|text" pairs via --batch file)
"""
import os, sys, time
import numpy as np, torch, soundfile as sf
from moshi.models.loaders import CheckpointInfo
from moshi.models.tts import DEFAULT_DSM_TTS_REPO, TTSModel

torch.set_num_threads(os.cpu_count() or 4)
voice = sys.argv[1]
jobs = [(sys.argv[2], sys.argv[3])] if sys.argv[2] != "--batch" else [l.rstrip("\n").split("|", 1) for l in open(sys.argv[3], encoding="utf-8") if "|" in l]
info = CheckpointInfo.from_hf_repo(DEFAULT_DSM_TTS_REPO)
tts = TTSModel.from_checkpoint_info(info, n_q=32, temp=float(os.environ.get("TEMP", "0.6")), device=torch.device("cpu"))
cond = tts.make_condition_attributes([tts.get_voice_path(voice)], cfg_coef=float(os.environ.get("CFG", "2.0")))
for out, text in jobs:
    if os.path.exists(out): continue
    t = time.time(); pcms = []
    def on_frame(frame):
        if (frame != -1).all():
            pcm = tts.mimi.decode(frame[:, 1:, :]).cpu().numpy()
            pcms.append(np.clip(pcm[0, 0], -1, 1))
    entries = tts.prepare_script([text], padding_between=1)
    with tts.mimi.streaming(1):
        tts.generate([entries], [cond], on_frame=on_frame)
    audio = np.concatenate(pcms, axis=-1)
    sf.write(out, audio, tts.mimi.sample_rate)
    print(f"ok {out} {len(audio) / tts.mimi.sample_rate:.1f}s in {time.time() - t:.0f}s", flush=True)
