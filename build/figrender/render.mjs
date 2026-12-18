// Offline renderer for Figma .fig (kiwi) files: draws a node subtree to PNG.
import fs from 'fs'
import path from 'path'
import { decodeBinarySchema, compileSchema, ByteBuffer } from 'kiwi-schema'
import { decompress } from 'fzstd'
import * as pako from 'pako'
import { createCanvas, Path2D, loadImage, DOMMatrix } from '@napi-rs/canvas'

const DIR = '/home/claude/figfile/x'
let MSG, BY, KIDS, BYKEY, STYLE
export function load() {
  if (MSG) return
  const buf = fs.readFileSync(DIR + '/canvas.fig')
  let off = 12; const chunks = []
  while (off < buf.length) { const len = buf.readUInt32LE(off); off += 4; chunks.push(buf.slice(off, off + len)); off += len }
  const un = (c) => (c[0] === 0x28 && c[1] === 0xb5 ? decompress(c) : (() => { try { return pako.inflateRaw(c) } catch { return pako.inflate(c) } })())
  const S = compileSchema(decodeBinarySchema(new ByteBuffer(un(chunks[0]))))
  MSG = S.decodeMessage(new ByteBuffer(un(chunks[1])))
  BY = new Map(); KIDS = new Map(); STYLE = new Map()
  for (const n of MSG.nodeChanges) {
    BY.set(gid(n.guid), n)
    const p = gid(n.parentIndex?.guid)
    if (p) { if (!KIDS.has(p)) KIDS.set(p, []); KIDS.get(p).push(n) }
    if (n.key) STYLE.set(n.key, n)
  }
  for (const v of KIDS.values()) v.sort((a, b) => (a.parentIndex.position < b.parentIndex.position ? -1 : a.parentIndex.position > b.parentIndex.position ? 1 : 0))
}
export const gid = (g) => (g ? `${g.sessionID}:${g.localID}` : null)
export const node = (id) => BY.get(id)
export const kids = (id) => KIDS.get(id) || []

/* ---------- geometry ---------- */
const pathCache = new Map()
function blobPath(i) {
  if (pathCache.has(i)) return pathCache.get(i)
  const b = MSG.blobs[i].bytes, dv = new DataView(b.buffer, b.byteOffset, b.byteLength)
  let o = 0, d = ''
  const f = () => { const v = dv.getFloat32(o, true); o += 4; return +v.toFixed(3) }
  while (o < b.length) {
    const c = b[o++]
    if (c === 0) { if (d) d += 'Z' }
    else if (c === 1) d += `M${f()} ${f()}`
    else if (c === 2) d += `L${f()} ${f()}`
    else if (c === 3) d += `Q${f()} ${f()} ${f()} ${f()}`
    else if (c === 4) d += `C${f()} ${f()} ${f()} ${f()} ${f()} ${f()}`
    else break
  }
  pathCache.set(i, d)
  return d
}
const P = (i) => new Path2D(blobPath(i))
const rule = (g) => (g.windingRule === 'ODD' ? 'evenodd' : 'nonzero')

/* ---------- images ---------- */
const imgCache = new Map()
async function image(hash) {
  const h = Buffer.from(hash).toString('hex')
  if (imgCache.has(h)) return imgCache.get(h)
  let im = null
  try { im = await loadImage(fs.readFileSync(path.join(DIR, 'images', h))) } catch { im = null }
  imgCache.set(h, im)
  return im
}

