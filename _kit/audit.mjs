#!/usr/bin/env node
/**
 * Second gate, stricter than verify.mjs. Run both.
 *
 *   node _kit/audit.mjs <template-dir> [--shots <dir>] [--only page.html] [--all-engines]
 *
 * For every page: sideways scrolling at 320, 390, 768, 1024 and 1440 px, console
 * errors, missing images, dead anchors, duplicate ids, axe (WCAG A and AA) in
 * light and dark, requests to other hosts, placeholder text, page weight.
 * --shots writes full-page pictures (1440 and 390 px, light and dark).
 */
import { chromium, firefox, webkit } from 'playwright'
import AxeBuilder from '@axe-core/playwright'
import http from 'node:http'
import fs from 'node:fs'
import path from 'node:path'

const DIR = path.resolve(process.argv[2] || '.')
const opt = (n) => { const i = process.argv.indexOf(n); return i > -1 ? process.argv[i + 1] : null }
const SHOTS = opt('--shots'); const ONLY = opt('--only'); const ALL = process.argv.includes('--all-engines')
if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true })
const MIME = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.mjs': 'text/javascript', '.svg': 'image/svg+xml', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.avif': 'image/avif', '.woff2': 'font/woff2', '.json': 'application/json', '.pdf': 'application/pdf', '.webmanifest': 'application/manifest+json' }
const server = http.createServer((q, r) => {
  const f = path.join(DIR, decodeURIComponent(q.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html'))
  if (!f.startsWith(DIR) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end() }
  r.writeHead(200, { 'content-type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r)
}).listen(0)
const BASE = `http://localhost:${server.address().port}/`
const pages = fs.readdirSync(DIR).filter((f) => f.endsWith('.html') && (!ONLY || f === ONLY)).sort()
const bad = []; const say = (pg, m) => bad.push(`${pg}: ${m}`)

const load = async (ctx, pg, tag, errs = true) => {
  const p = await ctx.newPage(); const ext = new Set(); let bytes = 0
  if (errs) {
    p.on('pageerror', (e) => say(pg, `[${tag}] script error: ${e.message}`))
    p.on('console', (m) => m.type() === 'error' && say(pg, `[${tag}] console: ${m.text().slice(0, 160)}`))
    p.on('response', (r) => { if (r.status() >= 400) say(pg, `[${tag}] ${r.status()} ${r.url().replace(BASE, '')}`) })
  }
  p.on('request', (r) => { if (!r.url().startsWith(BASE) && /^https?:/.test(r.url())) ext.add(new URL(r.url()).host) })
  p.on('response', async (r) => { try { bytes += (await r.body()).length } catch {} })
  await p.goto(BASE + pg, { waitUntil: 'networkidle' })
  // Lazy pictures and scroll reveals only appear once the page has been scrolled.
  await p.evaluate(async () => { for (let y = 0; y < document.documentElement.scrollHeight; y += 500) { scrollTo(0, y); await new Promise((r) => setTimeout(r, 40)) } scrollTo(0, 0); await document.fonts.ready; await new Promise((r) => setTimeout(r, 350)) })
  return { p, ext, bytes: () => bytes }
}

const one = async (browser, pg) => {
  const src = fs.readFileSync(path.join(DIR, pg), 'utf8')
  const text = src.replace(/<(script|style)[\s\S]*?<\/\1>/g, ' ').replace(/<[^>]+>/g, ' ')
  const ph = text.match(/lorem ipsum|dolor sit amet|your (text|title|content) here|title of your|\bTODO\b|placeholder text/i); if (ph) say(pg, `placeholder text: "${ph[0]}"`)
  if (/href="#"/.test(src)) say(pg, `${src.match(/href="#"/g).length} link(s) with href="#"`)
  if (!/<meta name="description" content="[^"]{50,}/.test(src)) say(pg, 'no proper meta description')
  if (/<meta name="robots"/.test(src)) say(pg, 'ships a robots tag')
  for (const theme of ['light', 'dark']) {
    const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, colorScheme: theme, reducedMotion: 'reduce' })
    const { p, ext, bytes } = await load(ctx, pg, theme)
    if (theme === 'light') {
      if (ext.size) say(pg, `loads from other hosts: ${[...ext].join(', ')}`)
      if (bytes() > 2.6e6) say(pg, `heavy page: ${(bytes() / 1e6).toFixed(1)} MB`)
      // Lazy pictures in closed dialogs, tabs and slides never load by scrolling: ask for them, so that only a wrong file counts.
      await p.evaluate(() => Promise.all([...document.images].filter((i) => !i.naturalWidth).map((i) => new Promise((r) => {
        i.addEventListener('load', r, { once: true }); i.addEventListener('error', r, { once: true }); setTimeout(r, 4000); i.loading = 'eager'
      }))))
      const st = await p.evaluate(() => {
        const o = { img: [], dup: [], anchor: [], h1: document.querySelectorAll('h1').length, noalt: 0, nosize: 0 }
        document.querySelectorAll('img').forEach((i) => { if (!i.naturalWidth) o.img.push(i.getAttribute('src')); if (!i.hasAttribute('alt')) o.noalt++; if (!i.getAttribute('width') || !i.getAttribute('height')) o.nosize++ })
        const s = new Set(); document.querySelectorAll('[id]').forEach((e) => { if (s.has(e.id)) o.dup.push(e.id); s.add(e.id) })
        document.querySelectorAll('a[href^="#"]').forEach((a) => { const h = a.getAttribute('href').slice(1); if (h && h !== 'top' && !document.getElementById(h)) o.anchor.push(h) })
        document.querySelectorAll('[data-bs-target^="#"]').forEach((a) => { if (!document.querySelector(a.dataset.bsTarget)) o.anchor.push(a.dataset.bsTarget) })
        return o
      })
      if (st.img.length) say(pg, `pictures that do not load: ${st.img.join(', ')}`)
      if (st.dup.length) say(pg, `duplicate ids: ${st.dup.join(', ')}`)
      if (st.anchor.length) say(pg, `targets that do not exist: ${[...new Set(st.anchor)].join(', ')}`)
      if (st.h1 !== 1) say(pg, `${st.h1} h1 headings`)
      if (st.noalt) say(pg, `${st.noalt} pictures without alt`)
      if (st.nosize) say(pg, `${st.nosize} pictures without width and height`)
    }
    for (const w of theme === 'light' ? [1440, 1024, 768, 390, 320] : [1440, 390]) {
      await p.setViewportSize({ width: w, height: 900 }); await p.waitForTimeout(150)
      const over = await p.evaluate(() => {
        const W = document.documentElement.clientWidth; scrollTo(9999, 0); const x = Math.round(scrollX); scrollTo(0, 0); if (x < 2) return null
        const el = [...document.querySelectorAll('body *')].filter((e) => { const r = e.getBoundingClientRect(); return r.width && r.right > W + 1 && getComputedStyle(e).position !== 'fixed' && !e.closest('dialog:not([open])') }).slice(0, 3)
        return `by ${x} px: ` + el.map((e) => e.tagName.toLowerCase() + '.' + String(e.className.baseVal ?? e.className).split(' ').slice(0, 2).join('.')).join(' ')
      })
      if (over) say(pg, `scrolls sideways at ${w} px (${over})`)
      if (w === 1440 || w === 390) {
        const r = await new AxeBuilder({ page: p }).withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa']).analyze()
        r.violations.forEach((v) => say(pg, `[axe ${theme} ${w}] ${v.id}: ${v.nodes.length}x ${v.nodes[0].target.join(' ')} ${v.id === 'color-contrast' ? (v.nodes[0].any[0]?.data?.contrastRatio ?? '') : ''}`))
        if (SHOTS) await p.screenshot({ path: path.join(SHOTS, `${pg.replace('.html', '')}-${w}-${theme}.jpg`), fullPage: true, type: 'jpeg', quality: 72 })
      }
    }
    await ctx.close()
  }
}
const b = await chromium.launch(); const queue = [...pages]
await Promise.all([0, 1, 2].map(async () => { while (queue.length) await one(b, queue.shift()) })); await b.close()
if (ALL) for (const [n, e] of [['firefox', firefox], ['webkit', webkit]]) {
  const x = await e.launch(); const ctx = await x.newContext({ viewport: { width: 1440, height: 900 } }); for (const pg of pages) { const { p } = await load(ctx, pg, n); await p.close() } await x.close()
}
server.close()
// Used pictures that are not there show up above; files nobody uses only add weight.
const all = pages.map((x) => fs.readFileSync(path.join(DIR, x), 'utf8')).join('') + ['assets/css/style.css', 'assets/js/main.js'].map((f) => fs.existsSync(path.join(DIR, f)) ? fs.readFileSync(path.join(DIR, f), 'utf8') : '').join('')
if (!ONLY && fs.existsSync(path.join(DIR, 'img'))) { const u = fs.readdirSync(path.join(DIR, 'img')).filter((f) => !all.includes(f)); if (u.length) bad.push(`img/: unused ${u.join(', ')}`) }
console.log(bad.length ? [...new Set(bad)].map((x) => '✗ ' + x).join('\n') : `✓ ${pages.length} page(s) pass`); process.exit(bad.length ? 1 : 0)
