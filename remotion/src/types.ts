// The motion plan (motion.json) that tools/motion_layer.py hands to Remotion.
// Times are seconds in the cartoon reel. Positions are pixels on the 1080x1920 frame.
// Full description and rules: rules/shorts-make.md "Remotion motion layer".

export type Lang = "bn" | "hi";

type Base = {
  at: number; // start time (s)
  dur?: number; // how long it stays (s)
  sfx?: string; // optional sound from music/sfx (file name without .ogg), played at `at`
};

export type MotionEvent = Base &
  (
    | { type: "pop"; x: number; y: number; emoji?: string; text?: string; size?: number; color?: string }
    | { type: "tape"; x: number; y: number; text: string; color?: "yellow" | "red" | "green" | "blue"; rot?: number; size?: number }
    | { type: "callout"; x: number; y: number; text: string; arrow?: "down" | "up" | "left" | "right"; size?: number }
    | { type: "stamp"; x: number; y: number; text: string; color?: string; size?: number }
    | { type: "counter"; x: number; y: number; from?: number; to: number; prefix?: string; suffix?: string; size?: number; group?: boolean /* 1,00,000 style; off for years/helplines */ }
    | { type: "zoom"; scale?: number }
    | { type: "shake"; strength?: number }
    | { type: "flash"; color?: string }
    | { type: "particles"; kind?: "sparkle" | "confetti" | "hearts" | "rain" | "question" }
  );

export type Sfx = { at: number; name: string; volume?: number };

export type MotionPlan = {
  video: string; // file inside public/ (the wrapper copies the cartoon reel to public/_job/)
  durationSec: number;
  width?: number; // from the cartoon reel: 1080x1920 Shorts, 1920x1080 long videos
  height?: number;
  lang?: Lang;
  events: MotionEvent[];
  sfx?: Sfx[];
};
