import { Composition } from "remotion";
import { MotionLayer } from "./MotionLayer";
import type { MotionPlan } from "./types";

const preview: MotionPlan = {
  video: "_job/base.mp4",
  durationSec: 10,
  lang: "bn",
  events: [],
};

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="MotionLayer"
      component={MotionLayer}
      fps={30}
      width={1080}
      height={1920}
      durationInFrames={300}
      defaultProps={preview}
      calculateMetadata={({ props }) => ({
        durationInFrames: Math.max(1, Math.round(props.durationSec * 30)),
        width: props.width ?? 1080,
        height: props.height ?? 1920,
      })}
    />
  );
};
