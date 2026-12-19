import { load, node, kids, gid } from './render.mjs'
load()
// count fonts used in mobile screens and in EN presentation screens
const cnt = new Map()
const walk = (id) => { const n = node(id); if (n.type === 'TEXT') { const k = n.fontName ? n.fontName.family + ' ' + n.fontName.style : '?'; cnt.set(k, (cnt.get(k) || 0) + 1) } for (const c of kids(id)) walk(gid(c.guid)) }
walk('2001:57736')
console.log([...cnt].sort((a, b) => b[1] - a[1]).slice(0, 12))
// screens in EN presentation
for (const c of kids('2001:57736')) if ((c.type === 'FRAME' || c.type === 'INSTANCE') && c.size.x >= 300 && c.size.x <= 400 && c.size.y > 500) console.log(gid(c.guid), c.type, c.name.slice(0, 40), Math.round(c.size.x) + 'x' + Math.round(c.size.y), Math.round(c.transform.m02), Math.round(c.transform.m12))
