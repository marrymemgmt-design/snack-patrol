# Snack Patrol

Original 2D kids cartoon (ages 4–8). Three tiny food heroes (Marco Meatball, Brocco and Poppy Popcorn) guard the Fridge Kingdom from the Leftover Lord.

Show bible and pilot script: https://claude.ai/artifact/Kz7is6aY7EPdUWmqDnoN2V

## How an episode is built

Everything is code, so it costs nothing per episode:

| Step | Tool | File |
|---|---|---|
| Screenplay as data (lines, actions, camera, effects) | Python | `episode/script.py` |
| Character voices | [Kokoro](https://github.com/hexgrad/kokoro) TTS + ffmpeg rubberband pitch | `episode/build_voices.py` |
| Lip sync | [Rhubarb Lip Sync](https://github.com/DanielSWolf/rhubarb-lip-sync) | `episode/build_voices.py` |
| Timing, fitted to exactly 10:00 | Python | `episode/build_timeline.py` |
| Music + sound effects (synthesized) + mix | numpy | `episode/mix.py` |
| Characters, sets, animation, render | [Remotion](https://github.com/remotion-dev/remotion) (React/SVG) | `video/src/` |

## Rebuild

```bash
python3 -m venv .venv && .venv/bin/pip install kokoro-onnx soundfile numpy
# models: kokoro-v1.0.onnx + voices-v1.0.bin from github.com/thewh1teagle/kokoro-onnx releases -> models/
# rhubarb: Linux release zip from github.com/DanielSWolf/rhubarb-lip-sync -> tools/
.venv/bin/python episode/build_voices.py
.venv/bin/python episode/build_timeline.py
.venv/bin/python episode/mix.py
cd video && npm install && npx remotion render src/index.ts Episode out.mp4
```

To use real voice recordings instead of AI voices, drop WAVs into `build/lines/` with the same file names and rerun the last three steps.
