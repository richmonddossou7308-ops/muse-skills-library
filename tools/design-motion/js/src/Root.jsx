import React from 'react';
import {Composition} from 'remotion';
import {GlassTitle} from './GlassTitle';
export const Root = () => (
  <Composition id="GlassTitle" component={GlassTitle} durationInFrames={90} fps={30} width={720} height={1280} />
);