/* ---------- paint ---------- */
// optional brand recolour: purple hues -> Sber green, keeping saturation and lightness
export const RECOLOR = { on: false, hue: 131 }
function remap(c) {
  if (!RECOLOR.on) return c
  const r = c.r, g = c.g, b = c.b, mx = Math.max(r, g, b), mn = Math.min(r, g, b), l = (mx + mn) / 2, d = mx - mn
  if (d < 0.08) return c
  const s = d / (1 - Math.abs(2 * l - 1))
  let h = mx === r ? ((g - b) / d) % 6 : mx === g ? (b - r) / d + 2 : (r - g) / d + 4
  h = (h * 60 + 360) % 360
  if (h < 250 || h > 325) return c
  const H = RECOLOR.hue, C = (1 - Math.abs(2 * l - 1)) * s, X = C * (1 - Math.abs(((H / 60) % 2) - 1)), m = l - C / 2
  const [R, G, B] = H < 60 ? [C, X, 0] : H < 120 ? [X, C, 0] : H < 180 ? [0, C, X] : H < 240 ? [0, X, C] : H < 300 ? [X, 0, C] : [C, 0, X]
  return { r: R + m, g: G + m, b: B + m, a: c.a }
}
const rgba = (c0, a = 1) => { const c = remap(c0); return `rgba(${Math.round(c.r * 255)},${Math.round(c.g * 255)},${Math.round(c.b * 255)},${(c.a ?? 1) * a})` }
function inv(t) {
  const { m00: a, m01: b, m02: c, m10: d, m11: e, m12: f } = t
  const det = a * e - b * d
  return { m00: e / det, m01: -b / det, m02: (b * f - c * e) / det, m10: -d / det, m11: a / det, m12: (c * d - a * f) / det }
}
const ap = (t, x, y) => [t.m00 * x + t.m01 * y + t.m02, t.m10 * x + t.m11 * y + t.m12]

async function fillWith(ctx, paths, paint, w, h) {
  if (paint.visible === false) return
  const op = paint.opacity ?? 1
  if (op <= 0) return
  ctx.save()
  if (paint.blendMode && paint.blendMode !== 'NORMAL' && paint.blendMode !== 'PASS_THROUGH') {
    const m = { MULTIPLY: 'multiply', SCREEN: 'screen', OVERLAY: 'overlay', DARKEN: 'darken', LIGHTEN: 'lighten', COLOR_DODGE: 'color-dodge', COLOR_BURN: 'color-burn', HARD_LIGHT: 'hard-light', SOFT_LIGHT: 'soft-light', DIFFERENCE: 'difference', EXCLUSION: 'exclusion', HUE: 'hue', SATURATION: 'saturation', COLOR: 'color', LUMINOSITY: 'luminosity', LINEAR_BURN: 'multiply', LINEAR_DODGE: 'lighter' }[paint.blendMode]
    if (m) ctx.globalCompositeOperation = m
  }
  if (paint.type === 'SOLID') {
    ctx.fillStyle = rgba(paint.color, op)
    for (const [p, r] of paths) ctx.fill(p, r)
  } else if (paint.type?.startsWith('GRADIENT')) {
    const T = inv(paint.transform || { m00: 1, m01: 0, m02: 0, m10: 0, m11: 1, m12: 0 })
    const S = (x, y) => { const [u, v] = ap(T, x, y); return [u * w, v * h] }
    let g
    if (paint.type === 'GRADIENT_LINEAR') { const [x0, y0] = S(0, 0.5), [x1, y1] = S(1, 0.5); g = ctx.createLinearGradient(x0, y0, x1, y1) }
    else {
      // radial / angular / diamond: approximate as radial (ellipse via transform)
      const [cx, cy] = S(0.5, 0.5), [ex, ey] = S(1, 0.5), [fx, fy] = S(0.5, 1)
      const rx = Math.hypot(ex - cx, ey - cy), ry = Math.hypot(fx - cx, fy - cy)
      const ang = Math.atan2(ey - cy, ex - cx)
      ctx.translate(cx, cy); ctx.rotate(ang); ctx.scale(1, ry / (rx || 1))
      g = ctx.createRadialGradient(0, 0, 0, 0, 0, rx)
      const m = ctx.getTransform().inverse()
      // paths must be drawn in original space: undo for fill by applying inverse to paths via setTransform trick
      for (const s of paint.stops || []) g.addColorStop(Math.min(1, Math.max(0, s.position)), rgba(s.color, op))
      ctx.fillStyle = g
      const back = new Path2D(); for (const [p] of paths) back.addPath(p, m)
      ctx.fill(back, paths[0]?.[1] || 'nonzero')
      ctx.restore(); return
    }
    for (const s of paint.stops || []) g.addColorStop(Math.min(1, Math.max(0, s.position)), rgba(s.color, op))
    ctx.fillStyle = g
    for (const [p, r] of paths) ctx.fill(p, r)
  } else if (paint.type === 'IMAGE' && paint.image?.hash) {
    const im = await image(paint.image.hash)
    if (im) {
      const clip = new Path2D(); for (const [p] of paths) clip.addPath(p)
      ctx.clip(clip, paths[0]?.[1] || 'nonzero')
      ctx.globalAlpha *= op
      const iw = im.width, ih = im.height, mode = paint.imageScaleMode || 'FILL'
      if (mode === 'FIT' || mode === 'FILL') {
        const s = mode === 'FILL' ? Math.max(w / iw, h / ih) : Math.min(w / iw, h / ih)
        ctx.drawImage(im, (w - iw * s) / 2, (h - ih * s) / 2, iw * s, ih * s)
      } else if (mode === 'TILE') {
        const s = paint.scale || 1
        for (let y = 0; y < h; y += ih * s) for (let x = 0; x < w; x += iw * s) ctx.drawImage(im, x, y, iw * s, ih * s)
      } else {
        // CROP / STRETCH: paint.transform maps node-unit space to image-unit space
        const T = inv(paint.transform || { m00: 1, m01: 0, m02: 0, m10: 0, m11: 1, m12: 0 })
        ctx.transform(T.m00 * w, T.m10 * h, T.m01 * w, T.m11 * h, T.m02 * w, T.m12 * h)
        ctx.drawImage(im, 0, 0, 1, 1)
      }
    }
  }
  ctx.restore()
}

