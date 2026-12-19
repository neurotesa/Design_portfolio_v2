import { render, HOOK } from './render.mjs'
const [id, re] = process.argv.slice(2)
HOOK.on = true; HOOK.out = []
await render(id, '/tmp/fr/_t.png', 1)
for (const t of HOOK.out) if (new RegExp(re).test(t.t)) console.log(Math.round(t.x), Math.round(t.y), Math.round(t.w), '|', t.t.replace(/\n/g, ' ').slice(0, 40))
