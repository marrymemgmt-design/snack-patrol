import React from "react";
import { AbsoluteFill, Audio, staticFile, useCurrentFrame } from "remotion";
import { Background, Title } from "./bgs";
import { Character, Eggs, Prop } from "./chars";
import { activeFx, anyFxInScene, beatAt, camAt, charStates, mouthAt, sceneAt, FPS } from "./timeline";

const OL = "#2a1a14";
const PEOPLE = new Set(["marco", "brocco", "poppy", "lord", "crumb1", "crumb2", "crumb3", "mayor", "granny", "chill", "grape"]);
const BACK_PROPS = new Set(["jelly", "spoon", "tray", "cake", "cupcake", "peas"]);

function rand(n: number) {
  const x = Math.sin(n * 12.9898) * 43758.5453;
  return x - Math.floor(x);
}

function Lighting({ light, golden }: { light: string; golden: number }) {
  const tint: Record<string, string> = {
    dark: "rgba(40,70,150,0.16)", spooky: "rgba(70,30,110,0.30)", icy: "rgba(120,200,255,0.12)",
    party: "rgba(255,170,80,0.10)", bright: "rgba(0,0,0,0)",
  };
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: tint[light] ?? "rgba(0,0,0,0)" }} />
      {light !== "bright" && <AbsoluteFill style={{ background: "radial-gradient(ellipse at center, rgba(0,0,0,0) 62%, rgba(0,0,30,0.32) 100%)" }} />}
      {golden > 0 && <AbsoluteFill style={{ background: `linear-gradient(100deg, rgba(255,210,120,${0.05 * golden}) 0%, rgba(255,190,80,${0.30 * golden}) 100%)`, mixBlendMode: "screen" }} />}
      {golden > 0 && <AbsoluteFill style={{ background: `radial-gradient(ellipse at 100% 40%, rgba(255,240,190,${0.45 * golden}) 0%, rgba(255,220,140,0) 60%)` }} />}
    </AbsoluteFill>
  );
}

function Particles({ kind, frame }: { kind: string; frame: number }) {
  const n = kind === "confetti" ? 70 : kind === "snow" ? 90 : 40;
  const out = [];
  for (let i = 0; i < n; i++) {
    const x = rand(i) * 1920 + Math.sin(frame / 20 + i) * 30;
    const speed = kind === "dust" ? 0.4 : kind === "snow" ? 2.2 : 4;
    const y = ((rand(i + 100) * 1200 + frame * speed * (0.6 + rand(i + 7))) % 1200) - 60;
    if (kind === "confetti") {
      const c = ["#ff5fa2", "#ffd23f", "#4fc3ff", "#7dd36b", "#ff7a59", "#b388ff"][i % 6];
      out.push(<rect key={i} x={x} y={y} width={14} height={22} fill={c} transform={`rotate(${frame * 6 + i * 40} ${x} ${y})`} />);
    } else if (kind === "snow") out.push(<circle key={i} cx={x} cy={y} r={3 + rand(i + 3) * 5} fill="#fff" opacity={0.9} />);
    else out.push(<circle key={i} cx={x} cy={1080 - y} r={2 + rand(i + 3) * 3} fill="#d9c8ff" opacity={0.35} />);
  }
  return <svg width={1920} height={1080} style={{ position: "absolute" }}>{out}</svg>;
}

function SpeedLines({ frame, slow }: { frame: number; slow?: boolean }) {
  const out = [];
  for (let i = 0; i < 26; i++) {
    const y = rand(i) * 1080;
    const len = 300 + rand(i + 1) * 500;
    const x = ((frame * (slow ? 12 : 60) + rand(i + 2) * 2400) % 2600) - 400;
    out.push(<rect key={i} x={1920 - x} y={y} width={len} height={6 + rand(i + 4) * 8} rx={4} fill="#fff" opacity={0.55} />);
  }
  return <svg width={1920} height={1080} style={{ position: "absolute" }}>{out}</svg>;
}