/* ---------- instance resolution ---------- */
const K = (n) => gid(n.overrideKey) || gid(n.guid)
function eff(n, pathKey, ov, der) {
  const o = ov.get(pathKey), d = der.get(pathKey)
  if (!o && !d) return n
  const r = { ...n }
  if (o) {
    for (const [k, v] of Object.entries(o)) if (k !== 'guidPath') r[k] = v
    if (o.styleIdForFill && !o.fillPaints) { const s = STYLE.get(o.styleIdForFill.assetRef?.key); if (s?.fillPaints) r.fillPaints = s.fillPaints }
    if (o.styleIdForStrokeFill && !o.strokePaints) { const s = STYLE.get(o.styleIdForStrokeFill.assetRef?.key); if (s?.fillPaints) r.strokePaints = s.fillPaints }
    if (o.styleIdForEffect && !o.effects) { const s = STYLE.get(o.styleIdForEffect.assetRef?.key); if (s?.effects) r.effects = s.effects }
  }
  if (d) for (const [k, v] of Object.entries(d)) if (k !== 'guidPath') r[k] = v
  return r
}
function addMap(m, list, prefix) {
  for (const o of list || []) {
    const k = prefix + o.guidPath.guids.map(gid).join('/')
    if (!m.has(k)) m.set(k, o)
    else m.set(k, { ...o, ...m.get(k) }) // outer wins
  }
}

/* ---------- render ---------- */
function shapes(n, key) {
  const g = n[key] || []
  return g.map((x) => [P(x.commandsBlob), rule(x)])
}

