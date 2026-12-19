import fs from 'fs'
const N = JSON.parse(fs.readFileSync('nodes.json'))
const id = (g) => g ? `${g.sessionID}:${g.localID}` : null
const kids = new Map()
for (const n of N) { const p = id(n.parentIndex?.guid); if (p) { if (!kids.has(p)) kids.set(p, []); kids.get(p).push(n) } }
for (const [k, v] of kids) v.sort((a, b) => (a.parentIndex.position < b.parentIndex.position ? -1 : 1))
for (const sid of process.argv.slice(2)) {
  const ch = kids.get(sid) || []
  console.log(`\n# ${sid}: ${ch.length} children`)
  for (const t of ch.slice(0, 80)) console.log(`  ${t.type} "${t.name}" ${Math.round(t.size?.x)}x${Math.round(t.size?.y)} @${Math.round(t.transform?.m02)},${Math.round(t.transform?.m12)} id=${id(t.guid)}`)
}
