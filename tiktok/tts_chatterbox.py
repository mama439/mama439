"""Fluid French TTS with Chatterbox Multilingual (MIT license), run inside _build/cb_venv.

Usage: cb_venv/bin/python tts_chatterbox.py <reference.wav> <out_dir> <text1> [<text2> ...]
Writes out_dir/c{i}.wav for each text. The reference clip sets the voice timbre (male voice).
"""
import os, sys
import torch, torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

torch.manual_seed(int(os.environ.get("SEED", "1234")))
ref, out_dir, texts = sys.argv[1], sys.argv[2], sys.argv[3:]
os.makedirs(out_dir, exist_ok=True)
torch.set_num_threads(os.cpu_count() or 4)
model = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
for i, t in enumerate(texts):
    out = os.path.join(out_dir, f"c{i}.wav")
    if os.path.exists(out):
        continue
    wav = model.generate(t, language_id="fr", audio_prompt_path=ref,
                         exaggeration=float(os.environ.get("EXAG", "0.55")), cfg_weight=float(os.environ.get("CFG", "0.45")),
                         temperature=float(os.environ.get("TEMP", "0.7")))
    ta.save(out, wav, model.sr)
    print("ok", i, flush=True)
