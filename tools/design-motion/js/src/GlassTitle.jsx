import React from 'react';
import {AbsoluteFill, useCurrentFrame, useVideoConfig, spring, interpolate, Easing} from 'remotion';
export const GlassTitle = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const s = spring({frame: frame - 5, fps, config: {damping: 12, stiffness: 90, mass: 0.9}});
  const s2 = spring({frame: frame - 22, fps, config: {damping: 14, stiffness: 80}});
  const y = interpolate(s, [0,1], [140,0]);
  const scale = interpolate(s, [0,1], [0.82,1]);
  const rot = interpolate(frame, [0,90], [-18,18]);
  const hue = interpolate(frame, [0,90], [265,325]);
  const words = ['MOTION','DESIGN','EXTRÊME'];
  return (
    <AbsoluteFill style={{background:`linear-gradient(160deg, hsl(${hue},85%,18%), hsl(${hue+60},90%,38%) 55%, hsl(${hue+120},95%,55%))`, fontFamily:'Arial, Helvetica, sans-serif', overflow:'hidden'}}>
      {[0,1,2,3].map(i=>(
        <div key={i} style={{position:'absolute', width:340-i*40, height:340-i*40, borderRadius:'50%',
          left:[-90,430,80,500][i], top:[90,300,860,1020][i],
          background:`radial-gradient(circle at 35% 35%, rgba(255,255,255,.95), hsla(${hue+i*45},95%,65%,.25) 60%, transparent 72%)`,
          transform:`translateY(${Math.sin((frame+i*18)/14)*26}px) rotate(${rot}deg)`, filter:'blur(2px)'}}/>
      ))}
      <div style={{position:'absolute', left:56, right:56, top:330, padding:'64px 44px', borderRadius:44,
        background:'rgba(255,255,255,0.92)', border:'3px solid rgba(255,255,255,0.98)',
        boxShadow:'0 40px 100px rgba(0,0,0,0.38), inset 0 2px 0 #fff',
        transform:`translateY(${y}px) scale(${scale})`, opacity:s, textAlign:'center'}}>
        <div style={{fontSize:30, letterSpacing:10, fontWeight:800, color:'#7c3aed'}}>REMOTION • 720p</div>
        {words.map((w,i)=>{
          const ws = spring({frame: frame-12-i*9, fps, config:{damping:11, stiffness:110}});
          return <div key={w} style={{fontSize:86, lineHeight:1.08, fontWeight:900, color:'#17112b',
            transform:`translateX(${interpolate(ws,[0,1],[i%2?180:-180,0])}px)`, opacity:ws}}>{w}</div>;
        })}
        <div style={{height:8, borderRadius:99, margin:'34px 30px 26px',
          background:`linear-gradient(90deg,#7c3aed,#ec4899,#f59e0b)`,
          transform:`scaleX(${interpolate(frame,[30,65],[0,1],{easing:Easing.out(Easing.cubic),extrapolateLeft:'clamp',extrapolateRight:'clamp'})})`}}/>
        <div style={{fontSize:36, fontWeight:700, color:'#453b63', opacity:s2, transform:`translateY(${interpolate(s2,[0,1],[40,0])}px)`}}>
          Glassmorphism blanc<br/>ressort • dégradé • vidéo
        </div>
      </div>
      <div style={{position:'absolute', bottom:64, left:0, right:0, textAlign:'center', color:'white', fontSize:28, fontWeight:800, letterSpacing:4, opacity:interpolate(frame,[45,70],[0,1],{extrapolateLeft:'clamp',extrapolateRight:'clamp'})}}>SANS FILIGRANE</div>
    </AbsoluteFill>
  );
};
