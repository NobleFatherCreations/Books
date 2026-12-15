import { back, bridges, fileId, tomeInfo, chapters, B } from './data';
// Navigation grouping for the zoomable explorer (Fractal and Fractal²). It only decides where a chapter is listed; no text is read or changed.
// Tier 1 realms (4) -> Tier 2 clusters -> Tier 3 chapter nodes with their cross-volume jumps.
export const REALMS: [string, string, string][] = [
  ['mirror', 'Mirror & Self-Tactics', 'Patterns that work on how you see yourself and what is real.'],
  ['loops', 'Interpersonal Loops', 'The cycle between people: warmth, the hold, devaluation, the exit.'],
  ['systems', 'Systemic Fractals', 'The same moves at scale: workplaces, institutions, whole systems.'],
  ['sovereign', 'Integration & Sovereignty', 'Where to start, how the parts fit, and how to take your footing back.'],
];
const STAGE: Record<string, string> = { 1: 'Idealize', 2: 'Hook', 3: 'Devalue', 4: 'Confuse', 5: 'Isolate', 6: 'Extract · Control', 7: 'Discard', 8: 'Replace' };
const STAGE_REALM: Record<string, string> = { 1: 'loops', 2: 'loops', 3: 'loops', 4: 'mirror', 5: 'systems', 6: 'systems', 7: 'loops', 8: 'loops' };
// Fractal (37 chapters): by chapter number.
const F1: [string, string, number[]][] = [
  ['mirror', 'The opening', [1, 2, 3]], ['mirror', 'Self and body', [22, 33, 34]],
  ['loops', 'Home and heart', [11, 23, 24]], ['loops', 'Care and healing', [25, 28]],
  ['systems', 'Faith, state and law', [4, 5, 12, 14, 31, 32]], ['systems', 'Knowledge, media and health', [6, 7, 8, 16, 20, 29]],
  ['systems', 'Money, work and land', [9, 10, 13, 17, 18, 21, 26, 27, 30]], ['systems', 'Culture and belonging', [15, 19]],
  ['sovereign', 'The turn inward', [35, 36, 37]],
];
export type Row = { n: number; slug: string; title: string; realm: string; cluster: string };
function place(tome: string, id: string, n: number, body: string): [string, string] {
  if (tome === 'fractal') { const h = F1.find((x) => x[2].includes(n)); return h ? [h[0], h[1]] : ['systems', 'Other domains']; }
  const s = id.split('/')[1].replace(/^\d+-/, '');
  const m = body.match(/^Stage (\d) of 8/m);
  if (s.includes('-tactic-') && m) return [STAGE_REALM[m[1]], `Stage ${m[1]} · ${STAGE[m[1]]}`];
  if (s.startsWith('fractal2-corporate-')) return ['systems', 'Corporate edition'];
  if (/-the-/.test(s)) return ['systems', 'Mechanisms: “The…”'];
  if (/-family-/.test(s)) return ['sovereign', 'Families'];
  if (/-stage-/.test(s)) return ['sovereign', 'Stages, overview'];
  return ['sovereign', 'Start here and guides'];
}
export async function rows(tome: string): Promise<Row[]> {
  const out: Row[] = [];
  for (const c of (await chapters()).values()) {
    if (c.entry.data.tome !== tome) continue;
    const [realm, cluster] = place(tome, c.entry.id, c.entry.data.chapter, c.entry.body ?? '');
    out.push({ n: c.entry.data.chapter, slug: c.entry.id.split('/')[1], title: c.entry.data.title, realm, cluster });
  }
  return out;
}
export const tree = async (tome: string) => {
  const r = await rows(tome), t: Record<string, Map<string, number>> = {};
  for (const x of r) { const m = (t[x.realm] ||= new Map()); m.set(x.cluster, (m.get(x.cluster) || 0) + 1); }
  return { total: r.length, t };
};
// Cross-volume jumps for one chapter: other volumes only, Pattern Decoder, Loop, Weighing and Repair first, at most two.
const PRI = ['pattern-decoder', 'loop', 'scale', 'repair'];
const files: string[] = back.files, idx = new Map(files.map((f, i) => [fileId(f), i]));
const short: Record<string, string> = { 'pattern-decoder': 'Pattern Decoder', loop: 'Loop', scale: 'Weighing', repair: 'Repair' };
export async function jumps(id: string) {
  const all = await chapters(), i = idx.get(id), tome = id.split('/')[0];
  if (i === undefined) return [];
  const set = new Set<string>();
  for (const j of [...((back.links_to as any)[i] || []), ...((back.linked_from as any)[i] || [])]) { const k = fileId(files[j]); if (k.split('/')[0] !== tome && all.has(k)) set.add(k); }
  const rank = (k: string) => { const p = PRI.indexOf(k.split('/')[0]); return p < 0 ? 9 : p; };
  return [...set].sort((a, b) => rank(a) - rank(b)).slice(0, 2).map((k) => ({ href: `${B}/${k}/`, t: all.get(k).entry.data.title as string, v: short[k.split('/')[0]] || tomeInfo[k.split('/')[0]].title }));
}
