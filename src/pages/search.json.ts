import { chapters, url, tomeInfo } from '../lib/data';
export async function GET() {
  const rows = [...(await chapters()).values()].filter((c) => c.compiled).map((c) => [url(c.entry.id), c.entry.data.title, tomeInfo[c.entry.data.tome].title]);
  return new Response(JSON.stringify(rows), { headers: { 'content-type': 'application/json' } });
}
