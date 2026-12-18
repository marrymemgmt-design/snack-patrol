// Sprite-based characters: AI-painted art (see art/) animated in code.
import React from "react";
import { staticFile } from "remotion";
import meta from "./sprites.json";

type Meta = { w: number; h: number; mx?: number; my?: number; mw?: number; skin?: string };
const M = meta as Record<string, Meta>;
const OL = "#3a1c10";

/** On-screen height (px at zoom 1, s = 1) of each character. */
export const HEIGHT: Record<string, number> = {
  marco: 270, brocco: 330, poppy: 260, lord: 310, crumb1: 135, crumb2: 150, crumb3: 120,
  mayor: 340, granny: 250, chill: 240, grape: 190, eggs: 200,
};

const has = (l: string[], v: string) => l.includes(v);

/** Pick which painted pose to show for a character's pose + emotion. */
export function spriteFor(id: string, pose: string, emo: string): string {
  switch (id) {
    case "marco": {
      if (has(["run", "march", "tiptoe", "sticky_walk", "roll"], pose)) return "marco_run";
      if (has(["hero", "cocky", "tuck", "fistbump"], pose)) return "marco_proud";
      if (has(["shock", "scared", "freeze_upside", "panic", "struggle", "spin_stuck", "stuck", "fall", "cartoon_hang", "bonk", "hide", "pop_free"], pose)) return "marco_scared";
      if (has(["cheer", "dance", "wave"], pose)) return "marco_cheer";
      if (has(["proud", "smug"], emo)) return "marco_proud";
      if (has(["excited"], emo)) return "marco_cheer";
      if (has(["scared", "worried", "shock", "embarrassed", "dizzy", "sad", "strain"], emo)) return "marco_scared";
      if (has(["angry", "stern", "focused", "thinking"], emo)) return "marco_angry";
      return "marco_idle";
    }
    case "brocco": {
      if (has(["run", "march", "fire_hook", "reel", "swing_rope", "pull", "fly_back", "spin_fly"], pose)) return "brocco_run";
      if (has(["map", "map_point", "build", "frost_draw", "gadget", "glider"], pose)) return "brocco_think";
      if (has(["scared", "shock", "freeze_hug", "bonk", "balloon_pop"], pose)) return "brocco_scared";
      if (has(["hero", "cheer", "dance", "fistbump"], pose)) return "brocco_cheer";
      if (has(["yell", "sigh", "arms_cross"], pose)) return "brocco_annoyed";
      if (has(["worried", "scared", "shock", "strain", "dizzy"], emo)) return "brocco_scared";
      if (has(["annoyed", "angry", "sad"], emo)) return "brocco_annoyed";
      if (has(["focused", "thinking"], emo)) return "brocco_think";
      if (has(["proud"], emo)) return "brocco_cheer";
      return "brocco_idle";
    }
    case "poppy": {
      if (has(["pop", "bounce", "hop", "faceplant"], pose)) return "poppy_bounce";
      if (has(["run", "march"], pose)) return "poppy_run";
      if (has(["squeeze", "vibrate", "strain"], pose)) return "poppy_strain";
      if (has(["scared", "shock", "panic", "freeze", "frozen", "thaw", "dizzy", "bonk"], pose)) return "poppy_scared";
      if (has(["hero", "cheer", "dance", "fistbump"], pose)) return "poppy_cheer";
      if (has(["strain"], emo)) return "poppy_strain";
      if (has(["excited"], emo)) return "poppy_bounce";
      if (has(["scared", "panic", "cold", "sad", "worried", "dizzy"], emo)) return "poppy_scared";
      return "poppy_idle";
    }
    case "lord": {
      if (has(["pose_cake", "smile_forced", "whipped", "candle", "freeze_awkward", "ta_da"], pose)) return "lord_cake";
      if (has(["rage"], pose)) return "lord_rage";
      if (has(["arms_up", "laugh", "dramatic", "rise", "dance"], pose)) return "lord_evil";
      if (has(["slump"], pose)) return "lord_sad";
      if (has(["sniffle"], pose)) return "lord_touched";
      if (has(["angry"], emo)) return "lord_rage";
      if (has(["evil"], emo)) return "lord_evil";
      if (has(["sad", "shock"], emo)) return "lord_sad";
      if (has(["touched"], emo)) return "lord_touched";
      if (has(["forced"], emo)) return "lord_cake";
      return "lord_idle";
    }
    case "eggs":
      return "kevin";
    default:
      return id;
  }
}

