import {defineConfig} from 'vite';
// @ts-ignore CJS interop: plugin is CommonJS, default.default under ESM
import motionCanvasPkg from '@motion-canvas/vite-plugin';
const motionCanvas:any = (motionCanvasPkg as any).default ?? motionCanvasPkg;
export default defineConfig({plugins:[motionCanvas()]});
