"""Types a recording back with the time of every word (OpenAI whisper), and lines those times up with our script."""
import json, os, re, subprocess, wave
import numpy as np
def times(wav, lang):
    r = subprocess.run(["curl", "-sS", "--retry", "3", "https://api.openai.com/v1/audio/transcriptions", "-H", "@-", "--form-string", "model=whisper-1", "--form-string", f"language={lang}", "--form-string", "response_format=verbose_json", "--form-string", "timestamp_granularities[]=word", "-F", f"file=@{wav}"], input=f"Authorization: Bearer {os.environ['OPENAI_API_KEY']}", capture_output=True, text=True); j = json.loads(r.stdout)
    if "words" not in j: raise RuntimeError(str(j.get("error", j))[:200])
    return j["text"], [(w["word"], w["start"], w["end"]) for w in j["words"]]
def load(wav): w = wave.open(str(wav)); return np.frombuffer(w.readframes(10 ** 9), np.int16).astype(float) / 32768, w.getframerate()
def fit(words, heard, dur):
    """Give our own words the times the listener found, even if it spelled some differently."""
    if len(heard) == len(words): return [(w, a, b) for w, (_, a, b) in zip(words, heard)]
    size = lambda s: max(1, len(re.sub(r"\W", "", s))); H = np.cumsum([0] + [size(w) for w, *_ in heard]); W = np.cumsum([0] + [size(w) for w in words]); xs, ts = [], []
    for i, (_, a, b) in enumerate(heard): xs += [H[i] / H[-1] + 1e-6, H[i + 1] / H[-1] - 1e-6]; ts += [a, b]
    return [(w, float(np.interp(W[i] / W[-1] + 2e-6, xs, ts)), float(np.interp(W[i + 1] / W[-1] - 2e-6, xs, ts))) for i, w in enumerate(words)]
