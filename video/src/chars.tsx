import React from "react";

const OL = "#2a1a14";
const SW = 5;

type FaceProps = { emo: string; mouth: string | null; blink: boolean; size?: number; eyeGap?: number; frame: number; pupil?: string; eyes?: "normal" | "dots" };

const browFor = (emo: string): [number, number, number] => {
  // [left angle, right angle, raise]  positive angle = inner end down (angry)
  switch (emo) {
    case "angry": case "stern": case "annoyed": case "strain": case "focused": return [22, 22, 0];
    case "evil": case "sly": case "sneaky": case "smug": return [18, -14, 2];
    case "sad": case "worried": case "scared": case "panic": case "hopeful": case "touched": return [-20, -20, 6];
    case "shock": case "surprised": return [-6, -6, 14];
    case "confused": return [0, -18, 6];
    case "happy": case "excited": case "proud": return [-8, -8, 6];
    case "curious": return [-4, -16, 8];
    case "forced": return [-12, -12, 10];
    default: return [0, 0, 0];
  }
};

function restMouth(emo: string): { kind: string } {
  switch (emo) {
    case "happy": case "excited": case "proud": case "touched": case "hopeful": return { kind: "smile" };
    case "smug": case "sly": case "evil": case "sneaky": return { kind: "smirk" };
    case "sad": case "worried": case "embarrassed": case "sheepish": return { kind: "frown" };
    case "angry": case "stern": case "annoyed": case "strain": return { kind: "grit" };
    case "shock": case "surprised": case "scared": case "panic": return { kind: "o" };
    case "forced": return { kind: "grin" };
    case "cold": return { kind: "chatter" };
    default: return { kind: "flat" };
  }
}

function Mouth({ shape, emo, w }: { shape: string | null; emo: string; w: number }) {
  const fill = "#5a1a1a";
  if (!shape || shape === "X") {
    const r = restMouth(emo).kind;
    if (r === "smile") return <path d={`M ${-w / 2} -4 Q 0 ${w * 0.45} ${w / 2} -4`} fill="none" stroke={OL} strokeWidth={SW} strokeLinecap="round" />;
    if (r === "grin") return <path d={`M ${-w / 2} -2 Q 0 ${w * 0.55} ${w / 2} -2 Z`} fill="#fff" stroke={OL} strokeWidth={SW - 1} strokeLinejoin="round" />;
    if (r === "smirk") return <path d={`M ${-w / 2} 2 Q ${w * 0.1} ${w * 0.2} ${w / 2} -8`} fill="none" stroke={OL} strokeWidth={SW} strokeLinecap="round" />;
    if (r === "frown") return <path d={`M ${-w / 2} 8 Q 0 ${-w * 0.3} ${w / 2} 8`} fill="none" stroke={OL} strokeWidth={SW} strokeLinecap="round" />;
    if (r === "grit") return <g><rect x={-w / 2} y={-6} width={w} height={12} rx={4} fill="#fff" stroke={OL} strokeWidth={SW - 1} /><line x1={-w / 2} y1={0} x2={w / 2} y2={0} stroke={OL} strokeWidth={2} /></g>;
    if (r === "o") return <ellipse cx={0} cy={2} rx={w * 0.22} ry={w * 0.3} fill={fill} stroke={OL} strokeWidth={SW - 1} />;
    if (r === "chatter") return <path d={`M ${-w / 2} 0 l ${w / 6} -5 l ${w / 6} 10 l ${w / 6} -10 l ${w / 6} 10 l ${w / 6} -10 l ${w / 6} 5`} fill="none" stroke={OL} strokeWidth={4} strokeLinejoin="round" />;
    return <line x1={-w * 0.35} y1={0} x2={w * 0.35} y2={0} stroke={OL} strokeWidth={SW} strokeLinecap="round" />;
  }
  const spec: Record<string, [number, number, boolean]> = {
    A: [0.55, 0.02, false], B: [0.7, 0.22, false], C: [0.75, 0.42, false], D: [0.9, 0.7, false],
    E: [0.5, 0.5, true], F: [0.35, 0.3, true], G: [0.7, 0.18, false], H: [0.75, 0.4, false],
  };
  const [sw, sh, round] = spec[shape] || spec.B;
  const mw = w * sw, mh = Math.max(3, w * sh);
  if (shape === "A") return <line x1={-mw / 2} y1={0} x2={mw / 2} y2={0} stroke={OL} strokeWidth={SW} strokeLinecap="round" />;
  return (
    <g>
      {round ? <ellipse cx={0} cy={mh / 2 - 4} rx={mw / 2} ry={mh / 2} fill={fill} stroke={OL} strokeWidth={SW - 1} />
        : <path d={`M ${-mw / 2} -4 Q 0 ${-8} ${mw / 2} -4 Q ${mw * 0.35} ${mh} 0 ${mh} Q ${-mw * 0.35} ${mh} ${-mw / 2} -4 Z`} fill={fill} stroke={OL} strokeWidth={SW - 1} strokeLinejoin="round" />}
      {(shape === "B" || shape === "G" || shape === "C" || shape === "D") && <rect x={-mw * 0.32} y={-5} width={mw * 0.64} height={Math.min(8, mh * 0.4)} rx={2} fill="#fff" />}
      {(shape === "H" || shape === "D") && <ellipse cx={0} cy={mh * 0.7} rx={mw * 0.22} ry={mh * 0.2} fill="#e0607a" />}
    </g>
  );
}

