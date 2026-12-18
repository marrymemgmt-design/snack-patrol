import React from "react";
import { Composition } from "remotion";
import { Episode } from "./Episode";
import { TL } from "./timeline";
export const Root: React.FC = () => (
  <Composition id="Episode" component={Episode} durationInFrames={TL.frames} fps={TL.fps} width={1920} height={1080} />
);
