import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "path";
const frames = process.argv.slice(2).map(Number);
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
const browserExecutable = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome";
const composition = await selectComposition({ serveUrl, id: "Episode", browserExecutable });
for (const f of frames) {
  await renderStill({ composition, serveUrl, frame: f, output: `../out/stills/f${f}.png`, browserExecutable, scale: 0.5 });
  console.log("ok", f);
}
