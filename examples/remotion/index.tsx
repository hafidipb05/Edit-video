import React from "react";
import {
  AbsoluteFill,
  Composition,
  interpolate,
  registerRoot,
  useCurrentFrame,
} from "remotion";

const TestClip: React.FC = () => {
  const frame = useCurrentFrame();
  const y = interpolate(frame, [0, 59], [80, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const opacity = interpolate(frame, [0, 20], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  return (
    <AbsoluteFill
      style={{
        background: "linear-gradient(180deg, #0b1d33, #102a47)",
        color: "#eef4fb",
        fontFamily: "Arial, sans-serif",
        alignItems: "center",
        justifyContent: "center",
      }}
    >
      <div style={{opacity, transform: `translateY(${y}px)`, textAlign: "center"}}>
        <div style={{fontSize: 92, fontWeight: 800}}>REMOTION</div>
        <div style={{fontSize: 44, color: "#7dd3fc", marginTop: 24}}>
          1080×1920 · 30fps
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Root: React.FC = () => (
  <Composition
    id="TestClip"
    component={TestClip}
    durationInFrames={60}
    fps={30}
    width={1080}
    height={1920}
  />
);

registerRoot(Root);
