import { defineConfig } from 'astro/config';
// Static build. Prose is rendered by src/lib/render.ts (line-for-line, escaped), not by the markdown pipeline,
// so nothing (smart quotes, emphasis, lists) can alter a word of it.
export default defineConfig({
  output: 'static', base: '/tomes', trailingSlash: 'always', compressHTML: true,
  build: { format: 'directory', inlineStylesheets: 'never' },
  // Small component scripts ship as shared, cacheable /_astro files instead of being repeated inline in every page.
  vite: { build: { assetsInlineLimit: 0, rollupOptions: { output: { entryFileNames: '_astro/[hash].js', chunkFileNames: '_astro/[hash].js', assetFileNames: '_astro/[hash][extname]' } } } },
  devToolbar: { enabled: false },
});
