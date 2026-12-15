import { CARDS } from './render';
// Section grouping for long tomes (> BIG chapters). Pure function of slug/id; no prose is touched.
export const BIG = 150;
const cnt: Record<string, number> = {};
for (const c of Object.values(CARDS)) if (c.cat) cnt[c.cat] = (cnt[c.cat] || 0) + 1;
// A tactic family is a smart-card category used by more than one card (drops a stray one-off).
export const familyOf = (id: string): string | null => { const c = CARDS[id]?.cat; return c && cnt[c] > 1 ? c : null; };
const cap = (s: string) => s.charAt(0).toUpperCase() + s.slice(1);
export function groupOf(tome: string, id: string, slug: string): [string, string] {
  const s = slug.replace(/^\d+-/, '');
  if (tome === 'fractal-2') {
    const r = s.replace(/^fractal2-entertainment-?/, '');
    if (!r) return ['0-start', 'Start here'];
    if (r.startsWith('tactic-')) return ['3-tactics', 'Tactics (A–Z)'];
    if (r.startsWith('family-')) return ['1-families', 'Families'];
    if (r.startsWith('stage-')) return ['2-stages', 'Stages'];
    if (r.startsWith('the-')) return ['4-the', 'Mechanisms: “The…”'];
    return ['5-guides', 'Guides and arcs'];
  }
  if (tome === 'pattern-decoder') { const c = familyOf(id); return c ? ['c-' + String(c).toLowerCase(), cap(String(c))] : ['z-other', 'Other entries']; }
  if (tome === 'festie-bible') { const w = s.split('-')[0]; return ['w-' + w, cap(w)]; }
  const l = (s.replace(/^[^a-z]+/, '')[0] || '#').toUpperCase(); return ['l-' + l, l];
}
