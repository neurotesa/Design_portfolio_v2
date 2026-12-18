import fs from 'fs'
import { render, RECOLOR, TR } from './render.mjs'
RECOLOR.on = true
TR.dict = JSON.parse(fs.readFileSync('i18n/sber_en.json')); TR.atlas = JSON.parse(fs.readFileSync('atlas.json'))
const S = { stock: '2001:54418', bond: '2001:54860', fund: '2001:54590', currency: '2001:54729', metrics: '2001:55378', dividends: '2001:55661', coupons: '2001:55543', book: '2001:55260', news: '2001:55039', news_error: '2001:55634', news_empty: '2001:55713', history: '2001:55132' }
const out = {}
for (const lang of ['ru', 'en']) {
  TR.on = lang === 'en'; out[lang] = {}
  const dir = lang === 'en' ? '/home/claude/design_portfolio_v2/assets/sber/en/' : '/home/claude/design_portfolio_v2/assets/sber/'
  for (const [k, id] of Object.entries(S)) {
    globalThis.POS = []; globalThis.TXT = []
    await render(id, dir + k + '.webp', 2)
    const pills = globalThis.POS.filter(p => p.y > 90 && p.y < 150)
    out[lang][k] = pills.map(p => { const t = globalThis.TXT.find(t => t.x >= p.x - 1 && t.x <= p.x + p.w && t.y >= p.y - 1 && t.y <= p.y + p.h); return [Math.round(p.x), Math.round(p.y), Math.round(p.w), Math.round(p.h), t?.t] })
  }
}
globalThis.POS = null; globalThis.TXT = null
fs.writeFileSync('tabs.json', JSON.stringify(out, null, 1))
console.log(JSON.stringify(out.ru.stock), JSON.stringify(out.en.stock), JSON.stringify(out.en.bond))
