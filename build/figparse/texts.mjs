import fs from 'fs'
const N = JSON.parse(fs.readFileSync('nodes.json'))
const id = (g) => g ? `${g.sessionID}:${g.localID}` : null
const kids = new Map()
for (const n of N) { const p = id(n.parentIndex?.guid); if (p) { if (!kids.has(p)) kids.set(p, []); kids.get(p).push(n) } }
const walk = (n, out) => { if (n.type === 'TEXT' && n.textData?.characters) out.push(n.textData.characters.replace(/\s+/g, ' ')); (kids.get(id(n.guid)) || []).forEach((c) => walk(c, out)); return out }
const imgs = (n) => (n.fillPaints || []).filter((p) => p.type === 'IMAGE').length + (kids.get(id(n.guid)) || []).reduce((t, c) => t + imgs(c), 0)
const byId = new Map(N.map((n) => [id(n.guid), n]))
for (const sid of process.argv.slice(2)) { const n = byId.get(sid); const t = walk(n, []); console.log(`\n# ${n.name} (images ${imgs(n)}): ` + [...new Set(t)].slice(0, 60).join(' | ').slice(0, 1800)) }
