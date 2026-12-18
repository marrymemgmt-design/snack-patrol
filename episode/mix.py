"""Build the full episode soundtrack: dialogue + synthesized SFX + synthesized music, ducked under speech.

Reads video/public/timeline.json, writes video/public/mix.wav (48 kHz stereo).
"""
import json, os, sys
import numpy as np
import soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "video", "public")
SR = 48000
rng = np.random.default_rng(7)


class Snd(np.ndarray):
    """Audio array whose + pads the shorter operand with silence."""
    def __add__(self, o):
        if isinstance(o, np.ndarray) and o.ndim == 1 and len(o) != len(self):
            n = max(len(self), len(o))
            a = np.zeros(n); a[:len(self)] = self
            b = np.zeros(n); b[:len(o)] = o
            return (a + b).view(Snd)
        return np.ndarray.__add__(self, o)
    __radd__ = __add__


def addat(out, st, s):
    if st >= len(out):
        return
    e = min(len(out), st + len(s))
    out[st:e] += s[: e - st]


def t_(d):
    return np.arange(int(d * SR)) / SR


def env(n, a=0.005, r=0.1, total=None):
    total = total or n / SR
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4))
    return e


def tone(f, d, kind="sine", a=0.005, r=0.2):
    t = t_(d)
    ph = 2 * np.pi * np.cumsum(np.broadcast_to(f, t.shape) if np.ndim(f) else np.full(t.shape, f)) / SR
    if kind == "sine":
        w = np.sin(ph)
    elif kind == "square":
        w = np.sign(np.sin(ph)) * 0.5
    elif kind == "tri":
        w = 2 / np.pi * np.arcsin(np.sin(ph))
    elif kind == "saw":
        w = 2 * ((ph / (2 * np.pi)) % 1) - 1
        w *= 0.5
    else:
        w = np.sin(ph)
    return (w * env(len(t), a, r)).view(Snd)


def noise(d, r=0.1, a=0.002, color="white"):
    n = rng.standard_normal(int(d * SR))
    if color == "pink":
        n = np.convolve(n, np.ones(8) / 8, mode="same")
    if color == "low":
        n = np.convolve(n, np.ones(60) / 60, mode="same") * 4
    return (n * env(len(n), a, r)).view(Snd)


def sweep(f0, f1, d, kind="sine", r=None):
    t = t_(d)
    f = f0 * (f1 / f0) ** (t / d)
    return tone(f, d, kind, a=0.003, r=r or d)


