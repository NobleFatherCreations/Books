// Exports content/index/pathways.json to docs/DRAFT-PATHWAYS-REVIEW.md for phone review. Read-only on the data; nothing is published.
import fs from 'node:fs';
const pw = JSON.parse(fs.readFileSync('content/index/pathways.json', 'utf8'));
let o = `# Draft reading pathways: review\n\nStatus: **${pw.status.toUpperCase()}**. These four sequences were picked by title matching, not by the author. Nothing here is public. Each stays hidden until you approve it.\n\nTo approve one, say: "Publish the pathway called <name>". To change one, say: "In <name>, swap step 3 for <chapter>".\n\nSee them on the live site build only with the preview switch described in OWNER-GUIDE.md.\n`;
for (const p of pw.pathways) {
  o += `\n## ${p.title}\n\n*${p.pacing}*\n\nStatus: ${p.status}. ${p.steps.length} steps.\n\n`;
  for (const s of p.steps) o += `${s.step}. **${s.title}** (${s.tome.replace(/-/g, ' ')}, chapter ${s.chapter})\n`;
  o += `\nDecision for this pathway: [ ] approve  [ ] change  [ ] drop\n`;
}
fs.writeFileSync('docs/DRAFT-PATHWAYS-REVIEW.md', o); console.log(`${pw.pathways.length} pathways, ${pw.pathways.reduce((a, p) => a + p.steps.length, 0)} steps`);
