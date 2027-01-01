import { defineConfig } from 'vitest/config';
import react from '@vitejs/plugin-react';
import { viteSingleFile } from 'vite-plugin-singlefile';
import { fileURLToPath } from 'node:url';
const p = (s: string) => fileURLToPath(new URL(s, import.meta.url));
// "standalone" inlines every asset, so the result is one HTML file that opens from disk.
export default defineConfig(({ mode }) => {
  const one = mode === 'standalone';
  return {
    base: './', plugins: [react(), ...(one ? [viteSingleFile(), { name: 'no-links', transformIndexHtml: (h: string) => h.replace(/<link rel="(manifest|icon)"[^>]*>/g, '') }] : [])], publicDir: one ? false : 'public',
    resolve: { alias: { '@engine': p('../game-engine/src/index.ts') } }, server: { fs: { allow: ['..'] } },
    build: { outDir: one ? 'dist-standalone' : 'dist', assetsInlineLimit: one ? 1e8 : 4096, chunkSizeWarningLimit: 9000 },
    test: { include: ['../game-engine/tests/**/*.test.ts', 'src/**/*.test.ts'], root: p('.') },
  };
});
