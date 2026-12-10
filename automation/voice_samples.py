"""Crea campioni di voce in samples/ per scegliere il narratore (workflow 'Campioni voce')."""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import render

TEXT = ("One letter could take my daughter away. I'm Dre. Thirty-eight. Single dad. "
        "Forty dollars. That's everything I have. But I'm not giving up on my little girl.")
VOICES = [
    ("1-kokoro-onyx-deep", render._kokoro, {"kokoro_voice": "am_onyx", "kokoro_speed": 1.0}),
    ("2-kokoro-michael-warm", render._kokoro, {"kokoro_voice": "am_michael", "kokoro_speed": 1.0}),
    ("3-kokoro-fenrir-natural", render._kokoro, {"kokoro_voice": "am_fenrir", "kokoro_speed": 1.0}),
    ("4-edge-andrew-warm", render._edge, {"voice": "en-US-AndrewNeural", "voice_rate": "-5%"}),
    ("5-edge-christopher-deep", render._edge, {"voice": "en-US-ChristopherNeural", "voice_rate": "-5%"}),
    ("6-edge-brian-casual", render._edge, {"voice": "en-US-BrianNeural", "voice_rate": "-5%"}),
]
import json
if len(sys.argv) > 1 and sys.argv[1] == "eleven":
    v = json.load(open("config.json"))["voice"]
    VOICES = [("0-elevenlabs-test", render._eleven, v)]
os.makedirs("samples", exist_ok=True)
for name, fn, ep in VOICES:
    try:
        p = fn(TEXT, ep, f"/tmp/{name}")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-ar", "44100", "-b:a", "128k",
                        f"samples/{name}.mp3"], check=True)
        print("OK", name)
    except Exception as e:  # noqa: BLE001
        print("FAIL", name, type(e).__name__, str(e)[:150])
