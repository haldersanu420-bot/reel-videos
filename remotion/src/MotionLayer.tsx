import React from "react";
import { Audio, Video } from "@remotion/media";
import {
  AbsoluteFill,
  Easing,
  Sequence,
  interpolate,
  random,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { loadFont } from "@remotion/fonts";
import "@fontsource/noto-sans-devanagari/700.css";
import type { Lang, MotionEvent, MotionPlan } from "./types";

loadFont({ family: "Hind Siliguri", url: staticFile("_job/HindSiliguri-Bold.ttf") /* copied from fonts/ by tools/motion_layer.py */, weight: "700" });

const fontFor = (lang: Lang | undefined) =>
  lang === "hi" ? "'Noto Sans Devanagari', sans-serif" : "'Hind Siliguri', sans-serif";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const OUTLINE = "#1E1410"; // same dark outline as the cartoon characters

// Overlays stay inside the safe box: below the headline/badge strip, above the caption band,
// clear of YouTube's right-edge buttons. The cartoon reel owns everything outside it.
// Shorts 1080x1920: below the headline, above the captions, clear of the right-edge buttons.
// Long videos 1920x1080: below the badge/headline strip, above the captions.
const SAFE_PORTRAIT = { left: 110, right: 870, top: 540, bottom: 1360 };
const SAFE_LANDSCAPE = { left: 170, right: 1750, top: 230, bottom: 800 };
const useSafe = () => {
  const { width, height } = useVideoConfig();
  return width > height ? SAFE_LANDSCAPE : SAFE_PORTRAIT;
};
// Zoom is capped so the cartoon's own captions and headline never leave the frame.
export const MAX_ZOOM = 1.08;

const TAPE: Record<string, [string, string]> = {
  yellow: ["#FFD23F", OUTLINE],
  red: ["#E63946", "#FFFFFF"],
  green: ["#2A9D8F", "#FFFFFF"],
  blue: ["#3A86FF", "#FFFFFF"],
};

// spring in, hold, quick shrink out
const useInOut = (dur: number) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const inn = spring({ frame, fps, config: { damping: 11, stiffness: 170 } });
  const out = interpolate(frame, [dur * fps - 6, dur * fps], [1, 0], { ...clamp, easing: Easing.in(Easing.cubic) });
  return { k: inn * out, frame, fps };
};

const Anchor: React.FC<{ x: number; y: number; children: React.ReactNode; style?: React.CSSProperties }> = ({ x, y, children, style }) => {
  const S = useSafe();
  const left = Math.min(S.right, Math.max(S.left, x));
  const top = Math.min(S.bottom, Math.max(S.top, y));
  return <div style={{ position: "absolute", left, top, transform: "translate(-50%, -50%)", ...style }}>{children}</div>;
};

const textStyle = (font: string, size: number, color: string): React.CSSProperties => ({
  fontFamily: font,
  fontWeight: 700,
  fontSize: size,
  lineHeight: 1.25,
  color,
  whiteSpace: "nowrap",
});

const Pop: React.FC<{ e: Extract<MotionEvent, { type: "pop" }>; font: string }> = ({ e, font }) => {
  const { k, frame } = useInOut(e.dur ?? 1.6);
  const wobble = Math.sin(frame / 5) * 4;
  return (
    <Anchor x={e.x} y={e.y}>
      <div style={{ transform: `scale(${k}) rotate(${wobble}deg)`, textAlign: "center" }}>
        {e.emoji ? <div style={{ fontSize: e.size ?? 170, lineHeight: 1, filter: "drop-shadow(0 10px 14px rgba(0,0,0,0.35))" }}>{e.emoji}</div> : null}
        {e.text ? (
          <div style={{ ...textStyle(font, (e.size ?? 170) * 0.42, e.color ?? "#FFFFFF"), WebkitTextStroke: `10px ${OUTLINE}`, paintOrder: "stroke fill" }}>{e.text}</div>
        ) : null}
      </div>
    </Anchor>
  );
};

