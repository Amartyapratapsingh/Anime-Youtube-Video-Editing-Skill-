"""The narrator: a quick, friendly, slightly wry fan with steady energy, acted by a stock voice. act.py -> voice/en/x-SECTION-N.wav"""
import base64, json, os, subprocess, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
import record as R
S = R.script(); P = {"10" + p: L for p, L in R.parts("10", [x for x in S if x["sc"] == "10"])}
SYS = "ACCENT: General American, from California, in every word (rhotic R's, flat A in 'after' and 'man', 'idol' with a soft D). Never British. You narrate a popular anime countdown channel on YouTube. You are an American man in your late twenties with a natural, medium-pitched voice, talking close to the microphone. Speak FAST, about 220 words a minute, and run each sentence straight into the next with no gaps. You are sharp, confident and driving: a storyteller who knows a great secret about every show and cannot wait to get to the twist. Hit the one key word of each sentence hard, then land the end of the sentence firmly, going down. Keep the energy up from the first word to the last. It is quick, friendly and slightly wry, one fan talking to another, NOT an advert, NOT sing-song, NOT shouting, no laughing, no fake surprise. Read ONLY the script, word for word, once. Tamon is TAH-mohn, Utage is oo-TAH-gay."
def go(j):
    sc, k = j; o = R.D / f"voice/en/x-{sc}-{k}.wav"
    if o.exists(): return
    b = dict(model="gpt-audio-1.5", modalities=["text", "audio"], audio=dict(voice="ballad", format="wav"), temperature=1.0, messages=[dict(role="system", content=SYS), dict(role="user", content="Script:\n\n" + " ".join(x["en"] for x in P[sc]))])
    for i in range(4):
        try: m = json.load(urllib.request.urlopen(urllib.request.Request("https://api.openai.com/v1/chat/completions", json.dumps(b).encode(), {"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"], "Content-Type": "application/json"}), timeout=60))["choices"][0]["message"]; break
        except OSError: time.sleep(3 + 3 * i)
    else: return
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "-", "-ac", "1", "-ar", "48000", "-c:a", "pcm_s16le", str(o)], input=base64.b64decode(m["audio"]["data"]), check=True)
if __name__ == "__main__":
    with ThreadPoolExecutor(16) as ex: list(ex.map(go, [(s, k) for s in P for k in range(8)]))
