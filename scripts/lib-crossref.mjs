// Shared, dependency-free reader for content/index/cross-ref-map.yaml (the fixed format written by build-index.mjs).
import fs from 'node:fs';
export function readCrossRef(file) {
  const terms = []; let t = null;
  for (const line of fs.readFileSync(file, 'utf8').split('\n')) {
    let m;
    if ((m = line.match(/^  ("[^"]*"):$/))) { t = { id: JSON.parse(m[1]), name: '', home: '', mentions: {} }; terms.push(t); }
    else if (t && (m = line.match(/^    name: (".*")$/))) t.name = JSON.parse(m[1]);
    else if (t && (m = line.match(/^    home: (".*")$/))) t.home = JSON.parse(m[1]);
    else if (t && (m = line.match(/^      ([\w-]+): \{count: (\d+), at: \[(.*)\]\}$/))) t.mentions[m[1]] = { count: +m[2], at: JSON.parse('[' + m[3] + ']') };
  }
  return terms;
}
export const tokens = (s) => Math.ceil(Buffer.byteLength(typeof s === 'string' ? s : JSON.stringify(s)) / 4);
