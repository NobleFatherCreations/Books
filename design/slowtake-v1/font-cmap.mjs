// List the Unicode code points a .woff2 file maps (its cmap), with no packages: node's own brotli.
// Run: node design/slowtake-v1/font-cmap.mjs <file.woff2> [text file to test coverage against]
import { readFileSync } from "node:fs";
import { brotliDecompressSync } from "node:zlib";
const TAGS = ["cmap","head","hhea","hmtx","maxp","name","OS/2","post","cvt ","fpgm","glyf","loca","prep","CFF ","VORG","EBDT","EBLC","gasp","hdmx","kern","LTSH","PCLT","VDMX","vhea","vmtx","BASE","GDEF","GPOS","GSUB","EBSC","JSTF","MATH","CBDT","CBLC","COLR","CPAL","SVG ","sbix","acnt","avar","bdat","bloc","bsln","cvar","fdsc","feat","fmtx","fvar","gvar","hsty","just","lcar","mort","morx","opbd","prop","trak","Zapf","Silf","Glat","Gloc","Feat","Sill"];
function cmapOf(buf) {
  let p = 0; const u32 = () => { const v = buf.readUInt32BE(p); p += 4; return v; }, u16 = () => { const v = buf.readUInt16BE(p); p += 2; return v; };
  const b128 = () => { let v = 0; for (let i = 0; i < 5; i++) { const b = buf[p++]; v = (v << 7) | (b & 0x7f); if (!(b & 0x80)) return v >>> 0; } };
  if (buf.toString("latin1", 0, 4) !== "wOF2") throw new Error("not woff2");
  p = 12; const n = u16(); p = 20; const comp = u32(); p = 48;
  const tabs = [];
  for (let i = 0; i < n; i++) {
    const fl = buf[p++]; const tag = (fl & 63) === 63 ? buf.toString("latin1", p, (p += 4)) : TAGS[fl & 63];
    const ver = fl >> 6; const orig = b128();
    const transformed = (tag === "glyf" || tag === "loca") ? ver !== 3 : ver !== 0;
    const len = transformed ? b128() : orig; tabs.push({ tag, len });
  }
  const data = brotliDecompressSync(buf.subarray(p, p + comp));
  let off = 0; let cm = null;
  for (const t of tabs) { if (t.tag === "cmap") cm = data.subarray(off, off + t.len); off += t.len; }
  const cps = new Set(); const n2 = cm.readUInt16BE(2);
  for (let i = 0; i < n2; i++) {
    const o = cm.readUInt32BE(4 + i * 8 + 4); const fmt = cm.readUInt16BE(o);
    if (fmt === 4) { const seg = cm.readUInt16BE(o + 6) / 2; const ends = o + 14, starts = ends + seg * 2 + 2, del = starts + seg * 2, ro = del + seg * 2;
      for (let s = 0; s < seg; s++) { const e = cm.readUInt16BE(ends + s * 2), st = cm.readUInt16BE(starts + s * 2); if (st === 0xffff) continue;
        const r = cm.readUInt16BE(ro + s * 2); for (let c = st; c <= e; c++) { let g; if (!r) g = (c + cm.readInt16BE(del + s * 2)) & 0xffff; else g = cm.readUInt16BE(ro + s * 2 + r + (c - st) * 2); if (g) cps.add(c); } } }
    if (fmt === 12) { const ng = cm.readUInt32BE(o + 12); for (let g = 0; g < ng; g++) { const a = cm.readUInt32BE(o + 16 + g * 12), b = cm.readUInt32BE(o + 20 + g * 12); for (let c = a; c <= b; c++) cps.add(c); } }
  }
  return cps;
}
const cps = cmapOf(readFileSync(process.argv[2]));
if (process.argv[3]) {
  const txt = readFileSync(process.argv[3], "utf8"); const miss = new Map();
  for (const ch of txt) { const c = ch.codePointAt(0); if (c > 32 && !cps.has(c)) miss.set(ch, (miss.get(ch) || 0) + 1); }
  console.log(cps.size, "code points; missing from text:", [...miss].map(([c, k]) => `${JSON.stringify(c)} U+${c.codePointAt(0).toString(16).toUpperCase()} x${k}`).join(", ") || "none");
} else console.log(cps.size, [...cps].sort((a, b) => a - b).map(c => c.toString(16)).join(" "));
