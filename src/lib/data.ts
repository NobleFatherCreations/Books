import { getCollection } from 'astro:content';
import cat from '../../content/index/catalogue-index.json';
import back from '../../content/index/backlinks.json';
import bridges from '../../content/index/bridges.json';
import graph from '../../content/index/graph-coords.json';
import { renderBody } from './render';

export { cat, back, bridges, graph };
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
    cache.set(e.id, { entry: e, html: r.html, terms: r.terms, bytes, compiled: true });
  }
  return cache;
}
// The whole shell is served under /tomes/ (its own Netlify site, proxied by the hub), so no root file of the hub is ever replaced.
export const B = import.meta.env.BASE_URL.replace(/\/$/, '');
// from: the tome of the page that holds the link. Same-volume links from a chapter page are relative (../NNN-slug/), which also saves bytes.
export const url = (id: string, from?: string) => { const [t, c] = id.split('/'); return from === t ? `../${c}/` : `${B}/${t}/${c}/`; };
