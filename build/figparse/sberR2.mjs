import { render, RECOLOR } from './render.mjs'
RECOLOR.on = true
const O = '/home/claude/design_portfolio_v2/assets/sber/'
const S = { bar_guest: '2001:115332', bar_noacc: '2001:115353', bar_buy: '2001:115311', bar_both: '2001:115425', bar_sellonly: '2001:115374', bar_complex: '2001:115395',
  alert_start: '2001:118016', alert_end: '2001:118085', alert_other: '2001:118154', alert_start_d: '2001:118051', alert_end_d: '2001:118120', alert_other_d: '2001:118189',
  account_dark: '2001:113625', chart_land: '2001:112246', chart_land_d: '2001:112271' }
for (const [k, id] of Object.entries(S)) console.log(k, await render(id, O + k + '.webp', 2))
