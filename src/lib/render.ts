// Line-for-line renderer for content/tomes bodies: one source line = one block. Text is escaped, never rewritten.
import cards from '../../content/index/smart-cards.json';

export const cardId = (at: string) => at.replace(/^content\/tomes\//, '').replace(/:\d+$/, '').replace(/\.md$/, '');
export const CARDS: Record<string, any> = Object.fromEntries(cards.cards.map((c: any) => [cardId(c.at), c]));

const norm = (s: string) => s.replace(/’/g, "'").toLowerCase(); // same length, so offsets line up
const first = new Map<string, { t: string; id: string }[]>();
for (const [id, c] of Object.entries(CARDS)) {
  if (c.t.length < 8) continue;
  const k = norm(c.t).match(/[\p{L}\p{N}']+/u)?.[0]; if (!k) continue;
  (first.get(k) || first.set(k, []).get(k)!).push({ t: norm(c.t), id });
}
for (const v of first.values()) v.sort((a, b) => b.t.length - a.t.length);
const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const isL = (ch: string | undefined) => !!ch && /[\p{L}\p{N}]/u.test(ch);

// Wrap the first occurrence of each Pattern Decoder title in a button (text unchanged).
function inline(text: string, own: string, used: Set<string>): string {
  const n = norm(text); let out = '', pos = 0;
  for (const m of n.matchAll(/[\p{L}\p{N}']+/gu)) {
    if (m.index! < pos) continue;
    const cand = first.get(m[0]); if (!cand) continue;
    const hit = cand.find((c) => n.startsWith(c.t, m.index!) && !isL(n[m.index! + c.t.length]) && !isL(n[m.index! - 1]) && c.id !== own && !used.has(c.id));
    if (!hit) continue;
    used.add(hit.id);
    out += esc(text.slice(pos, m.index!)) + `<button type="button" class="term" data-term="${hit.id}">${esc(text.slice(m.index!, m.index! + hit.t.length))}</button>`;
    pos = m.index! + hit.t.length;
  }
  return out + esc(text.slice(pos));
}

export function renderBody(body: string, title: string, own: string) {
  const used = new Set<string>(); let html = '<section class="cv">', list = false, skippedTitle = false;
  const closeList = () => { if (list) { html += '</ul>'; list = false; } };
  for (const line of body.split('\n')) {
    if (!line.trim()) continue; let m;
    if ((m = line.match(/^(#{1,6}) (.*)$/))) {
      closeList();
      if (!skippedTitle && m[1] === '#' && m[2] === title) { skippedTitle = true; continue; } // shown in the page header instead
      const lv = Math.min(6, Math.max(2, m[1].length)); if (lv === 2 && html !== '<section class="cv">') html += '</section><section class="cv">'; html += `<h${lv}>${esc(m[2])}</h${lv}>`;
    } else if (line.startsWith('- ')) { if (!list) { html += '<ul>'; list = true; } html += `<li>${inline(line.slice(2), own, used)}</li>`; }
    else if (line.startsWith('> ')) { closeList(); html += `<blockquote><p>${inline(line.slice(2), own, used)}</p></blockquote>`; }
    else { closeList(); html += `<p>${inline(line, own, used)}</p>`; }
  }
  closeList(); html += '</section>';
  return { html, terms: [...used] };
}
