// Russian -> English for rendered Sber screens: dictionary + rules, and a glyph-atlas text layout.
import { Path2D, DOMMatrix } from '@napi-rs/canvas'

const MON = { 'янв.': 'Jan', 'фев.': 'Feb', 'мар.': 'Mar', 'апр.': 'Apr', 'мая': 'May', 'июн.': 'Jun', 'июл.': 'Jul', 'авг.': 'Aug', 'сен.': 'Sep', 'окт.': 'Oct', 'нояб.': 'Nov', 'дек.': 'Dec', 'сен': 'Sep', 'янв': 'Jan', 'дек': 'Dec' }
const SP = /[ \u00a0\u202f]/
function nums(s) {
  // 68 415,62 -> 68,415.62 ; 1 009,06 -> 1,009.06 ; 8,67% -> 8.67%
  s = s.replace(/(\d{1,3}(?:[ \u00a0\u202f]\d{3})+)(?:,(\d+))?/g, (m, a, b) => a.replace(/[ \u00a0\u202f]/g, '\u0001') + (b ? '.' + b : ''))
  s = s.replace(/(\d),(\d)/g, '$1.$2')
  return s.replace(/\u0001/g, ',')
}
const RULES = [
  [/^(.*?) за всё время$/, (m, a) => `${a} all time`],
  [/^(.*?) за год$/, (m, a) => `${a} per year`],
  [/^(.*?) сегодня$/, (m, a) => `${a} today`],
  [/^На конец месяца (.*)$/, (m, a) => `End of month ${a}`],
  [/^Счёт (.*)$/, (m, a) => `Account ${a.replace('Р', 'P')}`],
  [/^Лимитная заявка · (.*)$/, (m, a) => `Limit order · ${a}`],
  [/^Стоп-заявка · (.*)$/, (m, a) => `Stop order · ${a}`],
  [/^(.*), вчера$/, (m, a) => `${a}, yesterday`],
  [/^([−\-–]?\s?[\d.,]+(?: \/ [\d.,]+)?) шт\.$/, (m, a) => `${a} ${/^[−\-–]?\s?1$/.test(a) ? 'pc' : 'pcs'}`],
  [/^(\d+) (янв\.|дек\.|сен|фев\.|мар\.|апр\.|июн\.|июл\.|авг\.|окт\.|нояб\.)(?: (\d\d))?$/, (m, d, mo, y) => `${MON[mo]} ${d}`],
  [/^(.*) млрд ₽$/, (m, a) => `${a}B ₽`],
  [/^(.*) тыс\.$/, (m, a) => `${a}K`],
]
const norm = (s) => s.replace(/\s+/g, ' ').trim()
export function trText(s0, TR) {
  if (!TR.nd) { TR.nd = {}; for (const [k, v] of Object.entries(TR.dict)) TR.nd[norm(k)] = v }
  if (TR.nd[norm(s0)] !== undefined) return TR.nd[norm(s0)]
  let s = nums(s0)
  for (const [re, f] of RULES) { const m = s.match(re); if (m) { s = s.replace(re, f); break } }
  s = s.replace(/₺/g, '₺')
  if (/[А-Яа-яЁё]/.test(s)) TR.miss.add(s0)
  return s
}

// Cyrillic letters drawn the same as Latin ones
const HOMO = { a: 'а', c: 'с', e: 'е', o: 'о', p: 'р', x: 'х', y: 'у', A: 'А', B: 'В', C: 'С', E: 'Е', H: 'Н', K: 'К', M: 'М', O: 'О', P: 'Р', T: 'Т', X: 'Х' }
const W = { Regular: 400, Medium: 500, Semibold: 600, Bold: 700 }
function glyph(A, fam, style, ch) {
  const tries = []
  const fams = [fam, 'SB Sans Text', 'SB Sans Display', 'SB Sans Interface']
  const styles = Object.keys(W).sort((a, b) => Math.abs(W[a] - (W[style] || 400)) - Math.abs(W[b] - (W[style] || 400)))
  tries.push([fam, style, ch]); if (HOMO[ch]) tries.push([fam, style, HOMO[ch]])
  for (const f of fams) for (const st of styles) { tries.push([f, st, ch]); if (HOMO[ch]) tries.push([f, st, HOMO[ch]]) }
  for (const st of styles) tries.push(['Inter', st, ch])
  for (const [f, st, c] of tries) { const g = A[f + '|' + st]?.[c]; if (g) return g }
  return null
}

