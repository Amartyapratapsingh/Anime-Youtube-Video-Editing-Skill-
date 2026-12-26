"""The same narrator voice acted by a second model. act.py -> voice/en/x-SECTION-N.wav"""
import base64, json, os, subprocess, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
import record as R
S = R.script(); P = {"10" + p: L for p, L in R.parts("10", [x for x in S if x["sc"] == "10"])}
SYS = "You are the narrator of a hugely popular anime countdown channel on YouTube: a hyped American guy in his twenties. Energy ten out of ten from the first word to the last: loud, bright, fast (about 215 words a minute), a big smile, punching every important word, pitch jumping up on the exciting words, almost no pauses. Genuine excitement, like telling your best friend about the coolest thing you saw today. Natural and human, never an advert voice, never laughing, never calm. Read ONLY the given script, word for word, once. No introduction and no comments. Tamon is TAH-mohn, Utage is oo-TAH-gay."
def go(j):
    sc, k = j; o = R.D / f"voice/en/x-{sc}-{k}.wav"
    if o.exists(): return
    b = dict(model="gpt-audio-1.5", modalities=["text", "audio"], audio=dict(voice="verse", format="wav"), temperature=1.0, messages=[dict(role="system", content=SYS), dict(role="user", content="Script:\n\n" + "\n\n".join(x["en"] for x in P[sc]))])
    for i in range(4):
        try: m = json.load(urllib.request.urlopen(urllib.request.Request("https://api.openai.com/v1/chat/completions", json.dumps(b).encode(), {"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"], "Content-Type": "application/json"}), timeout=90))["choices"][0]["message"]; break
        except (urllib.error.HTTPError, OSError): time.sleep(4 + 4 * i)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "-", "-af", "silenceremove=start_periods=1:start_threshold=-45dB,silenceremove=stop_periods=-1:stop_duration=0.17:stop_silence=0.17:stop_threshold=-40dB,atempo=1.06,highpass=70,loudnorm=I=-16:TP=-2:LRA=9,apad=pad_dur=0.25,aresample=48000", "-ac", "1", "-c:a", "pcm_s16le", str(o)], input=base64.b64decode(m["audio"]["data"]), check=True)
if __name__ == "__main__":
    with ThreadPoolExecutor(9) as ex: list(ex.map(go, [(s, k) for s in ("10", "10b", "10c") for k in range(6)]))
