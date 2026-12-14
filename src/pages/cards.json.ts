import { CARDS } from '../lib/render';
// Pocket-card data, fetched on first tap (kept out of page weight). id -> [title, category, indicators, grounding step]
export function GET() {
  return new Response(JSON.stringify(Object.fromEntries(Object.entries(CARDS).map(([id, c]: any) => [id, [c.t, c.cat, c.ind, c.ground]]))), { headers: { 'content-type': 'application/json' } });
}