export function measureGrow(n, TR) {
  if (n.textAutoResize !== 'WIDTH_AND_HEIGHT' || !n.textData?.characters) return 0
  const en = trText(n.textData.characters, TR)
  if (en === n.textData.characters) return 0
  const { width } = metrics(n, TR)
  const w = Math.max(...en.split('\n').map(width))
  return w - n.size.x
}
function metrics(n, TR) {
  const d = n.derivedTextData
  const f = n.fontName || { family: 'SB Sans Text', style: 'Regular' }
  const fs = d?.glyphs?.[0]?.fontSize || n.fontSize || 14
  const A = TR.atlas
  const ls = n.letterSpacing ? (n.letterSpacing.units === 'PERCENT' ? (n.letterSpacing.value / 100) * fs : n.letterSpacing.value) : 0
  const adv = (ch) => (ch === ' ' ? (glyph(A, f.family, f.style, ' ')?.a ?? 0.27) * fs + ls : ((glyph(A, f.family, f.style, ch)?.a ?? 0.55) * fs + ls))
  return { f, fs, A, ls, adv, width: (str) => [...str].reduce((t, c) => t + adv(c), 0) }
}

export async function layoutEN(ctx, n, en, TR, parent, fillWith, P) {
  const d = n.derivedTextData
  const f = n.fontName || { family: 'SB Sans Text', style: 'Regular' }
  const fs = d?.glyphs?.[0]?.fontSize || n.fontSize || 14
  const A = TR.atlas
  const ls = n.letterSpacing ? (n.letterSpacing.units === 'PERCENT' ? (n.letterSpacing.value / 100) * fs : n.letterSpacing.value) : 0
  const adv = (ch) => (ch === ' ' ? (glyph(A, f.family, f.style, ' ')?.a ?? 0.27) * fs + ls : ((glyph(A, f.family, f.style, ch)?.a ?? 0.55) * fs + ls))
  const width = (str) => [...str].reduce((t, c) => t + adv(c), 0)
  const autoW = n.textAutoResize === 'WIDTH_AND_HEIGHT'
  const oldW = n.size.x
  let k = 1
  // lines
  let lines = []
  for (const para of en.split('\n')) {
    if (autoW) { lines.push(para); continue }
    let cur = ''
    for (const word of para.split(' ')) {
      const t = cur ? cur + ' ' + word : word
      if (width(t) > oldW + 0.5 && cur) { lines.push(cur); cur = word } else cur = t
    }
    lines.push(cur)
  }
  // a label in a tight container (tab pill, button): shrink to fit instead of overflowing it
  const canGrow = !!(parent && parent.stackMode === 'HORIZONTAL' && parent.stackPrimarySizing !== 'FIXED')
  if (autoW) {
    const wMax = Math.max(...lines.map(width))
  const tight = !canGrow && parent && parent.size && parent.size.x - oldW < 48 && parent.size.x < 260
    if (tight && wMax > oldW * 1.04) k = Math.max(0.72, (oldW * 1.04) / wMax)
  }
  const b0 = d?.baselines?.[0]
  const step = d?.baselines?.length > 1 ? d.baselines[1].position.y - b0.position.y : (b0?.lineHeight || fs * 1.25)
  let y = b0 ? b0.position.y : fs
  if (k < 1) y -= (1 - k) * fs * 0.36
  const align = n.textAlignHorizontal || 'LEFT'
  // auto-width text on the right half of the screen is anchored at its right edge (amounts in rows)
  const absX = (ctx.getTransform().e - (TR.pad || 0)) / TR.scale
  const anchorRight = autoW && !canGrow && align === 'LEFT' && absX > 375 * 0.5 && k === 1
  const st = new Map((n.textData?.styleOverrideTable || []).map((s) => [s.styleID, s]))
  const sid = (n.textData?.characterStyleIDs || [])[0] || 0
  const fills = ((st.get(sid)?.fillPaints) || n.fillPaints || []).filter((p) => p.visible !== false)
  for (const line of lines) {
    const lw = width(line) * k
    let x = 0
    if (autoW && canGrow) x = 0
    else if (align === 'CENTER') x = (oldW - lw) / 2
    else if (align === 'RIGHT' || anchorRight) x = oldW - lw
    else if (k < 1) x = (oldW - lw) / 2
    const p = new Path2D()
    for (const ch of line) {
      const g = ch === ' ' ? null : glyph(A, f.family, f.style, ch)
      if (g) p.addPath(P(g.b), new DOMMatrix([fs * k, 0, 0, -fs * k, x, y]))
      x += adv(ch) * k
    }
    for (const pt of fills) await fillWith(ctx, [[p, 'nonzero']], pt, n.size.x, n.size.y)
    y += step
  }
  if (!autoW || anchorRight || k < 1 || (!canGrow && align !== 'LEFT')) return 0
  return canGrow ? Math.max(...lines.map(width)) - oldW : Math.max(0, Math.max(...lines.map(width)) - oldW)
}
