import { render, HOOK } from './render.mjs'
const [id, sc] = process.argv.slice(2)
HOOK.on = true
await render(id, '/tmp/fr/_t.png', 1)
const o = HOOK.out.filter((t) => t.t.trim()).sort((a, b) => (Math.abs(a.y - b.y) < 6 ? a.x - b.x : a.y - b.y))
for (const t of o) console.log(`[${Math.round(t.x)},${Math.round(t.y)} w${Math.round(t.w)} ${t.fs}] ${t.t.replace(/\n/g, ' ⏎ ')}`)