/** How open a mouth shape is, 0..1 (Rhubarb letters). */
export function openness(m: string | null): number {
  if (!m) return 0;
  return ({ A: 0, B: 0.35, C: 0.65, D: 1, E: 0.7, F: 0.45, G: 0.3, H: 0.6, X: 0 } as Record<string, number>)[m] ?? 0;
}

function Mouth({ m, cx, cy, w }: { m: string; cx: number; cy: number; w: number }) {
  const dims: Record<string, [number, number]> = {
    B: [0.55, 0.16], C: [0.6, 0.3], D: [0.72, 0.44], E: [0.46, 0.38], F: [0.3, 0.26], G: [0.55, 0.15], H: [0.6, 0.3],
  };
  const d = dims[m];
  if (!d) return null;
  const mw = w * d[0], mh = w * d[1];
  const x0 = cx - mw / 2, x1 = cx + mw / 2, top = cy - mh * 0.25, bot = cy + mh * 0.75;
  const round = m === "E" || m === "F";
  const path = round
    ? `M ${x0} ${cy} Q ${x0} ${top - mh * 0.1} ${cx} ${top - mh * 0.1} Q ${x1} ${top - mh * 0.1} ${x1} ${cy} Q ${x1} ${bot} ${cx} ${bot} Q ${x0} ${bot} ${x0} ${cy} Z`
    : `M ${x0} ${top} Q ${cx} ${top + mh * 0.12} ${x1} ${top} Q ${x1 - mw * 0.04} ${bot} ${cx} ${bot} Q ${x0 + mw * 0.04} ${bot} ${x0} ${top} Z`;
  const id = `mc${Math.round(cx)}_${Math.round(cy)}_${m}`;
  return (
    <g>
      <defs><clipPath id={id}><path d={path} /></clipPath></defs>
      <path d={path} fill="#5a1414" />
      <g clipPath={`url(#${id})`}>
        {mh > w * 0.14 && <ellipse cx={cx} cy={top - mh * 0.02} rx={mw * 0.42} ry={mh * 0.2} fill="#fff" />}
        <ellipse cx={cx + (m === "H" ? 0 : mw * 0.05)} cy={m === "H" ? cy + mh * 0.15 : bot} rx={mw * 0.34} ry={mh * 0.36} fill="#ef6f80" />
      </g>
      <path d={path} fill="none" stroke={OL} strokeWidth={Math.max(2.5, w * 0.045)} strokeLinejoin="round" />
    </g>
  );
}

export type SpriteProps = {
  id: string; pose: string; emo: string; mouth: string | null; frame: number; moving: number; hair?: string;
  bgGoo?: string; poseAge: number; vx: number; flip?: boolean;
};

function bob(pose: string, frame: number, talking: boolean, moving: number) {
  if (pose.startsWith("freeze") || pose === "frozen" || pose === "stuck" || pose === "hidden") return 0;
  if (["bounce", "hop", "dance", "cheer"].includes(pose)) return -Math.abs(Math.sin(frame / 4.5)) * 34;
  if (["run", "march", "sticky_walk", "tiptoe"].includes(pose) || moving > 0.2) return -Math.abs(Math.sin(frame / 2.6)) * 16;
  return Math.sin(frame / 16) * 3 + (talking ? -Math.abs(Math.sin(frame / 3.2)) * 5 : 0);
}

function squash(pose: string, frame: number, poseAge: number): [number, number] {
  let sx = 1, sy = 1;
  if (pose === "squeeze" || pose === "strain" || pose === "tuck") { sx = 1.12; sy = 0.88; }
  if (pose === "vibrate") { sx = 1 + Math.sin(frame * 2.1) * 0.05; sy = 1 + Math.cos(frame * 2.3) * 0.05; }
  if (pose === "hero") { sx = 0.98; sy = 1.04; }
  if (pose === "slump" || pose === "sigh") { sx = 1.06; sy = 0.93; }
  if (pose === "stuck" || pose === "sticky") { sx = 1.06; sy = 0.94; }
  if (["bounce", "hop", "dance", "cheer"].includes(pose)) { const k = Math.cos(frame / 4.5 * 2); sx *= 1 - k * 0.04; sy *= 1 + k * 0.05; }
  // breathing
  sy *= 1 + Math.sin(frame / 16) * 0.012;
  // pose-change "pop": anticipation squash then overshoot stretch
  if (poseAge < 12) {
    const a = poseAge;
    const k = a < 2 ? -0.12 * (a / 2) : 0.16 * Math.exp(-(a - 2) / 3) * Math.cos((a - 2) * 0.9);
    sy *= 1 + k; sx *= 1 - k * 0.7;
  }
  return [sx, sy];
}

