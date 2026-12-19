import * as m from './render.mjs'
m.load()
const [parent, pfx, minW] = process.argv.slice(2)
const ch = m.kids(parent).filter((c) => c.type === 'FRAME' && c.size.x >= +(minW || 370) && c.size.x <= 400 && !c.name.startsWith('03'))
for (const c of ch) { const id = m.gid(c.guid); await m.render(id, `/tmp/fr/${pfx}_${id.replace(':', '_')}.png`, 1); console.log(id, '|', c.name, '|', Math.round(c.transform.m02), Math.round(c.transform.m12), Math.round(c.size.y)) }
