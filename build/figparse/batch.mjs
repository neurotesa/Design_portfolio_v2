import { render } from './render.mjs'
const jobs = JSON.parse(process.argv[2])
for (const [id, out, sc] of jobs) { const t = Date.now(); try { const r = await render(id, out, sc); console.log(out, r, Date.now() - t + 'ms') } catch (e) { console.log(out, 'ERR', e.message.slice(0, 200)) } }
