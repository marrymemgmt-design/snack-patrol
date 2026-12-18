import React from "react";

const OL = "#2a1a14";
const G = 860;

function FridgeWall({ tint = "#dfeef6", ridge = "#cfe2ec" }: { tint?: string; ridge?: string }) {
  return (
    <g>
      <rect x={-400} y={-200} width={2720} height={1500} fill={tint} />
      {Array.from({ length: 16 }).map((_, i) => <rect key={i} x={-400 + i * 180} y={-200} width={14} height={1500} fill={ridge} />)}
    </g>
  );
}

function Shelf({ y = G, x0 = -400, x1 = 2320 }: { y?: number; x0?: number; x1?: number }) {
  return (
    <g>
      <rect x={x0} y={y} width={x1 - x0} height={420} fill="#bfe3f2" opacity={0.85} />
      <rect x={x0} y={y} width={x1 - x0} height={26} fill="#e9f8ff" stroke="#8fc3d8" strokeWidth={4} />
      <rect x={x0} y={y + 26} width={x1 - x0} height={10} fill="#9fd0e3" />
    </g>
  );
}

function Jar({ x, y, w, h, c, lid = "#d33", label }: { x: number; y: number; w: number; h: number; c: string; lid?: string; label?: string }) {
  return (
    <g>
      <rect x={x - w / 2} y={y - h} width={w} height={h} rx={w * 0.18} fill={c} stroke={OL} strokeWidth={5} />
      <rect x={x - w / 2 - 6} y={y - h - 30} width={w + 12} height={36} rx={8} fill={lid} stroke={OL} strokeWidth={5} />
      {label && <rect x={x - w * 0.35} y={y - h * 0.65} width={w * 0.7} height={h * 0.3} rx={6} fill="#fff8e8" stroke={OL} strokeWidth={3} />}
      <rect x={x - w / 2 + 14} y={y - h + 20} width={12} height={h * 0.6} rx={6} fill="#fff" opacity={0.35} />
    </g>
  );
}

function Bottle({ x, y, h, c }: { x: number; y: number; h: number; c: string }) {
  return (
    <g>
      <path d={`M ${x - 55} ${y} L ${x - 55} ${y - h * 0.6} Q ${x - 55} ${y - h * 0.75} ${x - 22} ${y - h * 0.82} L ${x - 22} ${y - h} L ${x + 22} ${y - h} L ${x + 22} ${y - h * 0.82} Q ${x + 55} ${y - h * 0.75} ${x + 55} ${y - h * 0.6} L ${x + 55} ${y} Z`} fill={c} stroke={OL} strokeWidth={5} />
      <rect x={x - 26} y={y - h - 26} width={52} height={28} rx={6} fill="#eee" stroke={OL} strokeWidth={4} />
    </g>
  );
}

function Magnet({ x, y, c }: { x: number; y: number; c: string }) {
  return <circle cx={x} cy={y} r={22} fill={c} stroke={OL} strokeWidth={4} />;
}

function Title({ text, y, size = 140 }: { text: string; y: number; size?: number }) {
  return (
    <g fontFamily="'Arial Black', 'Arial Rounded MT Bold', sans-serif" fontWeight={900} textAnchor="middle">
      <text x={960} y={y + 10} fontSize={size} fill={OL}>{text}</text>
      <text x={960} y={y} fontSize={size} fill="#ffd23f" stroke={OL} strokeWidth={8} paintOrder="stroke">{text}</text>
    </g>
  );
}

function Burst({ c1, c2, frame }: { c1: string; c2: string; frame: number }) {
  return (
    <g>
      <rect x={-400} y={-200} width={2720} height={1500} fill={c1} />
      <g transform={`rotate(${frame * 0.3} 960 540)`}>
        {Array.from({ length: 18 }).map((_, i) => (
          <path key={i} d={`M 960 540 L ${960 + Math.cos((i * 20 * Math.PI) / 180) * 2000} ${540 + Math.sin((i * 20 * Math.PI) / 180) * 2000} L ${960 + Math.cos(((i * 20 + 10) * Math.PI) / 180) * 2000} ${540 + Math.sin(((i * 20 + 10) * Math.PI) / 180) * 2000} Z`} fill={c2} />
        ))}
      </g>
    </g>
  );
}