export function Face({ emo, mouth, blink, size = 1, eyeGap = 24, frame, pupil = "#1a1a1a", eyes = "normal" }: FaceProps) {
  const [bl, br, raise] = browFor(emo);
  const sleepy = emo === "sleep" || emo === "bored" || emo === "chill";
  const closed = blink || emo === "sleep";
  const dizzy = emo === "dizzy";
  const look = Math.sin(frame / 47) * 2.5;
  const eye = (cx: number, side: number) => {
    if (eyes === "dots") return closed ? <line x1={cx - 6} y1={0} x2={cx + 6} y2={0} stroke={OL} strokeWidth={3} /> : <circle cx={cx} cy={0} r={5} fill={OL} />;
    if (dizzy) return <path d={`M ${cx} 0 m -2 0 a 2 2 0 1 1 4 0 a 5 5 0 1 1 -10 0 a 9 9 0 1 1 18 0`} fill="none" stroke={OL} strokeWidth={3} transform={`rotate(${frame * 12 * side} ${cx} 0)`} />;
    if (closed) return <path d={`M ${cx - 13} 2 Q ${cx} 9 ${cx + 13} 2`} fill="none" stroke={OL} strokeWidth={SW} strokeLinecap="round" />;
    const big = emo === "shock" || emo === "surprised" || emo === "scared" || emo === "panic";
    return (
      <g>
        <ellipse cx={cx} cy={0} rx={big ? 16 : 14} ry={big ? 21 : 18} fill="#fff" stroke={OL} strokeWidth={4} />
        <circle cx={cx + look} cy={2} r={big ? 5 : 7.5} fill={pupil} />
        <circle cx={cx + look + 2.5} cy={-1.5} r={2.3} fill="#fff" />
        {sleepy && <path d={`M ${cx - 16} -2 L ${cx + 16} -2 L ${cx + 16} -22 L ${cx - 16} -22 Z`} fill="currentColor" stroke={OL} strokeWidth={3} />}
      </g>
    );
  };
  return (
    <g transform={`scale(${size})`}>
      {eye(-eyeGap, -1)}
      {eye(eyeGap, 1)}
      {eyes === "normal" && !dizzy && (
        <g stroke={OL} strokeWidth={6} strokeLinecap="round">
          <line x1={-eyeGap - 12} y1={-30 - raise} x2={-eyeGap + 12} y2={-30 - raise} transform={`rotate(${bl} ${-eyeGap} ${-30 - raise})`} />
          <line x1={eyeGap - 12} y1={-30 - raise} x2={eyeGap + 12} y2={-30 - raise} transform={`rotate(${-br} ${eyeGap} ${-30 - raise})`} />
        </g>
      )}
      <g transform="translate(0 34)"><Mouth shape={mouth} emo={emo} w={eyes === "dots" ? 22 : 40} /></g>
    </g>
  );
}

// ---------------------------------------------------------------- shared limbs

function armAngles(pose: string, frame: number, talking: boolean): [number, number] {
  const sw = Math.sin(frame / 9);
  switch (pose) {
    case "cheer": case "arms_up": case "laugh": case "ta_da": return [150 + sw * 8, 150 - sw * 8];
    case "hero": case "freeze_hero": return [35, 160];
    case "shock": case "freeze": case "panic": return [120, 120];
    case "scared": return [140 + Math.sin(frame) * 10, 140 + Math.cos(frame) * 10];
    case "salute": return [20, 150];
    case "salute_wrong": return [150, 20];
    case "clap": return [70 + Math.abs(sw) * 25, 70 + Math.abs(sw) * 25];
    case "dance": return [90 + sw * 60, 90 - sw * 60];
    case "wave": return [20, 140 + sw * 25];
    case "speech": case "dramatic": case "story": return [30, 110 + sw * 15];
    case "rage": return [130 + Math.sin(frame * 1.3) * 15, 130 + Math.cos(frame * 1.3) * 15];
    case "scheme": return [80, 80];
    case "yell": return [60, 60];
    case "cocky": case "arms_cross": return [70, 70];
    case "push": return [80, 80];
    case "block": return [100, 100];
    case "sing": return [40, 110 + sw * 20];
    case "fistbump": return [20, 100];
    case "map": case "map_point": case "glider": case "gadget": case "build": case "fire_hook": case "reel": case "pull": case "frost_draw": return [70, 80 + (pose === "build" ? sw * 20 : 0)];
    case "swing_rope": case "balloon": return [165, 165];
    case "struggle": case "spin_stuck": return [130 + sw * 30, 130 - sw * 30];
    case "freeze_hug": return [75, 75];
    case "freeze_upside": return [160, 160];
    case "sniffle": return [60, 20];
    case "hug": return [80, 80];
    default: return talking ? [22, 28 + Math.abs(Math.sin(frame / 6)) * 25] : [18 + sw * 3, 18 - sw * 3];
  }
}

function Arm({ x, y, angle, len, color, side }: { x: number; y: number; angle: number; len: number; color: string; side: number }) {
  // angle 0 = straight down, 90 = out sideways, 180 = up
  const a = (angle * Math.PI) / 180;
  const ex = x + side * Math.sin(a) * len;
  const ey = y + Math.cos(a) * len;
  const mx = x + side * Math.sin(a) * len * 0.5 + side * 6;
  const my = y + Math.cos(a) * len * 0.5 + 4;
  return (
    <g>
      <path d={`M ${x} ${y} Q ${mx} ${my} ${ex} ${ey}`} stroke={OL} strokeWidth={13} fill="none" strokeLinecap="round" />
      <path d={`M ${x} ${y} Q ${mx} ${my} ${ex} ${ey}`} stroke={color} strokeWidth={7} fill="none" strokeLinecap="round" />
      <circle cx={ex} cy={ey} r={9} fill="#fff" stroke={OL} strokeWidth={4} />
    </g>
  );
}

