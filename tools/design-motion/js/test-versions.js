const fs=require('fs'),path=require('path');
for(const p of ['remotion','@remotion/cli','react','gsap','three','p5','lottie-web','sharp','hyperframes']){
 const j=JSON.parse(fs.readFileSync(path.join(__dirname,'node_modules',p,'package.json'),'utf8'));
 console.log(p,j.version,JSON.stringify(j.license));
}
console.log('gsap import',typeof require('gsap').gsap?.to);
console.log('three import keys sample',Object.keys(require('three')).slice(0,5));
console.log('sharp',require('sharp').versions.sharp,'vips',require('sharp').versions.vips);
// p5/lottie are browser libs: verify files exist, do not execute DOM code in Node
for(const f of ['p5/lib/p5.min.js','lottie-web/build/player/lottie.min.js']) console.log(f,fs.existsSync(path.join(__dirname,'node_modules',f)),fs.statSync(path.join(__dirname,'node_modules',f)).size);