async function drawNode(ctx, n0, prefix, ov, der, props) {
  const pk = prefix === null ? '' : prefix + K(n0)
  let n = eff(n0, pk, ov, der)
  // component property refs (visibility, text, swap)
  if (n.componentPropRefs && props) for (const r of n.componentPropRefs) {
    const a = props.get(gid(r.defID)); if (!a) continue
    if (r.componentPropNodeField === 'VISIBLE' && a.boolValue !== undefined) n = { ...n, visible: a.boolValue }
    if (r.componentPropNodeField === 'OVERRIDDEN_SYMBOL_ID' && a.guidValue) n = { ...n, overriddenSymbolID: a.guidValue }
  }
  if (n.visible === false) return
  if (n.type === 'SLICE' || n.type === 'VARIABLE' || n.type === 'VARIABLE_SET' || n.type === 'BRUSH') return
  ctx.save()
  const t = n.transform; if (t) ctx.transform(t.m00, t.m10, t.m01, t.m11, t.m02, t.m12)
  if (n.opacity !== undefined && n.opacity < 1) ctx.globalAlpha *= n.opacity
  if (n.blendMode && !['NORMAL', 'PASS_THROUGH'].includes(n.blendMode)) {
    const m = { MULTIPLY: 'multiply', SCREEN: 'screen', OVERLAY: 'overlay', DARKEN: 'darken', LIGHTEN: 'lighten', COLOR_BURN: 'color-burn', COLOR_DODGE: 'color-dodge', LUMINOSITY: 'luminosity' }[n.blendMode]
    if (m) ctx.globalCompositeOperation = m
  }
  const w = n.size?.x || 0, h = n.size?.y || 0
  const effects = (n.effects || []).filter((e) => e.visible !== false)
  const blur = effects.find((e) => e.type === 'FOREGROUND_BLUR' || e.type === 'LAYER_BLUR')
  if (blur) ctx.filter = `blur(${(blur.radius || 0) / 2}px)`

  let fills = shapes(n, 'fillGeometry'), strokes = shapes(n, 'strokeGeometry')
  // translated text can make a hugging horizontal container (tab pill, chip, header row) wider
  let grow = 0
  const hugH = n.stackMode === 'HORIZONTAL' && n.stackPrimarySizing !== 'FIXED'
  if (TR.on && hugH && ['FRAME', 'INSTANCE', 'SYMBOL'].includes(n.type)) {
    grow = await growOf(n, pk, prefix, ov, der, props)
    if (Math.abs(grow) > 0.5) {
      const r = n.cornerRadius ?? n.rectangleTopLeftCornerRadius ?? 0
      const rr = new Path2D(); rr.roundRect(0, 0, w + grow, h, Math.min(r, h / 2))
      if (fills.length) fills = [[rr, 'nonzero']]
      strokes = []
    } else grow = 0
  }
  PARENTS.push(n)
  if (globalThis.POS && hugH && h >= 26 && h <= 44) { const m = ctx.getTransform(); globalThis.POS.push({ x: (m.e - (TR.pad||0)) / TR.scale, y: (m.f - (TR.pad||0)) / TR.scale, w: w + grow, h }) }
  // drop shadows: draw the shape's silhouette with a shadow
  for (const e of effects.filter((e) => e.type === 'DROP_SHADOW')) {
    const sil = fills.length ? fills : strokes
    if (!sil.length) continue
    ctx.save()
    ctx.shadowColor = rgba(e.color); ctx.shadowBlur = e.radius || 0; ctx.shadowOffsetX = e.offset?.x || 0; ctx.shadowOffsetY = e.offset?.y || 0
    // draw far away and shift shadow back so only the shadow lands
    const big = 100000
    ctx.shadowOffsetX += big
    ctx.translate(-big, 0)
    ctx.fillStyle = '#000'
    for (const [p, r] of sil) ctx.fill(p, r)
    ctx.restore()
  }
  if (n.type !== 'TEXT') {
    for (const pt of n.fillPaints || []) await fillWith(ctx, fills, pt, w, h)
  } else grow = (await drawText(ctx, n)) || 0
  // children
  const isContainer = ['FRAME', 'INSTANCE', 'SYMBOL', 'GROUP', 'SECTION', 'CANVAS'].includes(n.type)
  if (isContainer) {
    ctx.save()
    if (['FRAME', 'INSTANCE', 'SYMBOL', 'SECTION'].includes(n.type) && !n.frameMaskDisabled) {
      if (fills.length) { const c = new Path2D(); for (const [p] of fills) c.addPath(p); ctx.clip(c) } else { ctx.beginPath(); ctx.rect(0, 0, w + grow, h); ctx.clip() }
    }
    let childProps = props
    if (n.type === 'INSTANCE') {
      const sid = gid(n.overriddenSymbolID) || gid(n.symbolData?.symbolID)
      const children = BY.get(sid) ? kids(sid) : []
      const np = pk ? pk + '/' : ''
      if (prefix === null) { ov = new Map(); der = new Map() }
      addMap(ov, n.symbolData?.symbolOverrides, np)
      addMap(der, n.derivedSymbolData, np)
      childProps = new Map(props || [])
      for (const a of n.componentPropAssignments || []) if (!childProps.has(gid(a.defID))) childProps.set(gid(a.defID), a.value)
      await drawList(ctx, children, np, ov, der, childProps, n.stackMode === 'HORIZONTAL')
    } else {
      await drawList(ctx, kids(gid(n.guid)), prefix, ov, der, childProps, n.stackMode === 'HORIZONTAL')
    }
    ctx.restore()
  }
  // strokes on top
  // Figma stores INSIDE/OUTSIDE strokes as a doubled centre band: clip it to (or away from) the fill shape
  const sps = (n.strokePaints || []).filter((p) => p.visible !== false)
  if (sps.length && strokes.length) {
    ctx.save()
    const al = n.strokeAlign, fg = shapes(n, 'fillGeometry')
    if (al === 'INSIDE' && fg.length) { const c = new Path2D(); for (const [p] of fg) c.addPath(p); ctx.clip(c, fg[0][1]) }
    else if (al === 'OUTSIDE' && fg.length) { const c = new Path2D(); c.rect(-1e5, -1e5, 2e5, 2e5); for (const [p] of fg) c.addPath(p); ctx.clip(c, 'evenodd') }
    for (const pt of sps) await fillWith(ctx, strokes, pt, w, h)
    ctx.restore()
  }
  PARENTS.pop()
  ctx.restore()
  return grow
}

