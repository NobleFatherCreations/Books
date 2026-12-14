import { getCollection } from 'astro:content';
import cat from '../../content/index/catalogue-index.json';
import back from '../../content/index/backlinks.json';
import bridges from '../../content/index/bridges.json';
import graph from '../../content/index/graph-coords.json';
import { renderBody } from './render';

export { cat, back, bridges, graph };
export const MAX_ARTICLE_BYTES = 52000; // article HTML ceiling so the whole page stays under 70 KB
export const tomeInfo: Record<string, any> = Object.fromEntries(cat.tomes.map((t: any) => [t.slug, t]));
export const fileId = (f: string) => f.replace(/^content\/tomes\//, '').replace(/\.md$/, '');

let cache: Map<string, any> | null = null;
export async function chapters() {
  if (cache) return cache;
  cache = new Map();
  const all = (await getCollection('tomes')).sort((a, b) => a.id.localeCompare(b.id));
  for (const e of all) {
    const r = renderBody(e.body ?? '', e.data.title, e.id);
    const bytes = Buffer.byteLength(r.html);
    cache.set(e.id, { entry: e, html: r.html, terms: r.terms, bytes, compiled: bytes <= MAX_ARTICLE_BYTES });
  }
  return cache;
}
export const url = (id: string) => { const [t, c] = id.split('/'); return `/tomes/${t}/${c}/`; };