function Legs({ spread, len, color, frame, pose, moving }: { spread: number; len: number; color: string; frame: number; pose: string; moving: number }) {
  const walking = moving > 0.05 || ["run", "march", "sticky_walk", "hobble", "tiptoe", "sneak"].includes(pose);
  const ph = walking ? Math.sin(frame / 3) * 12 : 0;
  const leg = (side: number, off: number) => (
    <g>
      <line x1={side * spread} y1={-len} x2={side * spread + off} y2={-6} stroke={OL} strokeWidth={13} strokeLinecap="round" />
      <line x1={side * spread} y1={-len} x2={side * spread + off} y2={-6} stroke={color} strokeWidth={7} strokeLinecap="round" />
      <ellipse cx={side * spread + off + 8} cy={-5} rx={17} ry={9} fill="#3d2b6b" stroke={OL} strokeWidth={4} />
    </g>
  );
  return <g>{leg(-1, ph)}{leg(1, -ph)}</g>;
}

// ---------------------------------------------------------------- bodies

export type CharProps = {
  id: string; pose: string; emo: string; mouth: string | null; frame: number; moving: number; hair?: string;
  bgGoo?: string;
};

function blinkAt(frame: number, seed: number) {
  const p = (frame + seed * 37) % 110;
  return p < 4;
}

function bob(pose: string, frame: number, talking: boolean) {
  if (pose.startsWith("freeze") || pose === "frozen" || pose === "stuck" || pose === "hidden") return 0;
  if (["bounce", "hop", "dance", "cheer"].includes(pose)) return -Math.abs(Math.sin(frame / 5)) * 30;
  if (["run", "march"].includes(pose)) return -Math.abs(Math.sin(frame / 3)) * 10;
  return Math.sin(frame / 14) * 2.5 + (talking ? -Math.abs(Math.sin(frame / 4)) * 3 : 0);
}

function squash(pose: string, frame: number): [number, number] {
  if (pose === "squeeze" || pose === "strain" || pose === "tuck") return [1.15, 0.85];
  if (pose === "vibrate") return [1 + Math.sin(frame * 2.1) * 0.05, 1 + Math.cos(frame * 2.3) * 0.05];
  if (pose === "hero") return [1.03, 1.05];
  if (pose === "slump" || pose === "sigh") return [1.06, 0.92];
  if (pose === "stuck") return [1.05, 0.95];
  return [1, 1];
}

function shakeX(pose: string, emo: string, frame: number) {
  if (pose === "vibrate" || pose === "scared" || pose === "panic" || pose === "rage") return Math.sin(frame * 2.7) * 4;
  if (emo === "scared" || emo === "cold") return Math.sin(frame * 3.1) * 2;
  return 0;
}

function Goo({ color, w }: { color: string; w: number }) {
  return <path d={`M ${-w} 0 Q ${-w} -40 ${-w * 0.5} -30 Q 0 -55 ${w * 0.5} -30 Q ${w} -40 ${w} 0 Z`} fill={color} opacity={0.85} stroke={OL} strokeWidth={3} />;
}

function IceBlock({ w, h }: { w: number; h: number }) {
  return <g><rect x={-w / 2} y={-h} width={w} height={h} rx={14} fill="#bfefff" opacity={0.55} stroke="#5fb7d8" strokeWidth={5} />
    <path d={`M ${-w / 2 + 14} ${-h + 18} l 22 0 M ${-w / 2 + 14} ${-h + 30} l 10 0`} stroke="#fff" strokeWidth={6} strokeLinecap="round" /></g>;
}

function PartyHat({ y }: { y: number }) {
  return <g transform={`translate(0 ${y}) rotate(-8)`}><path d="M -26 0 L 0 -62 L 26 0 Z" fill="#ff5fa2" stroke={OL} strokeWidth={4} />
    <path d="M -18 -18 L 18 -18 M -10 -38 L 10 -38" stroke="#ffe14d" strokeWidth={6} /><circle cx={0} cy={-64} r={8} fill="#ffe14d" stroke={OL} strokeWidth={3} /></g>;
}

function Toothpick({ x, y }: { x: number; y: number }) {
  return <g transform={`translate(${x} ${y}) rotate(-35)`}><rect x={-4} y={-70} width={8} height={90} rx={3} fill="#e8c48a" stroke={OL} strokeWidth={3} />
    <path d="M -10 -70 L 0 -86 L 10 -70" fill="#bbb" stroke={OL} strokeWidth={3} /><circle cx={0} cy={10} r={10} fill="#d33" stroke={OL} strokeWidth={3} /></g>;
}