const Tape: React.FC<{ e: Extract<MotionEvent, { type: "tape" }>; font: string }> = ({ e, font }) => {
  const { frame, fps } = useInOut(e.dur ?? 1.8);
  const dur = (e.dur ?? 1.8) * fps;
  // slaps in from the side, then peels off
  const slide = spring({ frame, fps, config: { damping: 14, stiffness: 220 } });
  const off = interpolate(frame, [dur - 7, dur], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  const [bg, fg] = TAPE[e.color ?? "yellow"];
  const rot = e.rot ?? -5;
  return (
    <Anchor x={e.x} y={e.y}>
      <div
        style={{
          ...textStyle(font, e.size ?? 72, fg),
          background: bg,
          padding: "10px 44px 14px",
          border: `6px solid ${OUTLINE}`,
          boxShadow: "0 12px 0 rgba(0,0,0,0.25)",
          transform: `translateX(${(1 - slide) * -700 + off * 900}px) rotate(${rot + (1 - slide) * -10}deg)`,
          clipPath: "polygon(2% 0, 98% 4%, 100% 50%, 97% 100%, 1% 96%, 0 50%)",
        }}
      >
        {e.text}
      </div>
    </Anchor>
  );
};

const ARROW: Record<string, string> = { down: "⬇", up: "⬆", left: "⬅", right: "➡" };
const Callout: React.FC<{ e: Extract<MotionEvent, { type: "callout" }>; font: string }> = ({ e, font }) => {
  const { k, frame } = useInOut(e.dur ?? 1.8);
  const bounce = Math.sin(frame / 4) * 12;
  const a = e.arrow ?? "down";
  const vertical = a === "down" || a === "up";
  return (
    <Anchor x={e.x} y={e.y}>
      <div style={{ transform: `scale(${k})`, display: "flex", flexDirection: vertical ? "column" : "row", alignItems: "center", gap: 6 }}>
        {a === "up" || a === "left" ? <div style={{ fontSize: 90, transform: `translate${vertical ? "Y" : "X"}(${-bounce}px)` }}>{ARROW[a]}</div> : null}
        <div style={{ ...textStyle(font, e.size ?? 60, OUTLINE), background: "#FFF8E7", border: `6px solid ${OUTLINE}`, borderRadius: 34, padding: "6px 30px 10px" }}>{e.text}</div>
        {a === "down" || a === "right" ? <div style={{ fontSize: 90, transform: `translate${vertical ? "Y" : "X"}(${bounce}px)` }}>{ARROW[a]}</div> : null}
      </div>
    </Anchor>
  );
};

const Stamp: React.FC<{ e: Extract<MotionEvent, { type: "stamp" }>; font: string }> = ({ e, font }) => {
  const { frame, fps } = useInOut(e.dur ?? 1.6);
  const dur = (e.dur ?? 1.6) * fps;
  const slam = interpolate(frame, [0, 5], [2.6, 1], { ...clamp, easing: Easing.in(Easing.quad) });
  const op = interpolate(frame, [0, 3, dur - 6, dur], [0, 1, 1, 0], clamp);
  const c = e.color ?? "#E63946";
  return (
    <Anchor x={e.x} y={e.y}>
      <div style={{ ...textStyle(font, e.size ?? 96, c), border: `10px solid ${c}`, borderRadius: 22, padding: "0 34px 8px", transform: `scale(${slam}) rotate(-12deg)`, opacity: op * 0.92, background: "rgba(255,255,255,0.35)" }}>
        {e.text}
      </div>
    </Anchor>
  );
};

const Counter: React.FC<{ e: Extract<MotionEvent, { type: "counter" }>; font: string }> = ({ e, font }) => {
  const { k, frame, fps } = useInOut(e.dur ?? 2.0);
  const p = interpolate(frame, [4, 4 + 0.9 * fps], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const v = Math.round((e.from ?? 0) + (e.to - (e.from ?? 0)) * p);
  return (
    <Anchor x={e.x} y={e.y}>
      <div style={{ ...textStyle(font, e.size ?? 150, "#FFD23F"), transform: `scale(${k})`, WebkitTextStroke: `12px ${OUTLINE}`, paintOrder: "stroke fill" }}>
        {e.prefix ?? ""}
        {e.group ? v.toLocaleString("en-IN") : String(v)}
        {e.suffix ?? ""}
      </div>
    </Anchor>
  );
};

const Flash: React.FC<{ color?: string }> = ({ color }) => {
  const frame = useCurrentFrame();
  return <AbsoluteFill style={{ background: color ?? "white", opacity: interpolate(frame, [0, 7], [0.75, 0], clamp) }} />;
};

const PARTICLE: Record<string, string[]> = {
  sparkle: ["✨", "⭐", "✨"],
  confetti: ["🎉", "🎊", "✨"],
  hearts: ["❤️", "💛", "💖"],
  rain: ["💧"],
  question: ["❓", "❔"],
};
const Particles: React.FC<{ kind?: string; dur: number; seed: number }> = ({ kind, dur, seed }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const SAFE = useSafe();
  const set = PARTICLE[kind ?? "sparkle"] ?? PARTICLE.sparkle;
  const fade = interpolate(frame, [0, 6, dur * fps - 8, dur * fps], [0, 1, 1, 0], clamp);
  return (
    <AbsoluteFill style={{ opacity: fade }}>
      {[...Array(16)].map((_, i) => {
        const x = SAFE.left + random(`x${seed}${i}`) * (SAFE.right - SAFE.left);
        const speed = 3 + random(`s${seed}${i}`) * 5;
        const falling = kind === "rain" || kind === "confetti";
        const y0 = SAFE.top + random(`y${seed}${i}`) * (SAFE.bottom - SAFE.top);
        const y = falling ? SAFE.top + ((y0 - SAFE.top + frame * speed * 2) % (SAFE.bottom - SAFE.top)) : y0 - frame * speed * 0.6;
        const tw = 0.6 + 0.4 * Math.sin(frame / 3 + i);
        return (
          <div key={i} style={{ position: "absolute", left: x, top: y, fontSize: 46 + (i % 3) * 18, opacity: tw, transform: `rotate(${frame * (i % 2 ? 3 : -3)}deg)` }}>
            {set[i % set.length]}
          </div>
        );
      })}
    </AbsoluteFill>
  );
};

// zoom punches and shakes move the cartoon itself (captions included, so zoom is capped)
const Camera: React.FC<{ events: MotionEvent[]; children: React.ReactNode }> = ({ events, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  let scale = 1;
  let dx = 0;
  let dy = 0;
  for (const e of events) {
    const dur = e.dur ?? (e.type === "zoom" ? 1.2 : 0.4);
    if (t < e.at || t > e.at + dur) continue;
    const local = (t - e.at) * fps;
    if (e.type === "zoom") {
      const target = Math.min(MAX_ZOOM, e.scale ?? MAX_ZOOM);
      const inn = spring({ frame: local, fps, config: { damping: 15, stiffness: 160 } });
      const out = interpolate(local, [dur * fps - 8, dur * fps], [1, 0], { ...clamp, easing: Easing.inOut(Easing.cubic) });
      scale = Math.max(scale, 1 + (target - 1) * inn * out);
    }
    if (e.type === "shake") {
      const s = (e.strength ?? 14) * interpolate(local, [0, dur * fps], [1, 0], clamp);
      dx += Math.sin(local * 2.7) * s;
      dy += Math.cos(local * 3.3) * s * 0.6;
    }
  }
  const cover = 1 + (Math.abs(dx) + Math.abs(dy)) / 500; // never show black edges while shaking
  return <AbsoluteFill style={{ transform: `translate(${dx}px, ${dy}px) scale(${scale * cover})` }}>{children}</AbsoluteFill>;
};

const Overlay: React.FC<{ e: MotionEvent; font: string; i: number }> = ({ e, font, i }) => {
  switch (e.type) {
    case "pop":
      return <Pop e={e} font={font} />;
    case "tape":
      return <Tape e={e} font={font} />;
    case "callout":
      return <Callout e={e} font={font} />;
    case "stamp":
      return <Stamp e={e} font={font} />;
    case "counter":
      return <Counter e={e} font={font} />;
    case "flash":
      return <Flash color={e.color} />;
    case "particles":
      return <Particles kind={e.kind} dur={e.dur ?? 2} seed={i} />;
    default:
      return null;
  }
};

const defaultDur = (e: MotionEvent) => e.dur ?? (e.type === "flash" ? 0.3 : e.type === "particles" ? 2 : 1.8);

export const MotionLayer: React.FC<MotionPlan> = ({ video, lang, events, sfx }) => {
  const { fps } = useVideoConfig();
  const font = fontFor(lang);
  const sounds = [
    ...(sfx ?? []),
    ...events.filter((e) => e.sfx).map((e) => ({ at: e.at, name: e.sfx as string, volume: undefined })),
  ];
  return (
    <AbsoluteFill style={{ background: "black" }}>
      <Camera events={events}>
        <Video src={staticFile(video)} />
      </Camera>
      {events.map((e, i) =>
        e.type === "zoom" || e.type === "shake" ? null : (
          <Sequence key={`e${i}`} name={`${e.type} ${i + 1}`} from={Math.round(e.at * fps)} durationInFrames={Math.max(1, Math.round(defaultDur(e) * fps))} layout="none">
            <Overlay e={e} font={font} i={i} />
          </Sequence>
        ),
      )}
      {sounds.map((s, i) => (
        <Sequence key={`s${i}`} name={`sfx ${s.name}`} from={Math.round(s.at * fps)} layout="none">
          <Audio src={staticFile(`_job/sfx/${s.name}.ogg`)} volume={s.volume ?? 0.55} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
