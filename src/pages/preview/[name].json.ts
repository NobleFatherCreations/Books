import pw from '../../../content/index/pathways.json';
import { chapters, url } from '../../lib/data';
// Emitted ONLY when PUBLIC_ENABLE_DRAFTS=true at build time; otherwise zero paths, so nothing draft reaches dist.
export function getStaticPaths() { return import.meta.env.PUBLIC_ENABLE_DRAFTS === 'true' ? [{ params: { name: 'pathways' } }] : []; }
// Draft reading pathways, for the author's ?preview=pathways view only. Not linked, not indexed. Obscurity, not security:
// the file is in the build. Flip "status" in pathways.json to publish.
const e = (x: string) => String(x).replace(/&/g, '&amp;').replace(/</g, '&lt;');
export async function GET() {
  const all = [...(await chapters()).keys()];
  const link = (t: string, n: number) => { const k = all.find((x) => x.startsWith(`${t}/${String(n).padStart(3, '0')}-`)); return k ? url(k) : null; };
  const out = (pw as any).pathways.map((p: any) => ({ id: p.id, status: p.status, title: e(p.title), pacing: e(p.pacing), steps: p.steps.map((s: any) => ({ n: s.step, title: e(s.title), href: link(s.tome, s.chapter) })) }));
  return new Response(JSON.stringify({ status: (pw as any).status, pathways: out }), { headers: { 'content-type': 'application/json' } });
}
