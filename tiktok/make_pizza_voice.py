"""Generate a fluid, expressive male narration for the pizza story (run with _build/cb_venv/bin/python).

- reads the spoken lines from make_story_pizza.py
- groups lines into passages so the voice flows like a storyteller (instead of line by line)
- makes several takes per passage with Chatterbox Multilingual and keeps the best one,
  scored by a Whisper transcription against the expected text
- aligns every line on the final narration with word timestamps
Outputs _build/cb/narration.wav and _build/cb/narration.json (start/end of each line).
"""
import difflib, json, os, re, unicodedata, wave
import numpy as np
import torch, torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from faster_whisper import WhisperModel

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "_build", os.environ.get("VOICE_DIR", "cb")); os.makedirs(OUT, exist_ok=True)
REF = os.path.join(HERE, os.environ.get("VOICE_REF", "voice_ref_male_expressive.wav"))
GROUPS = json.loads(os.environ.get("GROUPS", "[[0, 1], [2, 3], [4, 5, 6], [7], [8, 9]]"))
TAKES, GAP = int(os.environ.get("TAKES", "3")), float(os.environ.get("VOICE_GAP", "0.35"))
EXAG, CFG, TEMP = (float(os.environ.get(k, d)) for k, d in (("EXAG", "0.7"), ("CFG", "0.35"), ("TEMP", "0.75")))

src = open(os.path.join(HERE, os.environ.get("SCRIPT_FILE", "make_story_pizza.py")), encoding="utf-8").read()
ns = {}
if "GAP = " in src: exec(src[src.index("SCRIPT = ["):src.index("GAP = ")], ns)
else:  # a stories/*.py data file
    exec(src, ns)
    if "GROUPS" in ns and not os.environ.get("GROUPS"): GROUPS = ns["GROUPS"]
LINES = [r[1] for r in ns["SCRIPT"]]

NUM = {"2008": "deux mille huit", "2009": "deux mille neuf", "2011": "deux mille onze", "27": "vingt-sept", "886 000": "huit cent quatre-vingt-six mille", "1 000 000": "un million", "2010": "deux mille dix", "2013": "deux mille treize", "8000": "huit mille", "8 000": "huit mille", "10": "dix", "3": "trois", "10000": "dix mille", "10 000": "dix mille", "22": "vingt-deux", "41": "quarante et un",
       "40": "quarante", "2": "deux", "4": "quatre"}
def norm(t):
    t = t.lower()
    for k, v in sorted(NUM.items(), key=lambda kv: -len(kv[0])): t = re.sub(rf"\b{k}\b", v, t)
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode()
    return re.findall(r"[a-z]+", t)

torch.set_num_threads(os.cpu_count() or 4)
ENGINE = os.environ.get("ENGINE", "chatterbox")
if ENGINE == "kyutai":   # Kyutai TTS 1.6B en_fr: much more natural French prosody
    from moshi.models.loaders import CheckpointInfo
    from moshi.models.tts import DEFAULT_DSM_TTS_REPO, TTSModel
    _ky = TTSModel.from_checkpoint_info(CheckpointInfo.from_hf_repo(DEFAULT_DSM_TTS_REPO), n_q=32, temp=TEMP, device=torch.device("cpu"))
    _cond = _ky.make_condition_attributes([_ky.get_voice_path(os.environ.get("KY_VOICE", "unmute-prod-website/fabieng-enhanced-v2.wav"))], cfg_coef=2.0)
    class _KyWrap:
        sr = _ky.mimi.sample_rate
        def generate(self, text, **kw):
            pcms = []
            def on_frame(frame):
                if (frame != -1).all():
                    pcms.append(np.clip(_ky.mimi.decode(frame[:, 1:, :]).cpu().numpy()[0, 0], -1, 1))
            with _ky.mimi.streaming(1):
                _ky.generate([_ky.prepare_script([text], padding_between=1)], [_cond], on_frame=on_frame)
            return torch.from_numpy(np.concatenate(pcms)).unsqueeze(0)
    tts = _KyWrap()
else:
    tts = ChatterboxMultilingualTTS.from_pretrained(device="cpu")
asr = WhisperModel("small", device="cpu", compute_type="int8")
SR = tts.sr

def to16k(a, sr):
    return np.interp(np.arange(0, len(a), sr / 16000), np.arange(len(a)), a).astype(np.float32)

def trim(a, thr=0.01):
    idx = np.where(np.abs(a) > thr)[0]
    return a[max(0, idx[0] - int(0.03 * SR)): idx[-1] + int(0.08 * SR)] if len(idx) else a

passages = []
for gi, g in enumerate(GROUPS):
    text = " ".join(LINES[i] for i in g)
    best = None
    for take in range(TAKES):
        f = os.path.join(OUT, f"p{gi}_t{take}.wav")
        if not os.path.exists(f):
            torch.manual_seed(100 * gi + take)
            wav = tts.generate(text, language_id="fr", audio_prompt_path=REF, exaggeration=EXAG, cfg_weight=CFG, temperature=TEMP)
            ta.save(f, wav, SR)
        a, sr = ta.load(f); a = a[0].numpy()
        segs, _ = asr.transcribe(to16k(a, sr), language="fr")
        heard = " ".join(s.text for s in segs)
        score = difflib.SequenceMatcher(None, norm(text), norm(heard)).ratio()
        dur = len(a) / sr
        print(f"passage {gi} take {take}: score {score:.3f}  {dur:.1f}s  | {heard.strip()}", flush=True)
        if best is None or score > best[0] + 0.01 or (abs(score - best[0]) <= 0.01 and dur < best[2]):
            best = (score, a, dur)
    passages.append(trim(best[1]))

# assemble the narration
lead = np.zeros(int(0.4 * SR), np.float32); gap = np.zeros(int(GAP * SR), np.float32)
narr = np.concatenate([lead] + sum([[p, gap] for p in passages], []) + [np.zeros(int(0.6 * SR), np.float32)])
with wave.open(os.path.join(OUT, "narration.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(narr, -1, 1) * 32767).astype(np.int16).tobytes())

# align each script line on the narration with word timestamps
segs, _ = asr.transcribe(to16k(narr, SR), language="fr", word_timestamps=True)
words = []
for s in segs:
    for w in s.words:
        for tok in norm(w.word): words.append((tok, w.start, w.end))
heard = [w[0] for w in words]
expected, owner = [], []
for li, l in enumerate(LINES):
    toks = norm(l); expected += toks; owner += [li] * len(toks)
sm = difflib.SequenceMatcher(None, expected, heard, autojunk=False)
times = [None] * len(expected)
for a0, b0, n in sm.get_matching_blocks():
    for k in range(n): times[a0 + k] = (words[b0 + k][1], words[b0 + k][2])
lines = []
for li in range(len(LINES)):
    ts = [times[k] for k in range(len(expected)) if owner[k] == li and times[k]]
    lines.append([ts[0][0], ts[-1][1]] if ts else None)
for li in range(len(lines)):  # fill gaps from neighbours if a line was not matched
    if lines[li] is None:
        prev = lines[li - 1][1] if li else 0.4
        nxt = next((l[0] for l in lines[li + 1:] if l), len(narr) / SR)
        lines[li] = [prev + 0.05, nxt - 0.05]
json.dump({"sr": SR, "duration": len(narr) / SR, "lines": lines}, open(os.path.join(OUT, "narration.json"), "w"), indent=1)
print("lines:", [[round(a, 2), round(b, 2)] for a, b in lines])
