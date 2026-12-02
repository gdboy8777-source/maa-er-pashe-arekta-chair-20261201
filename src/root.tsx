import React from 'react';
import {AbsoluteFill, Composition} from 'remotion';
import {MaaFilm, FILM_FPS, FILM_FRAMES} from './film';

const SetupSlate: React.FC = () => (
  <AbsoluteFill style={{backgroundColor: '#283B42', color: '#EDE1CA',
    display: 'flex', justifyContent: 'center', alignItems: 'center',
    fontFamily: 'sans-serif', fontSize: 38}}>
    Technical diagnostic — not the film
  </AbsoluteFill>
);

export const Root: React.FC = () => (
  <>
    <Composition id="MaaErPasheArektaChair" component={MaaFilm} width={1920} height={1080}
      fps={FILM_FPS} durationInFrames={FILM_FRAMES} />
    <Composition id="SetupOnly" component={SetupSlate} width={1920} height={1080}
      fps={FILM_FPS} durationInFrames={FILM_FRAMES} />
  </>
);
