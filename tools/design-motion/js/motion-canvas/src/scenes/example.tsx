import {makeScene2D, Circle, Txt, Rect} from '@motion-canvas/2d';
import {createRef, all, waitFor} from '@motion-canvas/core';
export default makeScene2D(function* (view) {
  view.fill('#2e1065');
  const card = createRef<Rect>(); const title = createRef<Txt>(); const dot = createRef<Circle>();
  view.add(<>
    <Circle ref={dot} size={260} fill={'#ec4899'} x={-220} y={-380} opacity={0.85}/>
    <Rect ref={card} width={600} height={420} radius={44} fill={'rgba(255,255,255,0.94)'} scale={0.8} opacity={0}>
      <Txt ref={title} text={'MOTION CANVAS'} fontSize={58} fontWeight={900} fill={'#17112b'} y={-40}/>
      <Txt text={'720 × 1280 • MIT'} fontSize={36} fontWeight={700} fill={'#7c3aed'} y={50}/>
    </Rect>
  </>);
  yield* all(card().opacity(1,0.6), card().scale(1,0.8), dot().position.y(-300,0.8));
  yield* waitFor(0.6);
});