# ---------------------------------------------------------------- SFX library
def sfx(name):
    if not name:
        return None
    n = name
    if n in ("pop", "pop_small"):
        return sweep(900, 300, 0.09, "sine") * 0.8 + noise(0.03, 0.01) * 0.3
    if n == "pop_big":
        return sweep(1200, 180, 0.25, "sine") + noise(0.08, 0.03) * 0.5
    if n == "fanfare":
        parts = [tone(f, d, "square", r=0.1) * 0.45 for f, d in ((523, 0.14), (659, 0.14), (784, 0.14), (1047, 0.5))]
        return np.concatenate(parts)
    if n == "roll":
        t = t_(1.0)
        return noise(1.0, 0.3, a=0.1, color="low") * 0.6 * (0.7 + 0.3 * np.sin(2 * np.pi * 14 * t))
    if n == "thunder":
        return noise(1.6, 1.1, a=0.01, color="low") * 1.0 + noise(0.25, 0.2) * 0.4
    if n in ("boing", "boing_soft"):
        t = t_(0.45)
        f = 220 + 160 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 5)
        return tone(f, 0.45, "sine", r=0.3) * (0.5 if n == "boing_soft" else 0.8)
    if n == "bonk":
        return tone(320, 0.18, "tri", r=0.06) + noise(0.05, 0.02) * 0.4
    if n == "crash":
        return noise(0.7, 0.25) * 0.8 + tone(140, 0.4, "square", r=0.15) * 0.4
    if n in ("whoosh", "whoosh_up", "whoosh_soft", "slowmo_whoosh"):
        d = 1.2 if n == "slowmo_whoosh" else 0.45
        nn = noise(d, d * 0.6, a=d * 0.4, color="pink")
        return nn * (0.4 if n == "whoosh_soft" else 0.7)
    if n == "door_seal":
        return np.concatenate([noise(0.12, 0.05, color="low") * 0.9, tone(60, 0.8, "sine", a=0.2, r=0.6) * 0.5])
    if n == "door_close":
        return noise(0.25, 0.06, color="low") * 1.2 + tone(70, 0.3, "sine", r=0.1) * 0.6
    if n == "fridge_hum":
        t = t_(1.4)
        return np.sin(2 * np.pi * 60 * t) * 0.15 * np.minimum(1, t * 3)
    if n == "grab":
        return noise(0.12, 0.04, color="pink") * 0.6
    if n == "tension":
        t = t_(1.2)
        return np.sin(2 * np.pi * (300 + 200 * t) * t) * 0.15 * np.minimum(1, t * 2)
    if n in ("splat", "splat_small", "squelch", "squirt"):
        d = 0.35 if n == "splat" else 0.22
        return (noise(d, d * 0.4, color="low") * 0.8 + sweep(300, 90, d, "sine") * 0.4) * (0.6 if n != "splat" else 1)
    if n == "record_scratch":
        return sweep(1500, 200, 0.3, "saw") * 0.4 + noise(0.3, 0.1) * 0.3
    if n == "fall_whistle":
        return sweep(1600, 400, 1.2, "sine", r=2.0) * 0.4
    if n in ("snow_thud", "soft_land", "plop"):
        return noise(0.2, 0.06, color="low") * 0.8 + tone(120, 0.15, "sine", r=0.06) * 0.4
    if n == "freeze_zap":
        return sweep(2000, 4000, 0.5, "tri") * 0.25 + noise(0.5, 0.3) * 0.15
    if n == "slide":
        return noise(1.4, 1.0, a=0.1, color="pink") * 0.25
    if n in ("tinker",):
        out = np.zeros(int(1.4 * SR))
        for i in range(6):
            s = tone(1800 + 300 * (i % 3), 0.08, "tri", r=0.04) * 0.4
            st = int(i * 0.22 * SR)
            addat(out, st, s)
        return out
    if n == "stretch":
        return sweep(200, 600, 0.4, "saw") * 0.15
    if n in ("snap", "twang"):
        t = t_(0.5)
        return np.sin(2 * np.pi * 110 * t) * np.exp(-t * 8) * 0.7 + noise(0.05, 0.02) * 0.4
    if n == "thunk":
        return tone(180, 0.15, "sine", r=0.05) + noise(0.05, 0.02) * 0.3
    if n in ("reel",):
        out = np.zeros(int(1.4 * SR))
        for i in range(14):
            s = noise(0.02, 0.01) * 0.3
            st = int(i * 0.1 * SR)
            addat(out, st, s)
        return out
    if n == "bowling":
        return noise(0.6, 0.2) * 0.8 + tone(90, 0.5, "square", r=0.2) * 0.3
    if n in ("ding", "idea_ding"):
        return tone(1760, 0.8, "sine", r=0.35) * 0.4 + tone(2637, 0.8, "sine", r=0.25) * 0.2
    if n in ("cheer", "kids_cheer_near", "kids_cheer_far"):
        d = 2.0
        c = noise(d, d * 0.6, a=0.15, color="pink") * 0.35
        for i in range(10):
            c += sweep(400 + rng.random() * 400, 700 + rng.random() * 500, d, "tri", r=d * 0.5) * 0.04
        return c * (0.4 if n == "kids_cheer_far" else 1)
    if n in ("clap_polite",):
        out = np.zeros(int(1.8 * SR))
        for i in range(24):
            s = noise(0.03, 0.01) * 0.25
            st = int(rng.random() * 1.7 * SR)
            addat(out, st, s)
        return out
    if n in ("sneak", "scurry", "march", "cane_taps"):
        out = np.zeros(int(1.5 * SR))
        step = {"sneak": 0.3, "scurry": 0.08, "march": 0.25, "cane_taps": 0.45}[n]
        k = 0
        while k * step < 1.4:
            s = tone(500 if n != "march" else 150, 0.05, "tri", r=0.02) * 0.25
            st = int(k * step * SR)
            addat(out, st, s)
            k += 1
        return out
    if n in ("spooky", "rise"):
        t = t_(1.6)
        return (np.sin(2 * np.pi * 110 * t) + np.sin(2 * np.pi * 116 * t)) * 0.12 * np.minimum(1, t) + sweep(80, 160, 1.6, "saw") * 0.1
    if n in ("hero_sting", "power_up"):
        out = np.zeros(int(1.0 * SR))
        for i, f in enumerate([523, 659, 784, 1047]):
            s = tone(f, 0.5, "square", r=0.25) * 0.18
            st = int(i * 0.08 * SR)
            addat(out, st, s)
        return out
    if n == "cricket":
        out = np.zeros(int(1.4 * SR))
        for i in range(4):
            s = tone(4200, 0.12, "sine", r=0.05) * 0.12 * (np.sin(2 * np.pi * 40 * t_(0.12)) > 0)
            st = int(i * 0.35 * SR)
            addat(out, st, s)
        return out
    if n in ("cork_pop",):
        return sweep(700, 200, 0.12, "sine") + noise(0.05, 0.02) * 0.6
    if n in ("inflate",):
        return noise(1.6, 1.2, a=0.6, color="pink") * 0.2 + sweep(200, 400, 1.6, "sine") * 0.08
    if n in ("deflate",):
        t = t_(1.3)
        return np.sign(np.sin(2 * np.pi * (300 + 150 * np.sin(2 * np.pi * 7 * t)) * t)) * 0.12 * np.exp(-t)
    if n in ("float", "bubbles", "wind"):
        return noise(1.8, 1.5, a=0.5, color="pink") * 0.12
    if n in ("scrape",):
        return noise(2.0, 1.5, a=0.2, color="low") * 0.35
    if n in ("party_horn",):
        return tone(440, 0.6, "saw", a=0.02, r=0.5) * 0.3 + tone(445, 0.6, "saw", a=0.02, r=0.5) * 0.3
    if n in ("sniffle",):
        return noise(0.25, 0.1, a=0.05, color="pink") * 0.3
    if n in ("aww",):
        return sweep(500, 380, 1.2, "tri", r=1.0) * 0.15
    if n in ("sticky_note",):
        return noise(0.15, 0.05) * 0.3
    if n in ("peas_scatter",):
        out = np.zeros(int(0.8 * SR))
        for i in range(20):
            s = tone(600 + rng.random() * 900, 0.05, "tri", r=0.02) * 0.2
            st = int(rng.random() * 0.7 * SR)
            addat(out, st, s)
        return out
    if n in ("snore",):
        return noise(1.0, 0.6, a=0.4, color="low") * 0.2
    if n == "squeak":
        return sweep(1200, 1800, 0.15, "sine") * 0.3
    if n in ("hq_beeps",):
        out = np.zeros(int(1.0 * SR))
        for i, f in enumerate([880, 1320, 990]):
            s = tone(f, 0.08, "square", r=0.03) * 0.12
            st = int(i * 0.2 * SR)
            addat(out, st, s)
        return out
    if n == "human_cake_call":
        return None
    return tone(660, 0.08, "sine", r=0.04) * 0.2