export function Character(p: CharProps) {
  const talking = !!p.mouth && p.mouth !== "X";
  const blink = blinkAt(p.frame, p.id.length);
  const b = bob(p.pose, p.frame, talking);
  const [sx, sy] = squash(p.pose, p.frame);
  const shx = shakeX(p.pose, p.emo, p.frame);
  const [la, ra] = armAngles(p.pose, p.frame, talking);
  const rolling = p.pose === "roll" || p.pose === "spin_stuck" || p.pose === "spin";
  const inner = (body: React.ReactNode, h: number, extras?: React.ReactNode) => (
    <g transform={`translate(${shx} ${b}) scale(${sx} ${sy})`} style={{ transformOrigin: "0px 0px" }}>
      <g transform={rolling ? `rotate(${(p.frame * 28) % 360} 0 ${-h / 2})` : ""}>{body}</g>
      {extras}
    </g>
  );
  const goo = ["stuck", "struggle", "spin_stuck"].includes(p.pose) && p.bgGoo;
  switch (p.id) {
    case "marco": {
      const r = 70;
      const tuck = p.pose === "roll" || p.pose === "tuck";
      const body = (
        <g>
          {!tuck && <Legs spread={24} len={22} color="#8a3d22" frame={p.frame} pose={p.pose} moving={p.moving} />}
          <circle cx={0} cy={-r - 18} r={r} fill="#a24a2a" stroke={OL} strokeWidth={SW} />
          {[[-30, -110], [25, -130], [35, -70], [-40, -70], [0, -150], [-10, -50]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={6} fill="#7d331b" />)}
          <path d={`M ${-r + 4} ${-r - 52} Q 0 ${-r - 78} ${r - 4} ${-r - 52}`} stroke="#3fa34d" strokeWidth={16} fill="none" strokeLinecap="round" />
          <path d={`M ${-r + 8} ${-r - 52} q ${-30 + Math.sin(p.frame / 4) * 8} 10 ${-55} ${20 + Math.sin(p.frame / 5) * 10}`} stroke="#3fa34d" strokeWidth={12} fill="none" strokeLinecap="round" />
          <path d={`M ${-r + 8} ${-r - 48} q ${-25 + Math.cos(p.frame / 4) * 8} 25 ${-45} ${38 + Math.cos(p.frame / 5) * 8}`} stroke="#2f8a3d" strokeWidth={10} fill="none" strokeLinecap="round" />
          {!tuck && <g transform={`translate(0 ${-r - 26})`}><Face emo={p.emo} mouth={p.mouth} blink={blink} frame={p.frame} size={1.05} /></g>}
          {tuck && <g transform={`translate(0 ${-r - 26})`}><Face emo="focused" mouth={null} blink={false} frame={p.frame} size={0.9} /></g>}
          {p.pose === "sticky" || p.pose === "sticky_walk" ? <g fill="#c4122f" stroke={OL} strokeWidth={2}><path d="M -50 -60 q 5 30 12 0 z" /><path d="M 20 -40 q 5 34 12 0 z" /><path d="M 40 -120 q 5 26 10 0 z" /></g> : null}
        </g>
      );
      return inner(body, 160, <>
        {!tuck && <><Arm x={-r + 6} y={-r - 10} angle={la} len={52} color="#a24a2a" side={-1} /><Arm x={r - 6} y={-r - 10} angle={ra} len={52} color="#a24a2a" side={1} /></>}
        {p.pose === "hat" && <PartyHat y={-150} />}
        {goo && <Goo color={p.bgGoo!} w={95} />}
      </>);
    }
    case "brocco": {
      const up = p.hair === "up" || p.pose === "scared" || p.emo === "scared" || p.pose === "shock" || p.emo === "panic";
      const hy = up ? -38 : 0;
      const florets = [[-50, -205], [0, -225], [50, -205], [-65, -165], [65, -165], [-28, -175], [28, -175], [0, -190]];
      const body = (
        <g>
          <Legs spread={18} len={24} color="#7fbf4d" frame={p.frame} pose={p.pose} moving={p.moving} />
          <rect x={-38} y={-150} width={76} height={132} rx={30} fill="#9ad15f" stroke={OL} strokeWidth={SW} />
          <g transform={`translate(0 ${hy}) scale(${up ? 1.05 : 1} ${up ? 1.18 : 1})`} style={{ transformOrigin: "0px -150px" }}>
            {florets.map(([x, y], i) => <circle key={i} cx={x} cy={y + (up ? Math.sin(p.frame / 2 + i) * 3 : 0)} r={34} fill={i % 2 ? "#2f8f3c" : "#3aa548"} stroke={OL} strokeWidth={SW} />)}
            {florets.map(([x, y], i) => <circle key={"d" + i} cx={x - 8} cy={y - 8} r={6} fill="#5fc26a" />)}
          </g>
          <g transform="translate(0 -100)"><Face emo={p.emo} mouth={p.mouth} blink={blink} frame={p.frame} size={0.9} eyeGap={20} /></g>
          <g transform="translate(0 -100)" fill="none" stroke="#555" strokeWidth={4}><circle cx={-18} cy={0} r={18} /><circle cx={18} cy={0} r={18} /><line x1={0} y1={0} x2={0} y2={0} /></g>
          {p.pose === "olive_hat" && <g transform="translate(0 -250)"><ellipse rx={42} ry={32} fill="#2f5d1e" stroke={OL} strokeWidth={SW} /><circle cx={0} cy={-6} r={12} fill="#d63a2a" stroke={OL} strokeWidth={3} /></g>}
        </g>
      );
      const tool = ["gadget", "fire_hook", "reel", "swing_rope", "pull", "hero"].includes(p.pose);
      return inner(body, 250, <>
        <Arm x={-36} y={-110} angle={la} len={50} color="#9ad15f" side={-1} /><Arm x={36} y={-110} angle={ra} len={50} color="#9ad15f" side={1} />
        {tool && <Toothpick x={70} y={-80} />}
        {(p.pose === "map" || p.pose === "map_point") && <g transform="translate(60 -70) rotate(-8)"><rect x={-10} y={-50} width={90} height={70} fill="#fffbe8" stroke={OL} strokeWidth={4} /><path d="M 0 -30 h 30 v 20 h 30" stroke="#c33" strokeWidth={4} fill="none" strokeDasharray="6 5" /><text x={55} y={0} fontSize={20} fill="#c33" fontWeight={900}>X</text></g>}
        {p.pose === "glider" && <path d="M -10 -260 Q 90 -300 180 -250 Q 90 -235 -10 -260 Z" fill="#7ad36b" stroke={OL} strokeWidth={4} />}
        {(p.pose === "balloon" || p.pose === "balloon_pop") && p.pose === "balloon" && <g><line x1={0} y1={-250} x2={0} y2={-330} stroke="#999" strokeWidth={3} /><ellipse cx={0} cy={-420} rx={90} ry={100} fill="#e8f7ff" opacity={0.7} stroke="#8ab" strokeWidth={4} /><path d="M -40 -470 q 20 -20 40 -10" stroke="#fff" strokeWidth={8} fill="none" /></g>}
        {p.pose === "hat" && <PartyHat y={-245} />}
      </>);
    }
    case "poppy": {
      const puffs = [[0, -80], [-34, -62], [34, -62], [-24, -30], [24, -30], [0, -40], [-14, -100], [16, -102]];
      const body = (
        <g>
          {p.pose !== "pop" && <Legs spread={14} len={18} color="#f2d27a" frame={p.frame} pose={p.pose} moving={p.moving} />}
          {puffs.map(([x, y], i) => <circle key={i} cx={x} cy={y - 10} r={30} fill={i === 5 ? "#ffe9a8" : "#fff8e1"} stroke={OL} strokeWidth={SW} />)}
          {puffs.map(([x, y], i) => <circle key={"b" + i} cx={x} cy={y - 10} r={24} fill={i % 3 === 0 ? "#ffefb0" : "#fffbee"} />)}
          <circle cx={6} cy={-28} r={14} fill="#e8b34a" stroke={OL} strokeWidth={3} />
          <g transform="translate(0 -72)"><Face emo={p.emo} mouth={p.mouth} blink={blink} frame={p.frame} size={0.82} eyeGap={21} /></g>
          <circle cx={-34} cy={-50} r={7} fill="#ff9db5" opacity={0.7} /><circle cx={34} cy={-50} r={7} fill="#ff9db5" opacity={0.7} />
        </g>
      );
      return inner(body, 140, <>
        {p.pose !== "pop" && <><Arm x={-40} y={-60} angle={la} len={34} color="#fff8e1" side={-1} /><Arm x={40} y={-60} angle={ra} len={34} color="#fff8e1" side={1} /></>}
        {p.pose === "pop" && [0, 1, 2, 3, 4, 5].map((i) => <path key={i} d={`M 0 -60 l ${Math.cos(i) * 110} ${Math.sin(i) * 110}`} stroke="#ffd34d" strokeWidth={6} strokeLinecap="round" opacity={0.8} strokeDasharray="10 14" />)}
        {p.pose === "hat" && <PartyHat y={-125} />}
        {p.pose === "frozen" && <IceBlock w={170} h={180} />}
        {goo && <Goo color={p.bgGoo!} w={70} />}
      </>);
    }
    case "lord": {
      const hidden = p.pose === "hidden";
      const capeWave = Math.sin(p.frame / 6) * 10;
      const body = (
        <g opacity={hidden ? 0.0 : 1}>
          <path d={`M -100 -170 Q -150 -60 ${-130 + capeWave} 0 L ${130 - capeWave} 0 Q 150 -60 100 -170 Z`} fill="#3a4bc2" stroke={OL} strokeWidth={SW} />
          <path d="M -100 -170 L 100 -170" stroke="#5f73ff" strokeWidth={14} strokeLinecap="round" />
          <Legs spread={40} len={20} color="#d9c9a5" frame={p.frame} pose={p.pose} moving={p.moving} />
          <rect x={-95} y={-160} width={190} height={140} rx={22} fill="#eef4f7" opacity={0.85} stroke={OL} strokeWidth={SW} />
          <rect x={-85} y={-120} width={170} height={92} rx={14} fill="#e58a3a" />
          <path d="M -85 -118 q 20 -14 40 0 q 20 -14 40 0 q 20 -14 40 0 q 20 -14 45 0" fill="#f0b04f" />
          {[[-50, -60], [30, -80], [55, -45], [-20, -90]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={8} fill="#c4642a" />)}
          <g transform="translate(0 -92)"><Face emo={p.emo} mouth={p.mouth} blink={blink} frame={p.frame} size={1.0} eyeGap={30} pupil="#3b1f6a" /></g>
          <g fill="#5d8f2e" stroke={OL} strokeWidth={2}>{[-48, -36, -24, 24, 36, 48].map((x, i) => <circle key={i} cx={x} cy={-128 + (x < 0 ? (p.emo === "angry" || p.emo === "evil" ? (x + 48) * 0.25 : 0) : (p.emo === "angry" || p.emo === "evil" ? (48 - x) * 0.25 : 0))} r={9} />)}</g>
          {(p.pose === "whipped" || p.pose === "candle" || p.pose === "pose_cake" || p.pose === "smile_forced" || p.pose === "freeze_awkward" || p.pose === "tumble") && p.pose !== "smile_forced" && (
            <g><path d="M -95 -160 q 20 -40 45 -15 q 25 -45 50 -5 q 25 -40 50 0 q 25 -30 45 20 Z" fill="#fff" stroke={OL} strokeWidth={4} />
              {p.pose !== "whipped" && <g><rect x={-8} y={-250} width={16} height={60} fill="#7ec8ff" stroke={OL} strokeWidth={3} /><path d={`M 0 -255 q ${-10 + Math.sin(p.frame) * 3} -14 0 -28 q ${10 + Math.cos(p.frame) * 3} 14 0 28`} fill="#ffb020" /></g>}</g>
          )}
        </g>
      );
      return inner(body, 200, !hidden && <>
        <Arm x={-95} y={-110} angle={la} len={50} color="#d9c9a5" side={-1} /><Arm x={95} y={-110} angle={ra} len={50} color="#d9c9a5" side={1} />
        <g transform="translate(150 -60) rotate(10)"><rect x={-4} y={-110} width={8} height={130} fill="#bcc4cc" stroke={OL} strokeWidth={3} /><path d="M -18 -110 v -30 M -6 -110 v -30 M 6 -110 v -30 M 18 -110 v -30 M -20 -110 h 40" stroke="#bcc4cc" strokeWidth={6} /></g>
        {p.pose === "freeze_note" && <g transform="translate(0 -170) rotate(-6)"><rect x={-90} y={-46} width={180} height={64} fill="#fff27a" stroke={OL} strokeWidth={3} /><text x={0} y={-18} textAnchor="middle" fontSize={20} fontWeight={900} fill="#333" fontFamily="Comic Sans MS, sans-serif">LEFTOVER NIGHT</text><text x={0} y={6} textAnchor="middle" fontSize={18} fontWeight={700} fill="#333" fontFamily="Comic Sans MS, sans-serif">TOMORROW!</text></g>}
        {p.pose === "hat" && <PartyHat y={-170} />}
      </>);
    }
    case "crumb1": case "crumb2": case "crumb3": {
      const col = p.id === "crumb1" ? "#c88a4a" : p.id === "crumb2" ? "#b5773d" : "#d69a56";
      const body = (
        <g>
          <Legs spread={10} len={14} color={col} frame={p.frame} pose={p.pose} moving={p.moving} />
          <path d="M -32 -20 Q -40 -60 -12 -70 Q 10 -84 30 -62 Q 44 -40 30 -18 Q 0 -8 -32 -20 Z" fill={col} stroke={OL} strokeWidth={SW} />
          <circle cx={-12} cy={-48} r={3} fill="#8a5a2a" /><circle cx={16} cy={-32} r={3} fill="#8a5a2a" />
          <g transform="translate(0 -50)"><Face emo={p.emo} mouth={p.mouth} blink={blink} frame={p.frame} size={0.6} eyeGap={18} /></g>
        </g>
      );
      return inner(body, 80, <>
        <Arm x={-30} y={-40} angle={la} len={26} color={col} side={-1} /><Arm x={30} y={-40} angle={ra} len={26} color={col} side={1} />
        {p.pose === "sign_score" && <g transform="translate(40 -120)"><rect x={-30} y={-30} width={60} height={50} fill="#fff" stroke={OL} strokeWidth={3} /><text x={0} y={8} textAnchor="middle" fontSize={34} fontWeight={900} fill="#d22">2</text></g>}
      </>);
    }
    case "mayor": {
      const body = (
        <g>
          <Legs spread={22} len={20} color="#e3b917" frame={p.frame} pose={p.pose} moving={p.moving} />
          <rect x={-55} y={-210} width={110} height={190} rx={30} fill="#f4c91c" stroke={OL} strokeWidth={SW} />
          <path d="M -24 -210 L -14 -260 L 14 -260 L 24 -210 Z" fill="#e63c2e" stroke={OL} strokeWidth={SW} />
          <rect x={-40} y={-305} width={80} height={45} fill="#222" stroke={OL} strokeWidth={4} /><rect x={-58} y={-265} width={116} height={10} rx={4} fill="#222" />
          <g transform="translate(0 -140)"><Face emo={p.emo} mouth={p.mouth} blink={blink} frame={p.frame} size={0.95} /></g>
          <path d="M -40 -98 q 20 -18 40 -4 q 20 -14 40 4 q -20 8 -40 -2 q -20 10 -40 2 Z" fill="#8a5a2a" stroke={OL} strokeWidth={3} />
          <path d="M -50 -60 L 50 -60" stroke="#c22" strokeWidth={10} /><circle cx={0} cy={-60} r={12} fill="#ffd54d" stroke={OL} strokeWidth={3} />
        </g>
      );
      return inner(body, 300, <><Arm x={-52} y={-130} angle={la} len={50} color="#f4c91c" side={-1} /><Arm x={52} y={-130} angle={ra} len={50} color="#f4c91c" side={1} /></>);
    }
    case "granny": {
      const body = (
        <g>
          <Legs spread={30} len={16} color="#f5d36a" frame={p.frame} pose={p.pose} moving={p.moving} />
          <path d="M -90 -16 L 80 -16 L 80 -150 Z" fill="#ffd84a" stroke={OL} strokeWidth={SW} strokeLinejoin="round" />
          {[[30, -50, 12], [55, -90, 9], [-20, -35, 8], [60, -40, 7]].map(([x, y, r], i) => <circle key={i} cx={x} cy={y} r={r} fill="#e8b92c" />)}
          <path d="M -60 -30 Q 10 -10 80 -60 L 80 -40 Q 10 10 -70 -14 Z" fill="#8c5cc7" stroke={OL} strokeWidth={3} />
          <g transform="translate(35 -82)"><Face emo={p.emo} mouth={p.mouth} blink={blink} frame={p.frame} size={0.75} eyeGap={22} /></g>
          <g transform="translate(35 -82)" fill="none" stroke="#7a5" strokeWidth={3}><circle cx={-17} cy={0} r={15} /><circle cx={17} cy={0} r={15} /></g>
        </g>
      );
      return inner(body, 160, <><Arm x={-10} y={-60} angle={la} len={40} color="#ffd84a" side={-1} /><Arm x={70} y={-70} angle={ra} len={40} color="#ffd84a" side={1} />
        <line x1={-55} y1={-80} x2={-70} y2={0} stroke="#7a4a20" strokeWidth={8} strokeLinecap="round" /></>);
    }
    case "chill": {
      const body = (
        <g>
          <Legs spread={24} len={16} color="#bfe9ff" frame={p.frame} pose={p.pose} moving={p.moving} />
          <rect x={-75} y={-170} width={150} height={150} rx={26} fill="#cfefff" opacity={0.9} stroke="#3c8db5" strokeWidth={SW} />
          <path d="M -55 -150 l 30 0 M -55 -135 l 14 0" stroke="#fff" strokeWidth={8} strokeLinecap="round" />
          <g transform="translate(0 -100)"><Face emo={"chill"} mouth={p.mouth} blink={blink} frame={p.frame} size={0.95} pupil="#1a1a1a" /></g>
          <path d="M -55 -108 h 110 v 16 q -25 18 -50 0 h -10 q -25 18 -50 0 Z" fill="#111" />
        </g>
      );
      return inner(body, 180, <><Arm x={-72} y={-90} angle={la} len={44} color="#cfefff" side={-1} /><Arm x={72} y={-90} angle={ra} len={44} color="#cfefff" side={1} /></>);
    }
    case "grape": {
      const body = (
        <g>
          <Legs spread={14} len={14} color="#7d3fb0" frame={p.frame} pose={p.pose} moving={p.moving} />
          <circle cx={0} cy={-60} r={45} fill="#8e44c9" stroke={OL} strokeWidth={SW} />
          <circle cx={-16} cy={-80} r={10} fill="#b47be0" />
          <path d="M 0 -105 q 4 -18 12 -22" stroke="#6b4a1a" strokeWidth={6} fill="none" /><path d="M 10 -125 q 20 -10 30 4 q -18 8 -30 -4" fill="#4caf50" stroke={OL} strokeWidth={3} />
          <g transform="translate(0 -64)"><Face emo={p.emo} mouth={p.mouth} blink={blink} frame={p.frame} size={0.7} eyeGap={18} /></g>
        </g>
      );
      return inner(body, 110, <><Arm x={-42} y={-60} angle={la} len={30} color="#8e44c9" side={-1} /><Arm x={42} y={-60} angle={ra} len={30} color="#8e44c9" side={1} />
        {goo && <Goo color={p.bgGoo!} w={70} />}</>);
    }
    default:
      return null;
  }
}

