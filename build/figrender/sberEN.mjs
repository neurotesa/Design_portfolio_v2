import fs from 'fs'
import { render, RECOLOR, TR } from './render.mjs'
RECOLOR.on = true; TR.on = true
TR.dict = JSON.parse(fs.readFileSync('i18n/sber_en.json')); TR.atlas = JSON.parse(fs.readFileSync('atlas.json'))
const O = '/home/claude/design_portfolio_v2/assets/sber/en/'
fs.mkdirSync(O, { recursive: true })
const S = { invest: '2001:53503', loading: '2001:53277', account: '2001:54273', account_collapsed: '2001:54341', topup: '2001:54204', faq: '2001:54185',
  iis: '2001:53362', tax: '2001:54182', iis_close: '2001:53411', margin: '2001:53168', margin_details: '2001:53460', closing: '2001:53221', closing_details: '2001:53488', bond_card: '2001:54216',
  stock: '2001:54418', bond: '2001:54860', fund: '2001:54590', currency: '2001:54729', metrics: '2001:55378', dividends: '2001:55661', coupons: '2001:55543', book: '2001:55260', news: '2001:55039', news_error: '2001:55634', news_empty: '2001:55713', history: '2001:55132',
  bar_guest: '2001:115332', bar_noacc: '2001:115353', bar_buy: '2001:115311', bar_both: '2001:115425', bar_sellonly: '2001:115374', bar_complex: '2001:115395',
  alert_start: '2001:118016', alert_end: '2001:118085', alert_other: '2001:118154', alert_start_d: '2001:118051', alert_end_d: '2001:118120', alert_other_d: '2001:118189',
  account_dark: '2001:113625', chart_land: '2001:112246' }
for (const [k, id] of Object.entries(S)) await render(id, O + k + '.webp', 2)
console.log('miss', [...TR.miss])
