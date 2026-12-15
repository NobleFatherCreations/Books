import { cat, chapters } from '../../../lib/data';
import { groupOf } from '../../../lib/groups';
export function getStaticPaths() { return cat.tomes.map((t: any) => ({ params: { tome: t.slug } })); }
// Lazy contents data: {t: slug, g: {groupKey: [[n, chapterSlug, title]]}, all: [chapterSlugs]}
export async function GET({ params }: any) {
  const t = params.tome, g: Record<string, any[]> = {}, all: string[] = [];
  let n = 0;
  for (const c of (await chapters()).values()) {
    if (c.entry.data.tome !== t) continue; n++;
    const slug = c.entry.id.split('/')[1]; all.push(slug);
    (g[groupOf(t, c.entry.id, slug)[0]] ||= []).push([n, slug, c.entry.data.title.replace(/&/g, '&amp;').replace(/</g, '&lt;')]);
  }
  return new Response(JSON.stringify({ t, g, all }), { headers: { 'content-type': 'application/json' } });
}
