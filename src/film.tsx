import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, Sequence, staticFile} from 'remotion';

export const FILM_FPS = 24;
export const FILM_FRAMES = 22748;
export type FilmPart = {id: string; from: number; until: number; file: string; implemented: boolean};

/** Absolute frame boundaries; there is no stretching of the supplied narration. */
export const FILM_PARTS: FilmPart[] = [
  {id: 'sequence-01', from: 0, until: 2880, file: 'film/sequence-01.mp4', implemented: false},
  {id: 'sequence-02', from: 2880, until: 6048, file: 'film/sequence-02.mp4', implemented: true},
  {id: 'sequence-03', from: 6048, until: 10331, file: 'film/sequence-03.mp4', implemented: true},
  {id: 'sequence-04', from: 10331, until: 13634, file: 'film/sequence-04.mp4', implemented: false},
  {id: 'sequence-05', from: 13634, until: 17357, file: 'film/sequence-05.mp4', implemented: false},
  {id: 'sequence-06', from: 17357, until: 20470, file: 'film/sequence-06.mp4', implemented: false},
  {id: 'sequence-07', from: 20470, until: FILM_FRAMES, file: 'film/sequence-07.mp4', implemented: false},
];

/**
 * Final Remotion assembly of code-generated SVG animation passes.
 * This is NOT a claim that all parts exist. scripts/prepare_remotion_assembly.py
 * refuses to prepare the final render while a part or its QC receipt is missing.
 * Segment soundtracks are muted: one continuous original voice track prevents
 * duplicated AAC padding, audio discontinuities, or voice regeneration at joins.
 */
export const MaaFilm: React.FC = () => (
  <AbsoluteFill style={{backgroundColor: '#283b42'}}>
    {FILM_PARTS.map((part) => (
      <Sequence key={part.id} from={part.from} durationInFrames={part.until - part.from}>
        <OffthreadVideo src={staticFile(part.file)} muted style={{width: '100%', height: '100%'}} />
      </Sequence>
    ))}
    <Audio src={staticFile('film/original-narration.wav')} volume={Math.pow(10, -1.364151 / 20)} />
  </AbsoluteFill>
);