function shakeX(pose: string, emo: string, frame: number) {
  if (pose === "vibrate" || pose === "scared" || pose === "panic" || pose === "rage") return Math.sin(frame * 2.7) * 5;
  if (emo === "scared" || emo === "cold") return Math.sin(frame * 3.1) * 2.5;
  return 0;
}

const SpriteImg: React.FC<{ name: string; mouthless?: boolean; opacity?: number }> = ({ name, mouthless, opacity }) => {
  const m = M[name];
  if (!m) return null;
  return <image href={staticFile(`sprites/${name}${mouthless ? "_m" : ""}.png`)} x={-m.w / 2} y={-m.h} width={m.w} height={m.h} opacity={opacity} />;
};

function PartyHat({ y, s }: { y: number; s: number }) {
  return <g transform={`translate(0 ${y}) scale(${s}) rotate(-10)`}><path d="M -26 0 L 0 -62 L 26 0 Z" fill="#ff5fa2" stroke={OL} strokeWidth={4} />
    <path d="M -18 -18 L 18 -18 M -10 -38 L 10 -38" stroke="#ffe14d" strokeWidth={6} /><circle cx={0} cy={-64} r={8} fill="#ffe14d" stroke={OL} strokeWidth={3} /></g>;
}

/** Character drawn in its own sprite pixel space; feet at (0,0). Caller scales to HEIGHT. */
export function SpriteCharacter(p: SpriteProps) {
  const name = spriteFor(p.id, p.pose, p.emo);
  const m = M[name];
  if (!m) return null;
  const hidden = p.pose === "hidden";
  const op = openness(p.mouth);
  const talking = op > 0;
  const k = m.h / (HEIGHT[p.id] ?? 250); // sprite px per screen px
  const b = bob(p.pose, p.frame, talking, p.moving) * k;
  const [sx, sy0] = squash(p.pose, p.frame, p.poseAge);
  const sy = sy0 * (1 + op * 0.025);
  const shx = shakeX(p.pose, p.emo, p.frame) * k;
  const tilt = talking ? Math.sin(p.frame / 6) * 2.2 : Math.sin(p.frame / 23 + p.id.length) * 0.8;
  const spin = p.pose === "roll" || p.pose === "spin_stuck" || p.pose === "spin" ? (p.frame * 26) % 360 : 0;
  const lean = Math.max(-12, Math.min(12, p.vx * 0.6));
  const drawMouth = talking && m.mx !== undefined && !["poppy_strain", "brocco_think"].includes(name);
  const goo = ["stuck", "struggle", "spin_stuck"].includes(p.pose) && p.bgGoo;
  const body = (opacity?: number, ghost?: boolean) => (
    <g opacity={opacity}>
      <SpriteImg name={name} mouthless={drawMouth && !ghost} />
      {drawMouth && !ghost && <Mouth m={p.mouth!} cx={m.mx! - m.w / 2} cy={m.my! - m.h} w={m.mw!} />}
    </g>
  );
  // motion trail when moving fast
  const trail = Math.abs(p.vx) > 9 && !hidden;
  return (
    <g opacity={hidden ? 0 : 1}>
      {trail && [3, 1.6].map((d, i) => (
        <g key={i} transform={`translate(${-p.vx * d * 2.2 * k} 0)`}>{body(0.18 + i * 0.12, true)}</g>
      ))}
      <g transform={`translate(${shx} ${b}) rotate(${lean + tilt} 0 ${-m.h * 0.1}) scale(${sx} ${sy})`}>
        <g transform={spin ? `rotate(${spin} 0 ${-m.h / 2})` : ""}>{body()}</g>
        {p.pose === "hat" && <PartyHat y={-m.h * 0.93} s={m.h / 170} />}
        {p.pose === "frozen" && <g><rect x={-m.w * 0.58} y={-m.h * 1.04} width={m.w * 1.16} height={m.h * 1.06} rx={m.w * 0.08} fill="#bfefff" opacity={0.5} stroke="#5fb7d8" strokeWidth={m.h * 0.02} />
          <path d={`M ${-m.w * 0.45} ${-m.h * 0.92} l ${m.w * 0.15} 0 M ${-m.w * 0.45} ${-m.h * 0.85} l ${m.w * 0.07} 0`} stroke="#fff" strokeWidth={m.h * 0.025} strokeLinecap="round" /></g>}
        {goo && <path d={`M ${-m.w * 0.6} 0 Q ${-m.w * 0.6} ${-m.h * 0.28} ${-m.w * 0.3} ${-m.h * 0.2} Q 0 ${-m.h * 0.36} ${m.w * 0.3} ${-m.h * 0.2} Q ${m.w * 0.6} ${-m.h * 0.28} ${m.w * 0.6} 0 Z`} fill={p.bgGoo} opacity={0.85} stroke={OL} strokeWidth={m.h * 0.01} />}
        {(p.pose === "sticky" || p.pose === "sticky_walk") && <g fill="#c4122f" stroke={OL} strokeWidth={3} opacity={0.9}>
          <path d={`M ${-m.w * 0.2} ${-m.h * 0.55} q 8 ${m.h * 0.12} 18 0 z`} /><path d={`M ${m.w * 0.12} ${-m.h * 0.45} q 8 ${m.h * 0.14} 18 0 z`} /><ellipse cx={m.w * 0.05} cy={-m.h * 0.8} rx={m.w * 0.18} ry={m.h * 0.05} /></g>}
        {p.id === "brocco" && p.pose === "olive_hat" && <g transform={`translate(0 ${-m.h * 0.93})`}><ellipse rx={m.w * 0.42} ry={m.h * 0.12} fill="#3b6b22" stroke={OL} strokeWidth={6} /><circle cx={0} cy={-m.h * 0.02} r={m.h * 0.045} fill="#d63a2a" stroke={OL} strokeWidth={4} /></g>}
        {p.id === "brocco" && p.pose === "balloon" && <g><line x1={0} y1={-m.h * 0.95} x2={0} y2={-m.h * 1.25} stroke="#999" strokeWidth={4} /><ellipse cx={0} cy={-m.h * 1.6} rx={m.h * 0.34} ry={m.h * 0.38} fill="#e8f7ff" opacity={0.7} stroke="#8ab" strokeWidth={6} /><path d={`M ${-m.h * 0.15} ${-m.h * 1.8} q ${m.h * 0.08} ${-m.h * 0.08} ${m.h * 0.15} ${-m.h * 0.04}`} stroke="#fff" strokeWidth={10} fill="none" /></g>}
        {p.id === "brocco" && p.pose === "glider" && <path d={`M ${-m.w * 0.1} ${-m.h * 1.02} Q ${m.w * 0.6} ${-m.h * 1.18} ${m.w * 1.1} ${-m.h * 0.98} Q ${m.w * 0.6} ${-m.h * 0.92} ${-m.w * 0.1} ${-m.h * 1.02} Z`} fill="#7ad36b" stroke={OL} strokeWidth={6} />}
        {p.id === "brocco" && (p.pose === "map" || p.pose === "map_point") && <g transform={`translate(${m.w * 0.25} ${-m.h * 0.42}) rotate(-8) scale(${m.h / 220})`}><rect x={-10} y={-50} width={90} height={70} fill="#fffbe8" stroke={OL} strokeWidth={4} /><path d="M 0 -30 h 30 v 20 h 30" stroke="#c33" strokeWidth={4} fill="none" strokeDasharray="6 5" /><text x={55} y={0} fontSize={20} fill="#c33" fontWeight={900}>X</text></g>}
        {p.id === "brocco" && ["gadget", "fire_hook", "reel", "swing_rope", "pull"].includes(p.pose) && <g transform={`translate(${m.w * 0.42} ${-m.h * 0.4}) rotate(-35) scale(${m.h / 230})`}><rect x={-4} y={-70} width={8} height={90} rx={3} fill="#e8c48a" stroke={OL} strokeWidth={3} /><path d="M -10 -70 L 0 -86 L 10 -70" fill="#bbb" stroke={OL} strokeWidth={3} /><circle cx={0} cy={10} r={10} fill="#d33" stroke={OL} strokeWidth={3} /></g>}
        {p.id.startsWith("crumb") && p.pose === "sign_score" && <g transform={`translate(${m.w * 0.3} ${-m.h * 1.1}) scale(${m.h / 90})`}><rect x={-30} y={-30} width={60} height={50} fill="#fff" stroke={OL} strokeWidth={3} /><text x={0} y={8} textAnchor="middle" fontSize={34} fontWeight={900} fill="#d22" transform={p.flip ? "scale(-1 1)" : ""}>2</text></g>}
        {p.id === "lord" && p.pose === "freeze_note" && <g transform={`translate(0 ${-m.h * 0.98}) rotate(-6) scale(${(p.flip ? -1 : 1) * m.h / 200} ${m.h / 200})`}><rect x={-90} y={-46} width={180} height={64} fill="#fff27a" stroke={OL} strokeWidth={3} /><text x={0} y={-18} textAnchor="middle" fontSize={20} fontWeight={900} fill="#333" fontFamily="Comic Sans MS, sans-serif">LEFTOVER NIGHT</text><text x={0} y={6} textAnchor="middle" fontSize={18} fontWeight={700} fill="#333" fontFamily="Comic Sans MS, sans-serif">TOMORROW!</text></g>}
      </g>
    </g>
  );
}

