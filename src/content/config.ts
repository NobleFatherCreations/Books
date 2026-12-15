import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

// The 1,913 extracted chapters are read in place and never written. ids look like "loop/003-nobody-designed-this".
const tomes = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './content/tomes', generateId: ({ entry }) => entry.replace(/\.md$/, '') }),
  schema: z.object({
    tome: z.string(), roman_numeral: z.string(), chapter: z.number(), title: z.string(), slug: z.string(),
    source_html: z.string(), word_count: z.number(), key_concepts: z.array(z.string()), media_cue: z.string().nullable(),
  }),
});
export const collections = { tomes };