// ---------------------------------------------------------------- group characters & props

export function Eggs({ pose, mouth, frame }: { pose: string; mouth: string | null; frame: number }) {
  const eggs = [];
  for (let r = 0; r < 2; r++)
    for (let c = 0; c < 6; c++) {
      const i = r * 6 + c;
      const x = -250 + c * 100 + r * 20;
      const y = -60 - r * 50;
      const jit = pose === "panic" ? Math.sin(frame * 1.7 + i) * 6 : pose === "party" ? -Math.abs(Math.sin(frame / 5 + i)) * 14 : 0;
      const sw = pose === "swing" ? Math.sin(frame / 8) * 0.0 : 0;
      const sleeping = pose === "sleep";
      eggs.push(
        <g key={i} transform={`translate(${x} ${y + jit + sw})`}>
          <ellipse cx={0} cy={-45} rx={36} ry={48} fill={i === 7 ? "#f6e2c4" : "#fff7ea"} stroke={OL} strokeWidth={4} />
          <g transform="translate(0 -52)"><Face emo={sleeping ? "sleep" : pose === "panic" ? "scared" : "happy"} mouth={mouth && (i + Math.floor(frame / 4)) % 3 === 0 ? mouth : null} blink={false} frame={frame + i * 10} size={0.5} eyeGap={16} /></g>
          {pose === "party" && <PartyHat y={-90} />}
        </g>,
      );
    }
  const swing = pose === "swing" ? Math.sin(frame / 8) * 8 : 0;
  return (
    <g transform={`rotate(${swing} 0 -300)`}>
      <line x1={-300} y1={-300} x2={-300} y2={-20} stroke="#ccd" strokeWidth={pose === "swing" ? 6 : 0} />
      <line x1={330} y1={-300} x2={330} y2={-20} stroke="#ccd" strokeWidth={pose === "swing" ? 6 : 0} />
      <rect x={-320} y={-40} width={660} height={44} rx={10} fill="#e8eef2" stroke={OL} strokeWidth={4} />
      {eggs}
    </g>
  );
}

