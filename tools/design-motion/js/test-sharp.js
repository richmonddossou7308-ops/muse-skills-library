const sharp=require('sharp'); const fs=require('fs'); const path=require('path');
const out=path.join(__dirname,'../proofs-js/sharp-720x1280.png');
const svg=`<svg width="720" height="1280" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2e1065"/><stop offset=".55" stop-color="#9333ea"/><stop offset="1" stop-color="#f59e0b"/></linearGradient></defs>
<rect width="720" height="1280" fill="url(#g)"/>
<circle cx="130" cy="180" r="150" fill="#ffffff" opacity=".28"/><circle cx="610" cy="1040" r="190" fill="#ffffff" opacity=".22"/>
<rect x="56" y="350" width="608" height="520" rx="44" fill="#ffffff" opacity=".94"/>
<text x="360" y="500" text-anchor="middle" font-family="Arial" font-size="72" font-weight="900" fill="#17112b">SHARP</text>
<text x="360" y="600" text-anchor="middle" font-family="Arial" font-size="54" font-weight="900" fill="#7c3aed">720 × 1280</text>
<text x="360" y="700" text-anchor="middle" font-family="Arial" font-size="34" font-weight="700" fill="#453b63">dégradé • formes • texte SVG</text>
<rect x="160" y="760" width="400" height="10" rx="5" fill="#ec4899"/></svg>`;
(async()=>{await sharp(Buffer.from(svg)).png().toFile(out); const m=await sharp(out).metadata(); console.log(out,m.width,m.height,m.format,fs.statSync(out).size);})();