// how much wider a node becomes once its text is translated (only hugging horizontal layouts pass growth up)
async function growOf(n, pk, prefix, ov, der, props) {
  if (n.visible === false) return 0
  if (n.type === 'TEXT') return measureGrow(n, TR, PARENTS)
  if (!(n.stackMode === 'HORIZONTAL' && n.stackPrimarySizing !== 'FIXED')) return 0
  let list, np = prefix, o = ov, d = der, pr = props
  if (n.type === 'INSTANCE') {
    const sid = gid(n.overriddenSymbolID) || gid(n.symbolData?.symbolID)
    list = BY.get(sid) ? kids(sid) : []
    np = pk ? pk + '/' : ''
    if (prefix === null) { o = new Map(); d = new Map() }
    addMap(o, n.symbolData?.symbolOverrides, np); addMap(d, n.derivedSymbolData, np)
    pr = new Map(props || []); for (const a of n.componentPropAssignments || []) if (!pr.has(gid(a.defID))) pr.set(gid(a.defID), a.value)
  } else list = kids(gid(n.guid))
  let g = 0
  for (const c of list) {
    const k = np === null ? '' : np + K(c)
    let e = eff(c, k, o, d)
    if (e.componentPropRefs && pr) for (const r of e.componentPropRefs) { const a = pr.get(gid(r.defID)); if (a && r.componentPropNodeField === 'VISIBLE' && a.boolValue !== undefined) e = { ...e, visible: a.boolValue } }
    if (e.stackPositioning === 'ABSOLUTE') continue
    g += await growOf(e, k, np, o, d, pr)
  }
  return g
}

