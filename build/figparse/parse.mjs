import fs from 'fs'
import { decodeBinarySchema, compileSchema, ByteBuffer } from 'kiwi-schema'
import { decompress } from 'fzstd'
import * as pako from 'pako'
const buf = fs.readFileSync('/home/claude/figfile/x/canvas.fig')
const header = buf.slice(0, 8).toString()
let off = 12
const chunks = []
while (off < buf.length) { const len = buf.readUInt32LE(off); off += 4; chunks.push(buf.slice(off, off + len)); off += len }
const un = (c) => { if (c[0] === 0x28 && c[1] === 0xb5) return decompress(c); try { return pako.inflateRaw(c) } catch { return pako.inflate(c) } }
const schema = decodeBinarySchema(new ByteBuffer(un(chunks[0])))
const S = compileSchema(schema)
const msg = S.decodeMessage(new ByteBuffer(un(chunks[1])))
console.log(header, chunks.length, Object.keys(msg), msg.nodeChanges.length)
fs.writeFileSync('nodes.json', JSON.stringify(msg.nodeChanges, (k, v) => (v instanceof Uint8Array ? undefined : typeof v === 'bigint' ? Number(v) : v)))
