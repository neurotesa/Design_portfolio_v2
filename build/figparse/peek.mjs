import fs from 'fs'
const N = JSON.parse(fs.readFileSync('nodes.json'))
const id = (g) => g ? `${g.sessionID}:${g.localID}` : null
const byId = new Map(N.map((n) => [id(n.guid), n]))
const kids = new Map()
for (const n of N) { const p = id(n.parentIndex?.guid); if (p) { if (!kids.has(p)) kids.set(p, []); kids.get(p).push(n) } }
const root = byId.get(process.argv[2])
const seen = new Set()
const walk = (n, d) => { if (!seen.has(n.type)) { seen.add(n.type); const o = { ...n }; for (const k of ['derivedTextData','derivedSymbolData','symbolData','textData']) if (o[k]) o[k] = JSON.stringify(o[k]).slice(0, 700); console.log('=====', n.type, JSON.stringify(o).slice(0, 2500)) } (kids.get(id(n.guid)) || []).forEach((c) => walk(c, d + 1)) }
walk(root, 0)