/** Egg tray with Kevin the egg in the middle. */
export function EggTray({ pose, mouth, frame, poseAge }: { pose: string; mouth: string | null; frame: number; poseAge: number }) {
  const swing = pose === "swing" ? Math.sin(frame / 8) * 8 : 0;
  const kv = M["kevin"];
  const scale = HEIGHT.eggs / kv.h;
  const eggs = [-250, -150, 150, 250].map((x, i) => {
    const jit = pose === "panic" ? Math.sin(frame * 1.7 + i) * 6 : pose === "party" ? -Math.abs(Math.sin(frame / 5 + i)) * 14 : 0;
    return <g key={i} transform={`translate(${x} ${jit})`}><ellipse cx={0} cy={-70} rx={52} ry={70} fill="#fff7ea" stroke={OL} strokeWidth={5} /><ellipse cx={-16} cy={-100} rx={12} ry={20} fill="#fff" opacity={0.8} />
      {pose === "sleep" ? <path d="M -20 -80 q 8 6 16 0 M 6 -80 q 8 6 16 0" stroke={OL} strokeWidth={4} fill="none" /> : <><circle cx={-12} cy={-80} r={6} fill={OL} /><circle cx={12} cy={-80} r={6} fill={OL} /></>}
      {pose === "party" && <PartyHat y={-138} s={0.9} />}</g>;
  });
  return (
    <g transform={`rotate(${swing} 0 -300)`}>
      {pose === "swing" && <><line x1={-320} y1={-320} x2={-320} y2={-20} stroke="#ccd" strokeWidth={6} /><line x1={320} y1={-320} x2={320} y2={-20} stroke="#ccd" strokeWidth={6} /></>}
      {eggs}
      <g transform={`scale(${scale})`}>
        <SpriteCharacter id="eggs" pose={pose === "sleep" ? "idle" : pose} emo={pose === "panic" ? "scared" : "happy"} mouth={mouth} frame={frame} moving={0} poseAge={poseAge} vx={0} />
        {pose === "party" && <PartyHat y={-kv.h * 0.95} s={kv.h / 170} />}
      </g>
      <rect x={-330} y={-36} width={660} height={44} rx={10} fill="#e8eef2" stroke={OL} strokeWidth={5} />
    </g>
  );
}

/** Audience made of the supporting cast, for the cake ceremony. */
export function SpriteCrowd({ pose, frame }: { pose: string; frame: number }) {
  const who = ["grape", "crumb3", "chill", "kevin", "granny", "crumb2", "grape", "chill", "kevin", "crumb3"];
  return (
    <g>
      {who.map((n, i) => {
        const mm = M[n];
        const x = -900 + i * 200;
        const clap = pose === "clap" ? -Math.abs(Math.sin(frame / 4 + i)) * 14 : Math.sin(frame / 20 + i) * 3;
        const sc = 230 / mm.h;
        return (
          <g key={i} transform={`translate(${x} ${40 + clap}) scale(${(i % 2 ? -1 : 1) * sc} ${sc})`} style={{ filter: "brightness(0.55) saturate(0.8)" }}>
            <image href={staticFile(`sprites/${n}.png`)} x={-mm.w / 2} y={-mm.h} width={mm.w} height={mm.h} />
          </g>
        );
      })}
    </g>
  );
}
