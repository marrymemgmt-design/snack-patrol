"""Turn the screenplay + voice lines into a frame-accurate timeline for Remotion.

Writes video/public/timeline.json and copies voice files into video/public/lines/.
The episode is fitted to exactly TARGET seconds by stretching comedic pauses.
"""
import hashlib, json, os, shutil, sys
import soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "episode"))
from script import SCENES  # noqa: E402

FPS = 30
TARGET = 600.0
LINES_DIR = os.path.join(ROOT, "build", "lines")
PUB = os.path.join(ROOT, "video", "public")


def key_for(b):
    from build_voices import VOICES
    voice, speed, pitch, gain = VOICES[b["char"]]
    return hashlib.md5(f"{b['char']}|{b['text']}|{voice}|{speed}|{pitch}".encode()).hexdigest()[:12]


def raw_total():
    tot = 0
    for sc in SCENES:
        for b in sc["beats"]:
            if b["type"] == "line":
                k = key_for(b)
                b["key"] = k
                info = sf.info(os.path.join(LINES_DIR, k + ".wav"))
                b["audio"] = info.frames / info.samplerate
                tot += b["pre"] + b["audio"] + b["post"]
            else:
                tot += b["dur"]
    return tot


BUMPER = 1.35


def main():
    for sc in SCENES:
        if sc.get("bumper"):
            sc["beats"].insert(0, dict(type="act", dur=BUMPER, sfx="whoosh", fx="bumper", cam=None, t=0.3, pow=None, chars={}))
    tot = raw_total()
    print(f"raw length: {tot:.1f}s")
    extra = TARGET - tot
    # stretch: spread extra over line pauses and slower act beats (>=1s), proportionally
    lines = [b for sc in SCENES for b in sc["beats"] if b["type"] == "line"]
    acts = [b for sc in SCENES for b in sc["beats"] if b["type"] == "act" and b["dur"] >= 1.0]
    weight = len(lines) * 1.0 + sum(b["dur"] for b in acts) * 0.5
    if extra > 0:
        per = extra / weight
        for b in lines:
            b["post"] += per * 1.0
        for b in acts:
            b["dur"] += per * 0.5 * b["dur"]
    elif extra < 0:
        raise SystemExit(f"episode too long by {-extra:.1f}s")

    os.makedirs(os.path.join(PUB, "lines"), exist_ok=True)
    out_scenes = []
    frame = 0
    for sc in SCENES:
        start = frame
        beats = []
        for b in sc["beats"]:
            if b["type"] == "line":
                d = b["pre"] + b["audio"] + b["post"]
                f0 = frame
                f1 = round((frame / FPS + d) * FPS)
                cues = json.load(open(os.path.join(LINES_DIR, b["key"] + ".json")))["mouthCues"]
                shutil.copy(os.path.join(LINES_DIR, b["key"] + ".wav"), os.path.join(PUB, "lines", b["key"] + ".wav"))
                beats.append(dict(type="line", char=b["char"], text=b["text"], f0=f0, f1=f1,
                                  audio0=f0 + round(b["pre"] * FPS), key=b["key"],
                                  cues=[[c["start"], c["end"], c["value"]] for c in cues],
                                  chars=b["chars"], sfx=b["sfx"], fx=b["fx"], cam=b["cam"], t=0.3))
            else:
                f0 = frame
                f1 = round((frame / FPS + b["dur"]) * FPS)
                beats.append(dict(type="act", f0=f0, f1=f1, chars=b["chars"], sfx=b["sfx"], fx=b["fx"],
                                  cam=b["cam"], t=b["t"], pow=b.get("pow")))
            frame = f1
        out_scenes.append(dict(id=sc["id"], bg=sc["bg"], light=sc["light"], cast=sc["cast"], cam=sc["cam"],
                               music=sc["music"], f0=start, f1=frame, beats=beats))
    total_frames = round(TARGET * FPS)
    out_scenes[-1]["f1"] = total_frames
    out_scenes[-1]["beats"][-1]["f1"] = total_frames
    json.dump(dict(fps=FPS, frames=total_frames, scenes=out_scenes), open(os.path.join(PUB, "timeline.json"), "w"))
    print(f"frames: {total_frames}  (from {frame} before final fit), scenes: {len(out_scenes)}")


if __name__ == "__main__":
    main()
