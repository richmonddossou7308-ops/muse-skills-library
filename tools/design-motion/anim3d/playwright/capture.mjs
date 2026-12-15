import { chromium } from 'playwright';
import { mkdirSync } from 'node:fs';
const proofs = new URL('../../proofs-anim3d/', import.meta.url).pathname;
mkdirSync(proofs + 'frames', { recursive: true });
const t0 = Date.now();
const browser = await chromium.launch(); // uses ~/.cache/ms-playwright chromium_headless_shell-1234
const page = await browser.newPage({ viewport: { width: 720, height: 1280 }, deviceScaleFactor: 1 });
await page.goto('file://' + proofs + 'playwright-anim.html');
await page.evaluate(() => { for (const a of document.getAnimations()) { a.pause(); a.currentTime = 1600; } });
await page.screenshot({ path: proofs + 'playwright-screenshot-720x1280.png' });
const FPS = 24, N = 48; // 2 s
for (let i = 0; i < N; i++) {
  const ms = (i / FPS) * 1000;
  await page.evaluate((t) => { for (const a of document.getAnimations()) { a.pause(); a.currentTime = t; } }, ms);
  await page.screenshot({ path: `${proofs}frames/frame-${String(i).padStart(3, '0')}.png` });
}
await browser.close();
console.log(`OK screenshot+${N} frames in ${((Date.now() - t0) / 1000).toFixed(1)}s`);
