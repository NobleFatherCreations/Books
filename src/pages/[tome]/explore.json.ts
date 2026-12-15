import { rows, jumps } from '../../lib/explorer';
export function getStaticPaths() { return [{ params: { tome: 'fractal' } }, { params: { tome: 'fractal-2' } }]; }
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
// Lazy tier-3 data: {realm: {cluster: [[n, slug, title, [[href, title, volume]]]]}}. Fetched when a cluster opens, never inlined in the page.
export async function GET({ params }: any) {
  const out: Record<string, Record<string, any[]>> = {};
  for (const r of await rows(params.tome)) {
    const j = (await jumps(`${params.tome}/${r.slug}`)).map((x) => [x.href, esc(x.t), x.v]);
    ((out[r.realm] ||= {})[r.cluster] ||= []).push([r.n, r.slug, esc(r.title), j]);
  }
  return new Response(JSON.stringify(out), { headers: { 'content-type': 'application/json' } });
}
