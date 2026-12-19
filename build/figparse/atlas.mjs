import fs from 'fs'
import { load, gid } from './render.mjs'
import * as R from './render.mjs'
load()
// glyph atlas: font key -> char -> {blob, adv}
const A = {}
let n = 0
for (const t of R._all()) {
  if (t.type !== 'TEXT' || !t.derivedTextData?.glyphs || !t.textData?.characters) continue
  const chars = [...t.textData.characters]
  const ids = t.textData.characterStyleIDs || []
  const st = new Map((t.textData.styleOverrideTable || []).map((s) => [s.styleID, s]))
  for (const g of t.derivedTextData.glyphs) {
    if (g.commandsBlob === undefined) continue
    const ch = chars[g.firstCharacter]; if (!ch) continue
    const f = st.get(ids[g.firstCharacter])?.fontName || t.fontName
    if (!f) continue
    const k = f.family + '|' + f.style
    A[k] ??= {}
    if (!A[k][ch]) { A[k][ch] = { b: g.commandsBlob, a: g.advance }; n++ }
  }
}
fs.writeFileSync('atlas.json', JSON.stringify(A))
for (const [k, v] of Object.entries(A)) if (k.startsWith('SB')) console.log(k, Object.keys(v).length, 'latin:', [...'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.,$%'].filter((c) => !v[c]).join(''))
