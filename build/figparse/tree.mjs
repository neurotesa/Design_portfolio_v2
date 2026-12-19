import fs from 'fs'
const N = JSON.parse(fs.readFileSync('nodes.json'))
const id = (g) => g ? `${g.sessionID}:${g.localID}` : null
const by = new Map(), kids = new Map()
for (const n of N) { by.set(id(n.guid), n); const p = id(n.parentIndex?.guid); if (p) { if (!kids.has(p)) kids.set(p, []); kids.get(p).push(n) } }
for (const [k, v] of kids) v.sort((a, b) => (a.parentIndex.position < b.parentIndex.position ? -1 : 1))
const doc = N.find((n) => n.type === 'DOCUMENT')
const count = (n) => 1 + (kids.get(id(n.guid)) || []).reduce((t, c) => t + count(c), 0)
for (const page of kids.get(id(doc.guid)) || []) {
  const top = kids.get(id(page.guid)) || []
  console.log(`\n## PAGE "${page.name}" (${top.length} top-level)`)
  for (const t of top) console.log(`  ${t.type} "${t.name}" ${Math.round(t.size?.x)}x${Math.round(t.size?.y)} @${Math.round(t.transform?.m02)},${Math.round(t.transform?.m12)} nodes=${count(t)} id=${id(t.guid)}`)
}
