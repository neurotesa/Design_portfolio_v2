import fs from 'fs'
import { render, RECOLOR, TR } from './render.mjs'
RECOLOR.on = true; TR.on = true
TR.dict = JSON.parse(fs.readFileSync('i18n/sber_en.json')); TR.atlas = JSON.parse(fs.readFileSync('atlas.json'))
const jobs = process.argv.slice(2)
for (const j of jobs) { const [id, out] = j.split('='); await render(id, out, 1) }
console.log([...TR.miss].slice(0, 40))
