import { load, node, kids, gid } from './render.mjs'
load()
let c = 0, ex = []
const walk = (id, depth) => { const n = node(id); const pi = n.prototypeInteractions || n.prototypeInteractions; if (pi?.length) { c++; if (ex.length < 5) ex.push(JSON.stringify({ name: n.name, pi }).slice(0, 500)) } kids(id).forEach((k) => walk(gid(k.guid))) }
for (const s of ['2001:53069','2001:53164','2001:54415','2001:59663','2001:112240','2001:115294','2001:125117']) { c = 0; walk(s); console.log(s, node(s).name, 'interactions', c) }
console.log(ex.join('\n'))
