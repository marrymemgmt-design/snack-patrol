import data from "../public/timeline.json";

export type CharState = {
  x: number; y: number; s: number; f: number; rot: number;
  pose: string; emo: string; vis: boolean; hair?: string; target?: string;
  // transition bookkeeping
};

export type Beat = {
  type: "line" | "act"; f0: number; f1: number; chars: Record<string, Partial<CharState>>;
  sfx?: string | null; fx?: string | null; cam?: Cam | null; t: number;
  char?: string; text?: string; audio0?: number; key?: string; cues?: [number, number, string][];
};
export type Cam = { zoom: number; x: number; y: number };
export type Scene = {
  id: string; bg: string; light: string; cast: Record<string, Partial<CharState>>; cam: Partial<Cam>;
  music: string; f0: number; f1: number; beats: Beat[];
};

export const TL = data as unknown as { fps: number; frames: number; scenes: Scene[] };
export const FPS = TL.fps;

const NUM = ["x", "y", "s", "rot"] as const;

const ease = (t: number) => (t < 0 ? 0 : t > 1 ? 1 : t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);

export function sceneAt(frame: number): Scene {
  const sc = TL.scenes;
  for (let i = sc.length - 1; i >= 0; i--) if (frame >= sc[i].f0) return sc[i];
  return sc[0];
}

export function beatAt(scene: Scene, frame: number): { beat: Beat; index: number } {
  let idx = 0;
  for (let i = 0; i < scene.beats.length; i++) if (frame >= scene.beats[i].f0) idx = i;
  return { beat: scene.beats[idx], index: idx };
}

const DEF: CharState = { x: 960, y: 860, s: 1, f: 1, rot: 0, pose: "idle", emo: "neutral", vis: true };

/** Character states at a frame: replay beats, easing numeric values over each beat's transition time. */
export function charStates(scene: Scene, frame: number): Record<string, CharState & { moving: number }> {
  const out: Record<string, CharState & { moving: number }> = {};
  for (const [k, v] of Object.entries(scene.cast)) out[k] = { ...DEF, ...v, moving: 0 } as any;
  for (const b of scene.beats) {
    if (b.f0 > frame) break;
    const tFrames = Math.max(1, Math.round((b.t ?? 0.35) * FPS));
    const p = ease((frame - b.f0) / tFrames);
    for (const [k, ch] of Object.entries(b.chars || {})) {
      if (!out[k]) out[k] = { ...DEF, ...(ch as any), moving: 0 };
      const cur = out[k] as any;
      for (const key of Object.keys(ch)) {
        const nv = (ch as any)[key];
        if ((NUM as readonly string[]).includes(key)) {
          const prev = cur[key];
          if (prev !== nv) {
            cur[key] = prev + (nv - prev) * p;
            if (p < 1 && (key === "x" || key === "y")) cur.moving = Math.max(cur.moving, 1 - p);
          }
        } else cur[key] = nv;
      }
    }
  }
  return out;
}

export function camAt(scene: Scene, frame: number): Cam {
  let cam: Cam = { zoom: 1, x: 960, y: 540, ...(scene.cam as any) };
  for (const b of scene.beats) {
    if (b.f0 > frame) break;
    if (!b.cam) continue;
    const dur = Math.round(0.7 * FPS);
    const p = ease((frame - b.f0) / dur);
    cam = {
      zoom: cam.zoom + (b.cam.zoom - cam.zoom) * p,
      x: cam.x + (b.cam.x - cam.x) * p,
      y: cam.y + (b.cam.y - cam.y) * p,
    };
  }
  return cam;
}

/** Mouth shape for a character at frame (Rhubarb letters), or null if not speaking. */
export function mouthAt(scene: Scene, frame: number, char: string): string | null {
  for (const b of scene.beats) {
    if (b.type !== "line" || b.f0 > frame || frame >= b.f1) continue;
    const speakers = b.char === "crumb1" && b.text?.startsWith("Yes, my Lordship") ? ["crumb1", "crumb2", "crumb3"]
      : b.char === "crumb1" && b.text?.startsWith("Happy Wednesday") ? ["crumb1", "crumb2", "crumb3"]
      : b.char === "marco" && b.text?.startsWith("Happy Forgot") ? ["marco", "poppy", "brocco"]
      : b.char === "marco" && b.text === "DOOR!" ? ["marco", "poppy", "brocco"]
      : b.char === "brocco" && b.text === "DOOR!" ? ["marco", "poppy", "brocco"]
      : [b.char];
    if (!speakers.includes(char)) continue;
    const t = (frame - (b.audio0 ?? b.f0)) / FPS;
    if (t < 0) return null;
    for (const c of b.cues || []) if (t >= c[0] && t < c[1]) return c[2];
    return null;
  }
  return null;
}

export function activeFx(scene: Scene, frame: number): { fx: string; p: number; local: number; beat: Beat }[] {
  const res: { fx: string; p: number; local: number; beat: Beat }[] = [];
  const { beat } = beatAt(scene, frame);
  if (beat.fx) res.push({ fx: beat.fx, p: (frame - beat.f0) / Math.max(1, beat.f1 - beat.f0), local: frame - beat.f0, beat });
  return res;
}

export function anyFxInScene(scene: Scene, frame: number, name: string): { since: number } | null {
  // last beat at or before frame having fx == name, measured from its start
  let since: number | null = null;
  for (const b of scene.beats) {
    if (b.f0 > frame) break;
    if (b.fx === name) since = frame - b.f0;
  }
  return since === null ? null : { since };
}
