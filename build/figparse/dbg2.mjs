import { load, node, _all } from './render.mjs'
load()
const all=_all()
for (const n of all) if (n.name==='Rectangle 124' && n.strokeGeometry) { console.log(n.size, n.strokeWeight, n.strokeAlign, n.cornerRadius, JSON.stringify(n.strokeGeometry).slice(0,200)); break }
import { _blob } from './render.mjs'
console.log(_blob(5363))
