"""Generate character voices (Kokoro TTS), pitch them per character, and lip-sync them with Rhubarb.

Output: build/lines/<n>.wav and build/lines/<n>.json (mouth cues), cached by text+voice.
"""
import hashlib, json, os, subprocess, sys
import numpy as np
import soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "episode"))
from script import SCENES  # noqa: E402

# voice, speed, pitch ratio, gain
VOICES = {
    "marco":  ("am_fenrir", 1.02, 1.10, 1.0),
    "brocco": ("am_puck",   1.12, 1.22, 1.0),
    "poppy":  ("af_nova",   1.15, 1.30, 1.0),
    "lord":   ("bm_george", 0.95, 0.88, 1.0),
    "crumb1": ("am_echo",   1.15, 1.65, 0.9),
    "crumb2": ("am_liam",   1.15, 1.75, 0.9),
    "crumb3": ("am_puck",   1.15, 1.85, 0.9),
    "mayor":  ("bm_lewis",  0.98, 0.95, 1.0),
    "granny": ("bf_alice",  0.88, 1.05, 1.0),
    "chill":  ("am_onyx",   0.70, 0.92, 1.0),
    "eggs":   ("af_bella",  1.2,  1.35, 1.0),
    "grape":  ("af_jessica", 1.1, 1.4, 1.0),
}

LINES_DIR = os.path.join(ROOT, "build", "lines")
RHUBARB = os.path.join(ROOT, "tools", "Rhubarb-Lip-Sync-1.14.0-Linux", "rhubarb")


def main():
    from kokoro_onnx import Kokoro
    os.makedirs(LINES_DIR, exist_ok=True)
    k = Kokoro(os.path.join(ROOT, "models/kokoro-v1.0.onnx"), os.path.join(ROOT, "models/voices-v1.0.bin"))
    n = 0
    for sc in SCENES:
        for b in sc["beats"]:
            if b["type"] != "line":
                continue
            voice, speed, pitch, gain = VOICES[b["char"]]
            key = hashlib.md5(f"{b['char']}|{b['text']}|{voice}|{speed}|{pitch}".encode()).hexdigest()[:12]
            b["key"] = key
            wav = os.path.join(LINES_DIR, key + ".wav")
            cues = os.path.join(LINES_DIR, key + ".json")
            if not os.path.exists(wav):
                text = b["text"]
                if b["char"] == "eggs":
                    # several overlapping egg voices
                    parts = []
                    for v, p in [("af_bella", 1.35), ("af_sky", 1.5), ("am_puck", 1.6)]:
                        s, sr = k.create(text, voice=v, speed=speed, lang="en-us")
                        parts.append(pitch_shift(s, sr, p))
                    m = max(len(p) for p in parts)
                    mix = np.zeros(m + 4000)
                    for i, p in enumerate(parts):
                        mix[i * 2000:i * 2000 + len(p)] += p * 0.6
                    s = mix
                else:
                    s, sr = k.create(text, voice=voice, speed=speed, lang="en-us")
                    s = pitch_shift(s, sr, pitch)
                s = s / max(1e-6, np.abs(s).max()) * 0.9 * gain
                sf.write(wav, s, 24000, subtype="PCM_16")
            if not os.path.exists(cues):
                txt = os.path.join(LINES_DIR, key + ".txt")
                open(txt, "w").write(b["text"])
                subprocess.run([RHUBARB, "-f", "json", "-o", cues, "-d", txt, "--extendedShapes", "GHX",
                                "-r", "phonetic", "-q", wav], check=True)
            n += 1
    print("lines:", n)


def pitch_shift(s, sr, ratio):
    if abs(ratio - 1) < 1e-3:
        return s
    tmp_in = "/tmp/_ps_in.wav"
    tmp_out = "/tmp/_ps_out.wav"
    sf.write(tmp_in, s, sr)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp_in, "-af",
                    f"rubberband=pitch={ratio}:formant=preserved", "-ar", "24000", "-ac", "1", tmp_out], check=True)
    out, _ = sf.read(tmp_out)
    return out


if __name__ == "__main__":
    main()