export function Background({ id, frame }: { id: string; frame: number }) {
  switch (id) {
    case "title":
    case "theme":
    case "end_card":
      return <Burst c1="#4fb0ff" c2="#6cc3ff" frame={frame} />;
    case "hq":
    case "hq_training":
      return (
        <g>
          <rect x={-400} y={-200} width={2720} height={1500} fill="#ffe9a6" />
          <rect x={-400} y={-200} width={2720} height={180} fill="#f5d77a" />
          <path d="M -400 -20 L 2320 -20" stroke="#d9b54f" strokeWidth={12} />
          <rect x={300} y={140} width={620} height={380} rx={20} fill="#fff7dc" stroke={OL} strokeWidth={6} />
          <text x={610} y={200} textAnchor="middle" fontSize={40} fontWeight={900} fill="#c0392b" fontFamily="Arial Black, sans-serif">FRIDGE MAP</text>
          <path d="M 360 260 h 500 M 360 360 h 500 M 360 460 h 500" stroke="#9cc6d8" strokeWidth={6} />
          <Magnet x={420} y={300} c="#ff5252" /><Magnet x={700} y={400} c="#4caf50" /><Magnet x={560} y={480} c="#2196f3" /><Magnet x={820} y={300} c="#ffc107" />
          <g transform="translate(1250 860)">
            <ellipse cx={0} cy={-80} rx={110} ry={36} fill="#c0392b" stroke={OL} strokeWidth={5} />
            <rect x={-110} y={-80} width={220} height={60} fill="#e74c3c" stroke={OL} strokeWidth={5} />
            <rect x={-60} y={-260} width={120} height={180} rx={20} fill="#e74c3c" stroke={OL} strokeWidth={5} />
          </g>
          <g transform="translate(1580 300)">
            <rect x={-90} y={0} width={180} height={20} fill="#a0703a" stroke={OL} strokeWidth={4} />
            {[-60, -20, 20, 60].map((x, i) => <rect key={i} x={x - 4} y={-150} width={8} height={150} fill="#e8c48a" stroke={OL} strokeWidth={2} />)}
          </g>
          <rect x={-400} y={G} width={2720} height={400} fill="#f2cf63" />
          <rect x={-400} y={G} width={2720} height={20} fill="#ffe28a" stroke="#c9a640" strokeWidth={4} />
          {id === "hq_training" && (
            <g>
              {[700, 1500].map((x, i) => <g key={i}><rect x={x - 80} y={G - 90} width={10} height={90} fill="#e8c48a" stroke={OL} strokeWidth={3} /><rect x={x + 70} y={G - 90} width={10} height={90} fill="#e8c48a" stroke={OL} strokeWidth={3} /><rect x={x - 90} y={G - 100} width={180} height={14} rx={6} fill="#e8c48a" stroke={OL} strokeWidth={3} /></g>)}
              <rect x={1450} y={540} width={360} height={24} rx={10} fill="#bdc3c7" stroke={OL} strokeWidth={4} />
            </g>
          )}
        </g>
      );
    case "middle_shelf":
    case "party":
    case "middle_shelf_left":
      return (
        <g>
          <FridgeWall />
          {id !== "middle_shelf_left" ? (
            <g>
              <Jar x={140} y={G} w={200} h={300} c="#f6a5c0" lid="#e0457b" label="j" />
              <Bottle x={420} y={G} h={480} c="#fff2c8" />
              <Jar x={1680} y={G} w={240} h={260} c="#ffcf6e" lid="#8d6e63" label="j" />
              <rect x={1880} y={G - 520} width={260} height={520} fill="#ffffff" stroke={OL} strokeWidth={5} />
              <path d="M 1880 340 L 2010 240 L 2140 340" fill="#e3f2fd" stroke={OL} strokeWidth={5} />
              <rect x={1910} y={480} width={200} height={120} fill="#64b5f6" stroke={OL} strokeWidth={4} />
            </g>
          ) : (
            <g>
              <Jar x={200} y={G} w={220} h={280} c="#a5d6a7" lid="#2e7d32" label="j" />
              <Jar x={1720} y={G} w={200} h={340} c="#ef9a9a" lid="#b71c1c" label="j" />
              <rect x={1350} y={G - 160} width={180} height={160} rx={20} fill="#fff" stroke={OL} strokeWidth={5} />
            </g>
          )}
          <Shelf />
          {id === "party" && (
            <g>
              <path d="M -100 120 Q 480 260 960 120 Q 1440 260 2020 120" stroke="#ff5fa2" strokeWidth={10} fill="none" />
              {Array.from({ length: 16 }).map((_, i) => <path key={i} d={`M ${-60 + i * 135} ${150 + Math.sin(i) * 10} l 30 60 l 30 -60 Z`} fill={["#ffd23f", "#4fc3ff", "#7dd36b", "#ff7a59"][i % 4]} stroke={OL} strokeWidth={3} />)}
            </g>
          )}
        </g>
      );
    case "back_shelf":
      return (
        <g>
          <rect x={-400} y={-200} width={2720} height={1500} fill="#2b2f4a" />
          {Array.from({ length: 8 }).map((_, i) => <rect key={i} x={-300 + i * 320} y={-200} width={14} height={1500} fill="#24283f" />)}
          <g opacity={0.55}>
            <rect x={60} y={G - 260} width={260} height={260} rx={30} fill="#4a4f6b" stroke="#111" strokeWidth={5} />
            <rect x={1580} y={G - 200} width={300} height={200} rx={30} fill="#4a4f6b" stroke="#111" strokeWidth={5} />
          </g>
          <g stroke="#cfd8ff" strokeWidth={3} opacity={0.35} fill="none">
            <path d="M 0 0 Q 200 150 420 40 M 0 0 Q 120 250 260 330 M 1920 0 Q 1700 160 1500 60 M 1920 0 Q 1800 260 1650 330" />
            <path d="M 120 80 Q 200 140 300 100 M 1750 100 Q 1700 160 1620 150" />
          </g>
          <rect x={-400} y={G} width={2720} height={420} fill="#3c4466" />
          <rect x={-400} y={G} width={2720} height={20} fill="#56608c" />
        </g>
      );
    case "shelf_edge":
      return (
        <g>
          <FridgeWall />
          <Jar x={500} y={G} w={200} h={260} c="#fff59d" lid="#f9a825" label="j" />
          <rect x={-400} y={G} width={2300} height={420} fill="#bfe3f2" opacity={0.85} />
          <rect x={-400} y={G} width={2300} height={26} fill="#e9f8ff" stroke="#8fc3d8" strokeWidth={4} />
          <rect x={1900} y={G - 2} width={500} height={460} fill="#9fc7d8" opacity={0.4} />
        </g>
      );
    case "jam_shelf":
      return (
        <g>
          <FridgeWall tint="#d6e8f2" />
          <Jar x={1500} y={G} w={240} h={300} c="#e57373" lid="#c62828" label="j" />
          <Shelf />
          <ellipse cx={960} cy={G + 14} rx={300} ry={40} fill="#c4122f" stroke={OL} strokeWidth={4} />
        </g>
      );
    case "jar_alley":
      return (
        <g>
          <FridgeWall />
          {[[200, 520, "#ffcc80"], [520, 380, "#c5e1a5"], [860, 560, "#f48fb1"], [1220, 420, "#b39ddb"], [1560, 600, "#80deea"], [1860, 360, "#ffe082"]].map(([x, h, c], i) => (
            <Jar key={i} x={x as number} y={G} w={240} h={h as number} c={c as string} lid="#795548" label="j" />
          ))}
          <Shelf />
        </g>
      );
    case "freezer":
      return (
        <g>
          <rect x={-400} y={-200} width={2720} height={1500} fill="#bfe6ff" />
          <path d="M -400 700 Q 100 380 500 620 Q 900 300 1300 600 Q 1700 360 2320 640 L 2320 1300 L -400 1300 Z" fill="#e8f7ff" stroke="#8cc8e8" strokeWidth={5} />
          <g>
            {Array.from({ length: 24 }).map((_, i) => <circle key={i} cx={1500 + (i % 6) * 48 - Math.floor(i / 6) * 24} cy={G - 30 - Math.floor(i / 6) * 42} r={24} fill="#6cc04a" stroke={OL} strokeWidth={4} />)}
          </g>
          <rect x={-400} y={G} width={2720} height={420} fill="#f2fbff" />
          <rect x={200} y={-60} width={320} height={140} rx={10} fill="#9ccbe4" stroke={OL} strokeWidth={5} />
          {[0, 1, 2, 3].map((i) => <rect key={i} x={225} y={-40 + i * 30} width={270} height={12} rx={6} fill="#6aa6c8" />)}
        </g>
      );
    case "crisper":
      return (
        <g>
          <rect x={-400} y={-200} width={2720} height={1500} fill="#d9f2d0" />
          {[100, 420, 1500, 1800].map((x, i) => <g key={i}>{[0, 1, 2].map((j) => <path key={j} d={`M ${x - 140 + j * 20} ${G} Q ${x - 200 + j * 60} ${400 - j * 40} ${x + j * 30} ${300 + j * 30} Q ${x + 160 - j * 20} ${420} ${x + 140 - j * 10} ${G} Z`} fill={j % 2 ? "#7cc56b" : "#5fae4f"} stroke={OL} strokeWidth={4} />)}</g>)}
          {[1180, 1320].map((x, i) => <g key={i}><path d={`M ${x - 40} ${G} L ${x} ${G - 420 + i * 80} L ${x + 40} ${G} Z`} fill="#ff8f2e" stroke={OL} strokeWidth={5} /><path d={`M ${x} ${G - 420 + i * 80} l -20 -60 M ${x} ${G - 420 + i * 80} l 20 -60 M ${x} ${G - 420 + i * 80} l 0 -70`} stroke="#3e9b3e" strokeWidth={10} strokeLinecap="round" /></g>)}
          <rect x={-400} y={G} width={2720} height={420} fill="#c8e6c9" />
          <rect x={-400} y={G} width={2720} height={20} fill="#e8f5e9" stroke="#81c784" strokeWidth={4} />
        </g>
      );
    case "olive_jar":
      return (
        <g>
          <rect x={-400} y={-200} width={2720} height={1500} fill="#b8cf7a" />
          <rect x={-400} y={-200} width={2720} height={1500} fill="#e8f0c0" opacity={0.35} />
          {Array.from({ length: 14 }).map((_, i) => <g key={i} transform={`translate(${(i * 313) % 2100 - 100} ${200 + ((i * 197) % 900) + Math.sin(frame / 30 + i) * 12})`}><ellipse rx={70} ry={52} fill="#476b22" stroke={OL} strokeWidth={4} /><circle cx={0} cy={-6} r={16} fill="#d63a2a" /></g>)}
          {Array.from({ length: 20 }).map((_, i) => <circle key={"b" + i} cx={(i * 137) % 1920} cy={1080 - ((frame * 3 + i * 90) % 1200)} r={8 + (i % 3) * 4} fill="none" stroke="#fff" strokeWidth={3} opacity={0.6} />)}
          <rect x={-400} y={-200} width={120} height={1500} fill="#fff" opacity={0.18} />
        </g>
      );
    case "door_shelves":
      return (
        <g>
          <rect x={-400} y={-200} width={2720} height={1500} fill="#e3eef4" />
          <rect x={-400} y={560} width={2720} height={40} fill="#cddde6" />
          <Bottle x={180} y={G} h={520} c="#c8e6c9" />
          <Bottle x={1950} y={G} h={600} c="#ffe0b2" />
          <rect x={-400} y={G} width={2720} height={420} fill="#d2e4ee" />
          <rect x={-400} y={G} width={2720} height={60} fill="#e9f5fb" stroke="#9cc0d2" strokeWidth={4} />
          <rect x={-400} y={G + 60} width={2720} height={80} fill="#bcd4e2" opacity={0.6} />
        </g>
      );
    default:
      return <FridgeWall />;
  }
}

export { Title };
