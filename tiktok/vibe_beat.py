"""Phonk beat generator (cowbell melody, 808, kick, clap, hats) shared by the vibe videos."""
import wave
import numpy as np

def make_beat(path, bpm=130, beats=28, intro=4, sr=44100, seed=3):
    rng = np.random.default_rng(seed); beat = 60 / bpm
    out = np.zeros(int(beats * beat * sr) + sr, np.float32)
    def add(at, sig, g=1.0):
        o = int(at * sr); seg = out[o:o + len(sig)]; seg += sig[:len(seg)] * g
    env = lambda L, dec: np.exp(-np.arange(L) / sr * dec)
    def cowbell(f, L=0.2):
        n = int(L * sr); x = np.arange(n) / sr
        s = np.sign(np.sin(2 * np.pi * f * x)) * 0.5 + np.sign(np.sin(2 * np.pi * f * 1.48 * x)) * 0.5
        return np.tanh(s * env(n, 14) * 1.5) * 0.5
    def kick():
        n = int(0.3 * sr); x = np.arange(n) / sr
        return np.tanh(np.sin(2 * np.pi * (42 + 120 * np.exp(-x * 35)) * x) * env(n, 10) * 3)
    def b808(f, L):
        n = int(L * sr); x = np.arange(n) / sr
        return np.tanh(np.sin(2 * np.pi * np.cumsum(f * (1 + 0.5 * np.exp(-x * 20))) / sr) * env(n, 2.2) * 4) * 0.7
    clap = lambda: rng.standard_normal(int(0.18 * sr)).astype(np.float32) * env(int(0.18 * sr), 24) * 0.5
    hat = lambda: rng.standard_normal(int(0.035 * sr)).astype(np.float32) * env(int(0.035 * sr), 130) * 0.25
    mel = [659, 0, 784, 659, 0, 587, 659, 0, 523, 0, 587, 523, 0, 494, 523, 0]
    bass = [82.4, 82.4, 73.4, 65.4]
    for b in range(beats):
        t = b * beat
        if b >= intro:
            if b % 4 in (0, 2) or b % 8 == 7: add(t, kick(), 0.9)
            if b % 2 == 1: add(t, clap(), 0.6)
            if b % 4 == 0: add(t, b808(bass[(b // 4) % 4], beat * 4), 0.8)
            for h in range(4): add(t + h * beat / 4, hat(), 0.6 if h % 2 else 1)
            if b >= beats - 4:  # hat roll for the finale
                for h in range(8): add(t + h * beat / 8, hat(), 0.5)
        for st in range(2):
            f = mel[(b * 2 + st) % 16]
            if f: add(t + st * beat / 2, cowbell(f), 0.5 if b < intro else 0.42)
    out = out[:int(beats * beat * sr)]
    out = np.tanh(out * 1.2); out /= np.abs(out).max() * 1.05
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.stack([out, out], 1) * 32767).astype(np.int16).tobytes())
