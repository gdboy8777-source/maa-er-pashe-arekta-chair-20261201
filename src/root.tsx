import React from 'react';
import {AbsoluteFill, Composition} from 'remotion';

/** A technical diagnostic only. It is not a sequence, render, or final artwork. */
const SetupSlate: React.FC = () => (
  <AbsoluteFill style={{backgroundColor: '#283B42', color: '#EDE1CA',
    display: 'flex', justifyContent: 'center', alignItems: 'center',
    fontFamily: 'sans-serif', fontSize: 38}}>
    Technical scaffold only — no approved artwork or sync
  </AbsoluteFill>
);

export const Root: React.FC = () => (
  <Composition id="SetupOnly" component={SetupSlate} width={1920} height={1080}
    fps={24} durationInFrames={22748} />
);