export function Prop({ id, pose, frame, extra }: { id: string; pose: string; frame: number; extra?: any }) {
  switch (id) {
    case "cake": {
      const wob = extra?.wobble ? Math.sin(frame * 0.9) * 14 * extra.wobble : 0;
      return (
        <g>
          <ellipse cx={0} cy={-8} rx={230} ry={24} fill="#dfe8ee" stroke={OL} strokeWidth={4} />
          <rect x={-200} y={-150} width={400} height={140} rx={20} fill="#ff9ec4" stroke={OL} strokeWidth={SW} />
          <path d="M -200 -120 q 25 30 50 0 q 25 30 50 0 q 25 30 50 0 q 25 30 50 0 q 25 30 50 0 q 25 30 50 0 q 25 30 50 0 q 25 30 50 0" fill="none" stroke="#fff" strokeWidth={12} />
          <rect x={-140} y={-260} width={280} height={115} rx={18} fill="#fff1f6" stroke={OL} strokeWidth={SW} />
          {[-110, -60, -10, 40, 90].map((x, i) => <circle key={i} cx={x + 10} cy={-205} r={9} fill={["#ff4f6d", "#4fc3ff", "#ffd84d", "#7dd36b", "#c58cff"][i]} />)}
          <g transform={`rotate(${wob} 0 -260)`}>
            <text x={0} y={-262} textAnchor="middle" fontSize={120} fontWeight={900} fontFamily="DejaVu Sans, sans-serif" fill="#4fc3ff" stroke={OL} strokeWidth={6} paintOrder="stroke">7</text>
            <path d={`M 0 -366 q ${-14 + Math.sin(frame) * 4} -20 0 -40 q ${14 + Math.cos(frame) * 4} 20 0 40`} fill="#ffb020" stroke="#ff7a00" strokeWidth={3} />
          </g>
        </g>
      );
    }
    case "tray":
      return <rect x={-240} y={-14} width={480} height={22} rx={8} fill="#c9d3da" stroke={OL} strokeWidth={4} />;
    case "cupcake":
      return <g><path d="M -45 0 L -55 -60 L 55 -60 L 45 0 Z" fill="#ff9ec4" stroke={OL} strokeWidth={4} /><path d="M -60 -60 q 0 -45 60 -45 q 60 0 60 45 Z" fill="#fff" stroke={OL} strokeWidth={4} />
        <rect x={-3} y={-150} width={6} height={50} fill="#e8c48a" /><path d={`M 0 -152 q -8 -12 0 -24 q 8 12 0 24`} fill="#ffb020" /></g>;
    case "jelly":
      return <path d={`M -160 0 Q -170 -70 -80 -80 Q 0 ${-100 + Math.sin(frame / 3) * (pose === "wobble" ? 10 : 2)} 80 -80 Q 170 -70 160 0 Z`} fill="#4ccf7a" opacity={0.7} stroke="#1f8a46" strokeWidth={4} />;
    case "peas": {
      const scattered = pose === "scatter";
      const out = [];
      for (let r = 0; r < 4; r++)
        for (let c = 0; c < 5 - (r % 2); c++) {
          const i = r * 5 + c;
          const bx = -110 + c * 52 + (r % 2) * 26, by = -26 - r * 46;
          const dx = scattered ? Math.cos(i * 1.7) * (120 + i * 12) : 0;
          const dy = scattered ? -by - 26 : 0;
          out.push(<circle key={i} cx={bx + dx} cy={by + dy} r={24} fill="#5cbf3a" stroke={OL} strokeWidth={4} />);
        }
      return <g opacity={scattered ? 0.9 : 1}>{out}</g>;
    }
    case "spoon":
      return <g><rect x={-10} y={-200} width={20} height={200} rx={8} fill="#c9d1d8" stroke={OL} strokeWidth={4} /><ellipse cx={0} cy={-280} rx={70} ry={100} fill="#dfe7ee" stroke={OL} strokeWidth={5} /><ellipse cx={-20} cy={-310} rx={18} ry={40} fill="#fff" opacity={0.8} /></g>;
    case "crowd": {
      const kinds = ["#e94e3c", "#f2a93b", "#78c850", "#f5f0e0", "#b35ad6", "#4fb0e0", "#f27ab0", "#e0c35a"];
      return (
        <g>
          {kinds.map((c, i) => {
            const x = -900 + i * 255;
            const clap = pose === "clap" ? -Math.abs(Math.sin(frame / 4 + i)) * 12 : Math.sin(frame / 20 + i) * 3;
            return (
              <g key={i} transform={`translate(${x} ${clap})`}>
                <rect x={-80} y={-200} width={160} height={220} rx={i % 2 ? 80 : 30} fill={c} stroke={OL} strokeWidth={SW} />
                <g transform="translate(0 -140) scale(0.9)"><Face emo="happy" mouth={null} blink={(frame + i * 13) % 120 < 4} frame={frame + i * 20} /></g>
              </g>
            );
          })}
        </g>
      );
    }
    case "hand": {
      const skin = "#f2c29b";
      const holding = pose === "hold_bottle" ? "bottle" : pose === "hold_cake" ? "cake" : null;
      return (
        <g>
          <rect x={0} y={-90} width={900} height={180} rx={70} fill={skin} stroke={OL} strokeWidth={6} />
          <rect x={700} y={-110} width={500} height={220} rx={40} fill="#3f6fd0" stroke={OL} strokeWidth={6} />
          {[-75, -25, 25, 70].map((y, i) => <rect key={i} x={pose.startsWith("grab") || holding ? -110 : -170} y={y - 22} width={pose.startsWith("grab") || holding ? 150 : 200} height={44} rx={22} fill={skin} stroke={OL} strokeWidth={5} />)}
          <rect x={20} y={-150} width={110} height={50} rx={25} fill={skin} stroke={OL} strokeWidth={5} transform="rotate(-25 40 -120)" />
          {holding === "bottle" && <g transform="translate(-120 0)"><rect x={-60} y={-200} width={120} height={330} rx={40} fill="#d8312a" stroke={OL} strokeWidth={6} /><rect x={-26} y={-250} width={52} height={60} fill="#fff" stroke={OL} strokeWidth={5} /></g>}
          {holding === "cake" && <g transform="translate(-260 160) scale(0.9)"><Prop id="cake" pose="idle" frame={frame} /></g>}
        </g>
      );
    }
    default:
      return null;
  }
}