function TextCard({ lines, p }: { lines: { t: string; size: number; y: number; c?: string }[]; p: number }) {
  const sc = Math.min(1, p * 4);
  const pop = sc < 1 ? 0.6 + sc * 0.5 : 1;
  return (
    <svg width={1920} height={1080} style={{ position: "absolute" }}>
      <g transform={`translate(960 0) scale(${pop}) translate(-960 0)`} opacity={Math.min(1, p * 6)}>
        {lines.map((l, i) => (
          <g key={i} fontFamily="'Arial Black', 'DejaVu Sans', sans-serif" fontWeight={900} textAnchor="middle">
            <text x={960} y={l.y + 8} fontSize={l.size} fill={OL}>{l.t}</text>
            <text x={960} y={l.y} fontSize={l.size} fill={l.c ?? "#ffd23f"} stroke={OL} strokeWidth={l.size / 14} paintOrder="stroke">{l.t}</text>
          </g>
        ))}
      </g>
    </svg>
  );
}

export const Episode: React.FC = () => {
  const frame = useCurrentFrame();
  const scene = sceneAt(frame);
  const sf = frame - scene.f0;
  const SPREAD = scene.bg === "title" || scene.bg === "end_card" || scene.bg === "theme" ? 1.0 : 1.2;
  const states = charStates(scene, frame);
  for (const st of Object.values(states)) st.x = 960 + (st.x - 960) * SPREAD;
  const cam0 = camAt(scene, frame);
  const cam = { ...cam0, x: 960 + (cam0.x - 960) * SPREAD };
  const { beat } = beatAt(scene, frame);
  const fxs = activeFx(scene, frame).map((f) => f.fx);
  const fxLocal = frame - beat.f0;
  const fxP = (frame - beat.f0) / Math.max(1, beat.f1 - beat.f0);

  // golden door light
  let golden = 0;
  const gStart = anyFxInScene(scene, frame, "door_glow_start");
  const gEnd = anyFxInScene(scene, frame, "door_glow_end");
  if (fxs.includes("golden") || fxs.includes("golden_note")) golden = 1;
  else if (fxs.includes("door_glow_start")) golden = Math.min(1, fxLocal / (FPS * 0.8));
  else if (fxs.includes("door_glow_end")) golden = Math.max(0, 1 - fxLocal / (FPS * 0.4));
  void gStart; void gEnd;

  // shake
  let shake = 0;
  if (fxs.includes("shake")) shake = 18 * (1 - fxP);
  if (fxs.includes("shake_small")) shake = 8 * (1 - fxP);
  if (fxs.includes("footsteps_shake")) shake = (fxLocal % 20) < 5 ? 7 : 0;
  const shx = shake ? (rand(frame) - 0.5) * 2 * shake : 0;
  const shy = shake ? (rand(frame + 50) - 0.5) * 2 * shake : 0;

  const goo = scene.bg === "jam_shelf" ? "#c4122f" : scene.bg === "door_shelves" ? "#4ccf7a" : undefined;
  const wobble = fxs.includes("candle_wobble") ? Math.max(0, 1 - fxP * 0.7) : 0;

  const entries = Object.entries(states).filter(([, s]) => s.vis !== false);
  const back = entries.filter(([k]) => BACK_PROPS.has(k));
  const people = entries.filter(([k]) => PEOPLE.has(k) || k === "eggs").sort((a, b) => a[1].y - b[1].y);
  const hand = states["hand"];
  const crowd = states["crowd"];

  const renderEntity = (k: string, s: any) => {
    const K = PEOPLE.has(k) ? 1.4 : k === "eggs" ? 1.15 : k === "crowd" ? 1.0 : k === "cake" || k === "tray" ? 1.25 : 1.4;
    const sc = s.s * K;
    const tr = `translate(${s.x} ${s.y}) rotate(${s.rot || 0} 0 ${-80 * sc}) scale(${sc * (s.f < 0 ? -1 : 1)} ${sc})`;
    if (k === "eggs") return <g key={k} transform={tr}><Eggs pose={s.pose} mouth={mouthAt(scene, frame, "eggs")} frame={frame} /></g>;
    if (PEOPLE.has(k)) {
      return (
        <g key={k} transform={tr}>
          <ellipse cx={0} cy={0} rx={70} ry={12} fill="#000" opacity={s.y > 700 ? 0.15 : 0} />
          <Character id={k} pose={s.pose} emo={s.emo} mouth={mouthAt(scene, frame, k)} frame={frame} moving={s.moving} hair={s.hair} bgGoo={goo} />
        </g>
      );
    }
    return <g key={k} transform={tr}><Prop id={k} pose={s.pose} frame={frame} extra={{ wobble }} /></g>;
  };

  // ropes
  const brocco = states["brocco"];
  let rope: React.ReactNode = null;
  const ropeTarget = fxs.includes("rope_to_tray") ? states["tray"] : fxs.includes("rope_to_grape") ? states["grape"] : fxs.includes("rope_up") ? { x: (brocco?.x ?? 0) + 150, y: 80 } as any : null;
  if (brocco && ropeTarget) {
    const sx = brocco.x + 70 * (brocco.f < 0 ? -1 : 1), sy = brocco.y - 150;
    const reach = Math.min(1, fxLocal / 8);
    const ex = sx + ((ropeTarget.x - 150) - sx) * reach, ey = sy + ((ropeTarget.y - 40) - sy) * reach;
    rope = <path d={`M ${sx} ${sy} Q ${(sx + ex) / 2} ${Math.max(sy, ey) + 40} ${ex} ${ey}`} stroke="#f4ead2" strokeWidth={6} fill="none" />;
  }

  const lord = states["lord"];
  const marsh = anyFxInScene(scene, frame, "marshmallow");

  const z = cam.zoom;
  const worldT = `translate(${960 + shx} ${540 + shy}) scale(${z}) translate(${-cam.x} ${-cam.y})`;

  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <svg width={1920} height={1080} viewBox="0 0 1920 1080" style={{ position: "absolute" }}>
        <g transform={worldT}>
          <Background id={scene.bg} frame={frame} />
          {fxs.includes("frost_plan") && (
            <g transform="translate(960 380)" stroke="#fff" strokeWidth={8} fill="none" strokeLinecap="round" opacity={0.85}>
              <circle cx={-260} cy={0} r={40} strokeDasharray={`${Math.min(260, fxLocal * 8)} 400`} />
              <path d={`M -200 0 L ${-200 + Math.min(380, fxLocal * 10)} 0`} />
              <path d="M 160 -40 L 200 0 L 160 40" opacity={fxLocal > 40 ? 1 : 0} />
              <rect x={240} y={-60} width={120} height={100} rx={20} opacity={fxLocal > 55 ? 1 : 0} />
            </g>
          )}
          {scene.bg === "shelf_edge" && fxs.includes("sign_back_shelf") || (scene.id === "marco_alone" && sf > 60) ? (
            <g transform="translate(1600 700)"><rect x={-10} y={0} width={20} height={160} fill="#8d6e63" /><rect x={-150} y={-70} width={300} height={80} rx={10} fill="#fff59d" stroke={OL} strokeWidth={5} />
              <text x={0} y={-18} textAnchor="middle" fontSize={34} fontWeight={900} fontFamily="Arial Black, sans-serif" fill="#5d4037">BACK SHELF &lt;</text></g>
          ) : null}
          {back.map(([k, s]) => renderEntity(k, s))}
          {marsh && lord && <g transform={`translate(${lord.x} ${860})`}><rect x={-120} y={-70} width={240} height={80} rx={34} fill="#fff" stroke={OL} strokeWidth={5} /></g>}
          {rope}
          {people.map(([k, s]) => renderEntity(k, s))}
          {fxs.includes("jam_splash") && Array.from({ length: 12 }).map((_, i) => {
            const t = Math.min(1, fxLocal / 18);
            return <circle key={i} cx={960 + Math.cos(i * 0.5 + 3.5) * 240 * t} cy={840 - Math.sin(i * 0.26 + 0.2) * 260 * t + t * t * 120} r={14 - t * 6} fill="#c4122f" stroke={OL} strokeWidth={2} />;
          })}
          {fxs.includes("snow_puff") && Array.from({ length: 10 }).map((_, i) => <circle key={i} cx={700 + Math.cos(i) * 150 * Math.min(1, fxLocal / 10)} cy={820 - Math.abs(Math.sin(i)) * 120 * Math.min(1, fxLocal / 10)} r={40} fill="#fff" opacity={1 - fxP} />)}
          {crowd && crowd.vis !== false && renderEntity("crowd", crowd)}
          {hand && hand.vis !== false && <g transform={`translate(${hand.x} ${hand.y})`}><Prop id="hand" pose={hand.pose} frame={frame} /></g>}
        </g>
      </svg>

      {(scene.bg === "freezer" || fxs.includes("snowfall")) && <Particles kind="snow" frame={frame} />}
      {(scene.light === "party") && <Particles kind="confetti" frame={frame} />}
      {scene.light === "spooky" && <Particles kind="dust" frame={frame} />}
      {(fxs.includes("speedlines") || fxs.includes("slowmo_speedlines")) && <SpeedLines frame={frame} slow={fxs.includes("slowmo_speedlines")} />}

      <Lighting light={scene.light} golden={golden} />

      {fxs.includes("frost") && <AbsoluteFill style={{ background: `radial-gradient(ellipse at center, rgba(255,255,255,0) 40%, rgba(220,245,255,${0.8 * Math.min(1, fxP * 2)}) 100%)` }} />}
      {fxs.includes("lightning") && fxLocal < 10 && fxLocal % 4 < 2 && <AbsoluteFill style={{ background: "rgba(200,170,255,0.55)" }} />}
      {fxs.includes("flash") && <AbsoluteFill style={{ background: `rgba(255,255,255,${Math.max(0, 0.9 - fxLocal / 8)})` }} />}

      {fxs.includes("muffled_voices") && <TextCard p={fxP} lines={[{ t: "\u201CWho wants CAKE?!\u201D", size: 90, y: 200, c: "#fff" }]} />}
      {scene.id === "title" && <TextCard p={sf / 30} lines={[{ t: "SNACK PATROL", size: 190, y: 330 }, { t: "Episode 1: The Cake Caper", size: 70, y: 450, c: "#fff" }]} />}
      {fxs.includes("theme_title") && <TextCard p={fxP} lines={[{ t: "SNACK PATROL!", size: 200, y: 560 }]} />}
      {fxs.includes("theme_marco") && <TextCard p={fxP} lines={[{ t: "MARCO MEATBALL", size: 110, y: 260, c: "#ff8a65" }]} />}
      {fxs.includes("theme_brocco") && <TextCard p={fxP} lines={[{ t: "BROCCO", size: 130, y: 260, c: "#9ad15f" }]} />}
      {fxs.includes("theme_poppy") && <TextCard p={fxP} lines={[{ t: "POPPY POPCORN", size: 110, y: 260, c: "#fff3c4" }]} />}
      {fxs.includes("theme_villain") && <TextCard p={fxP} lines={[{ t: "vs. THE LEFTOVER LORD", size: 100, y: 260, c: "#b39dff" }]} />}
      {fxs.includes("theme_logo") && <TextCard p={fxP} lines={[{ t: "SNACK PATROL", size: 200, y: 330 }, { t: "When the light goes out... we roll out!", size: 56, y: 430, c: "#fff" }]} />}
      {scene.id === "end" && <TextCard p={sf / 30} lines={[{ t: "THE END", size: 170, y: 300 }, { t: "Snack Patrol will return!", size: 72, y: 420, c: "#fff" }, { t: "Subscribe for more episodes", size: 54, y: 520, c: "#ffd23f" }]} />}

      {/* scene cut: quick fade from black at scene start */}
      {sf < 6 && scene.f0 > 0 && <AbsoluteFill style={{ background: `rgba(0,0,0,${1 - sf / 6})` }} />}

      <Audio src={staticFile("mix.wav")} />
    </AbsoluteFill>
  );
};
