import { render, RECOLOR } from './render.mjs'
RECOLOR.on = true
const O = '/home/claude/design_portfolio_v2/assets/sber/'
const S = {
  invest: '2001:53503', loading: '2001:53277', account: '2001:54273', account_collapsed: '2001:54341', topup: '2001:54204', faq: '2001:54185',
  iis: '2001:53362', tax: '2001:54182', iis_close: '2001:53411', margin: '2001:53168', margin_details: '2001:53460', closing: '2001:53221', closing_details: '2001:53488', bond_card: '2001:54216',
  stock: '2001:54418', bond: '2001:54860', fund: '2001:54590', currency: '2001:54729', metrics: '2001:55378', dividends: '2001:55661', coupons: '2001:55543', book: '2001:55260', news: '2001:55039', news_error: '2001:55634', news_empty: '2001:55713', history: '2001:55132',
  before1: '2001:53149', before2: '2001:53154', before3: '2001:53152', before4: '2001:53153', before5: '2001:53151', before6: '2001:53150', before7: '2001:53155',
}
const only = process.argv[2] ? process.argv[2].split(',') : null
for (const [k, id] of Object.entries(S)) if (!only || only.includes(k)) { const r = await render(id, O + k + '.webp', 2); console.log(k, r) }
