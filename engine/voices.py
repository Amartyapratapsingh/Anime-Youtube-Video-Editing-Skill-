"""Speaks a text. Default: OpenAI, for every language. To use another voice service, put a my_voice.py next to this file with
    def say(lang, text, how): return audio_bytes   # or None to use OpenAI for that language
my_voice.py is in .gitignore, so your service and keys stay yours."""
import json, os, time, urllib.error, urllib.request
import show as V
try: import my_voice
except ModuleNotFoundError as e:
    if e.name != "my_voice": raise
    my_voice = None
def say(lang, text, how):
    if my_voice and (b := my_voice.say(lang, text, how)): return b
    b = json.dumps(dict(model="gpt-4o-mini-tts-2025-12-15", voice=V.VOICE[lang]["voice"], input=text, instructions=how, response_format="wav")).encode()
    for i in range(6):
        try: return urllib.request.urlopen(urllib.request.Request("https://api.openai.com/v1/audio/speech", b, {"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"], "Content-Type": "application/json"}), timeout=120).read()
        except (urllib.error.HTTPError, OSError) as e:
            if i == 5 or getattr(e, "code", 500) in (400, 401, 403): raise
            time.sleep(3 + 4 * i)