# ---------------------------------------------------------------- music
NOTE = lambda m: 440 * 2 ** ((m - 69) / 12)

STYLES = {
    # bpm, root midi, mode, progression (scale degrees), lead wave, vol, drums
    "theme": (140, 60, "major", [1, 5, 6, 4], "square", 0.22, "full"),
    "theme_soft": (110, 60, "major", [1, 4, 5, 1], "tri", 0.16, "light"),
    "sneaky": (100, 57, "minor", [1, 1, 4, 5], "pluck", 0.14, "light"),
    "hq": (112, 62, "major", [1, 6, 4, 5], "tri", 0.13, "light"),
    "pomp": (96, 58, "major", [1, 4, 5, 1], "square", 0.13, "march"),
    "villain": (84, 50, "minor", [1, 6, 7, 5], "saw", 0.14, "slow"),
    "action": (158, 57, "minor", [1, 6, 7, 5], "square", 0.15, "full"),
    "icy": (90, 64, "major", [1, 4, 6, 5], "bell", 0.12, "none"),
    "tinker": (120, 65, "major", [1, 2, 5, 1], "pluck", 0.13, "light"),
    "tense": (120, 52, "minor", [1, 1, 6, 5], "saw", 0.13, "pulse"),
    "heroic": (132, 60, "major", [1, 5, 6, 4], "square", 0.16, "full"),
    "sad": (70, 57, "minor", [1, 6, 3, 7], "tri", 0.13, "none"),
    "party": (126, 62, "major", [1, 5, 6, 4], "square", 0.17, "full"),
    "party_soft": (120, 62, "major", [1, 4, 5, 1], "tri", 0.13, "light"),
}
SCALES = {"major": [0, 2, 4, 5, 7, 9, 11], "minor": [0, 2, 3, 5, 7, 8, 10]}


def inst(f, d, kind):
    if kind == "pluck":
        return tone(f, d, "tri", r=0.12)
    if kind == "bell":
        return tone(f, d, "sine", r=0.6) * 0.7 + tone(f * 2.76, d, "sine", r=0.2) * 0.2
    return tone(f, d, kind, a=0.01, r=d * 0.6)