// masks: a child with mask=true clips the siblings after it
async function drawList(ctx, list, prefix, ov, der, props, horiz) {
  let masked = false, shift = 0
  for (const c of list) {
    const k = prefix === null ? '' : prefix + K(c)
    const e = eff(c, k, ov, der)
    if (e.mask && e.visible !== false) {
      if (masked) ctx.restore()
      ctx.save(); masked = true
      const t = e.transform
      const geo = (e.fillGeometry || []).map((g) => P(g.commandsBlob))
      const clip = new Path2D()
      const m = t ? new DOMMatrix([t.m00, t.m10, t.m01, t.m11, t.m02, t.m12]) : undefined
      for (const p of geo) clip.addPath(p, m)
      if (geo.length) ctx.clip(clip)
      continue
    }
    if (shift) { ctx.save(); ctx.translate(shift, 0) }
    const g = await drawNode(ctx, c, prefix, ov, der, props)
    if (shift) ctx.restore()
    if (horiz && g && e.stackPositioning !== 'ABSOLUTE') shift += g
  }
  if (masked) ctx.restore()
}

export const HOOK = { on: false, out: [] }
const PARENTS = []
export const TR = { on: false, dict: {}, atlas: null, miss: new Set(), scale: 1 }
import { trText, layoutEN, measureGrow } from './tr.mjs'
async function drawText(ctx, n) {
  if (globalThis.TXT && n.textData?.characters) { const m = ctx.getTransform(); globalThis.TXT.push({ t: n.textData.characters, x: (m.e - (TR.pad||0)) / TR.scale, y: (m.f - (TR.pad||0)) / TR.scale }) }
  if (TR.on && n.textData?.characters) { const en = trText(n.textData.characters, TR); if (en !== null && en !== n.textData.characters) { return await layoutEN(ctx, n, en, TR, PARENTS[PARENTS.length - 2], fillWith, P) } }
  if (HOOK.on) { const m = ctx.getTransform(); HOOK.out.push({ t: n.textData?.characters || '', x: m.e, y: m.f, w: n.size?.x * m.a, fs: n.fontSize, name: n.name }); return }
  const d = n.derivedTextData
  if (!d?.glyphs) return
  const fills = (n.fillPaints || []).filter((p) => p.visible !== false)
  const styles = new Map((n.textData?.styleOverrideTable || []).map((s) => [s.styleID, s]))
  const ids = n.textData?.characterStyleIDs || []
  for (const g of d.glyphs) {
    if (g.commandsBlob === undefined) continue
    const sid = ids[g.firstCharacter] || 0
    const st = styles.get(sid)
    const fp = (st?.fillPaints || fills).filter((p) => p.visible !== false)
    const p = new Path2D()
    const fs = g.fontSize
    p.addPath(P(g.commandsBlob), new DOMMatrix([fs, 0, 0, -fs, g.position.x, g.position.y]))
    for (const pt of fp) await fillWith(ctx, [[p, 'nonzero']], pt, n.size.x, n.size.y)
  }
  // underline / strikethrough
  for (const dec of d.decorations || []) for (const r of dec.rects || []) {
    ctx.fillStyle = rgba((fills[0] || {}).color || { r: 0, g: 0, b: 0 }, fills[0]?.opacity ?? 1)
    ctx.fillRect(r.x, r.y, r.w, r.h)
  }
}

export async function render(id, out, scale = 2, pad = 0) {
  load()
  const n = BY.get(id)
  const w = Math.ceil(n.size.x * scale) + pad * 2, h = Math.ceil(n.size.y * scale) + pad * 2
  const cv = createCanvas(w, h), ctx = cv.getContext('2d')
  ctx.translate(pad, pad); ctx.scale(scale, scale); TR.scale = scale; TR.pad = pad
  const root = { ...n, transform: { m00: 1, m01: 0, m02: 0, m10: 0, m11: 1, m12: 0 } }
  await drawNode(ctx, root, null, new Map(), new Map(), null)
  fs.writeFileSync(out, await cv.encode(out.endsWith('.webp') ? 'webp' : 'png', 90))
  return [w, h]
}

if (process.argv[1]?.endsWith('/render.mjs')) {
  const [id, out, sc] = process.argv.slice(2)
  console.log(await render(id, out, +(sc || 2)))
}
export const _blob = (i) => blobPath(i)
export const _all = () => MSG.nodeChanges
