"""Hears every take: right words, American accent, the wanted style numbers. Prints them best first and writes chosen.json."""
import base64, difflib, json, os, subprocess, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np, act as A, listen, measure as M, record as R
GAP = "silenceremove=start_periods=1:start_threshold=-45dB,silenceremove=stop_periods=-1:stop_duration=0.11:stop_silence=0.11:stop_threshold=-38dB"
def one(j):
    sc, k = j; f = R.D / f"voice/en/x-{sc}-{k}.wav"
    if not f.exists(): return
    want = " ".join(x["en"] for x in A.P[sc]); t, _ = listen.times(f, "en"); ok = difflib.SequenceMatcher(None, R.bones(want), R.bones(t), False).ratio(); x = M.read(f, "loudnorm=I=-18," + GAP); wpm = len(want.split()) / (len(x) / 16000) * 60; m, s = M.swing(M.f0(x, 16000)[0]); acc = "-"
    if sc != "10n":
        mp = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ar", "24000", "-f", "mp3", "-"], capture_output=True, check=True).stdout; q = [dict(type="text", text='A casting check. JSON only: {"accent":"","conversational_1_10":0,"energy_1_10":0}'), dict(type="input_audio", input_audio=dict(data=base64.b64encode(mp).decode(), format="mp3"))]
        acc = json.load(urllib.request.urlopen(urllib.request.Request("https://api.openai.com/v1/chat/completions", json.dumps(dict(model="gpt-audio-1.5", modalities=["text"], temperature=0, messages=[dict(role="user", content=q)])).encode(), {"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"], "Content-Type": "application/json"}), timeout=60))["choices"][0]["message"]["content"]
    bad = 8 * (1 - ok) * 5 + abs(12 * np.log2(m / 172)) + abs(s - 12.5) * .4 * (sc != "10n") + 4 * ("ritish" in acc) + abs(wpm - 215) / 25 * (sc != "10n"); return sc, round(float(bad), 2), k, round(ok, 3), round(wpm), round(float(m)), round(float(s), 1), acc.replace("\n", " ")
if __name__ == "__main__":
    with ThreadPoolExecutor(8) as ex: r = sorted(x for x in ex.map(one, [(s, k) for s in A.P for k in range(8)]) if x)
    [print(*x) for x in r]; json.dump({s: next(x[2] for x in r if x[0] == s) for s in A.P}, open("chosen.json", "w"))