def music_bed(style, dur, seed):
    bpm, root, mode, prog, lead, vol, drums = STYLES[style]
    r = np.random.default_rng(seed)
    beat = 60 / bpm
    out = np.zeros(int(dur * SR) + SR)
    sc = SCALES[mode]
    bars = int(dur / (beat * 4)) + 1
    # a melody motif per style, repeated with variation
    motif = [r.integers(0, 7) for _ in range(8)]
    for bar in range(bars):
        deg = prog[bar % len(prog)] - 1
        t0 = bar * beat * 4
        chord = [root + sc[(deg + k) % 7] + 12 * ((deg + k) // 7) for k in (0, 2, 4)]
        # pad / chord stabs
        for k in range(4):
            st = int((t0 + k * beat) * SR)
            for m in chord:
                s = inst(NOTE(m), beat * 0.9, "tri" if lead != "bell" else "bell") * 0.10
                addat(out, st, s)
            # bass
            b = tone(NOTE(chord[0] - 24 + (7 if k == 2 else 0)), beat * 0.8, "tri", r=beat * 0.5) * 0.35
            addat(out, st, b)
        # melody (8th notes, every other bar busier)
        if lead != "none":
            for i in range(8):
                if (bar % 2 == 1) and i % 2 == 1:
                    continue
                if r.random() < 0.2:
                    continue
                d = motif[(i + bar) % 8]
                m = root + 12 + sc[(deg + d) % 7]
                st = int((t0 + i * beat / 2) * SR)
                s = inst(NOTE(m), beat * 0.45, lead) * 0.16
                addat(out, st, s)
        # drums
        for k in range(4):
            st = int((t0 + k * beat) * SR)
            if drums in ("full", "march", "pulse", "light", "slow"):
                if drums == "full" or (drums == "march" and k % 2 == 0) or (drums == "pulse") or (drums == "slow" and k == 0) or (drums == "light" and k % 2 == 0):
                    kick = sweep(150, 45, 0.18, "sine") * (0.5 if drums != "light" else 0.3)
                    addat(out, st, kick)
                if drums in ("full", "march") and k % 2 == 1:
                    sn = noise(0.15, 0.05) * 0.25
                    addat(out, st, sn)
                if drums in ("full", "light", "pulse"):
                    for h in (0, 0.5):
                        hs = int((t0 + (k + h) * beat) * SR)
                        hh = noise(0.03, 0.01) * 0.07
                        addat(out, hs, hh)
    # fade in/out
    n = int(dur * SR)
    out = out[:n]
    fade = min(int(0.5 * SR), n // 4)
    if fade > 0:
        out[:fade] *= np.linspace(0, 1, fade)
        out[-fade:] *= np.linspace(1, 0, fade)
    return out * vol


def main():
    tl = json.load(open(os.path.join(PUB, "timeline.json")))
    fps = tl["fps"]
    N = int(tl["frames"] / fps * SR)
    dia = np.zeros(N)
    fx = np.zeros(N)
    mus = np.zeros(N)
    speech_mask = np.zeros(N)

    def place(buf, s, t, gain=1.0):
        st = int(t * SR)
        if st >= N or s is None:
            return
        e = min(N, st + len(s))
        buf[st:e] += s[: e - st] * gain

    # chant for the theme
    chant = None
    chant_path = os.path.join(ROOT, "build", "chant.wav")
    if os.path.exists(chant_path):
        c, csr = sf.read(chant_path)
        if c.ndim > 1:
            c = c.mean(axis=1)
        chant = np.interp(np.arange(int(len(c) * SR / csr)) * csr / SR, np.arange(len(c)), c)

    for i, sc in enumerate(tl["scenes"]):
        t0 = sc["f0"] / fps
        t1 = sc["f1"] / fps
        if sc["music"] in STYLES:
            place(mus, music_bed(sc["music"], t1 - t0, seed=sum(map(ord, sc["music"]))), t0)
        if sc["id"] == "theme" and chant is not None:
            for k in (2.8, 12.5, 26.0):
                place(dia, chant, t0 + k, 0.9)
        for b in sc["beats"]:
            bt = b["f0"] / fps
            if b["type"] == "line":
                w, wsr = sf.read(os.path.join(PUB, "lines", b["key"] + ".wav"))
                w = np.interp(np.arange(int(len(w) * SR / wsr)) * wsr / SR, np.arange(len(w)), w)
                at = b["audio0"] / fps
                place(dia, w, at)
                place(speech_mask, np.ones(len(w)), at)
            if b.get("sfx"):
                place(fx, sfx(b["sfx"]), bt, 0.7)
            # automatic sfx for door freezes
    # duck music under speech (smooth)
    k = int(0.25 * SR)
    sm = np.convolve(speech_mask, np.ones(k) / k, mode="same")
    duck = 1 - 0.55 * np.clip(sm, 0, 1)
    mix = dia * 1.0 + fx * 0.8 + mus * duck
    mix = np.tanh(mix * 1.1) * 0.9
    stereo = np.stack([mix, mix], axis=1)
    sf.write(os.path.join(PUB, "mix.wav"), stereo, SR, subtype="PCM_16")
    print("mix written", stereo.shape[0] / SR, "s; peak", float(np.abs(mix).max()))


if __name__ == "__main__":
    main()
