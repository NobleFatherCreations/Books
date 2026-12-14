import { defineConfig } from 'astro/config';
// Static build. Prose is rendered by src/lib/render.ts (line-for-line, escaped), not by the markdown pipeline,
// so nothing (smart quotes, emphasis, lists) can alter a word of it.
export default defineConfig({
  output: 'static', trailingSlash: 'always', compressHTML: true,
  build: { format: 'directory', inlineStylesheets: 'never' },
  devToolbar: { enabled: false },
});
