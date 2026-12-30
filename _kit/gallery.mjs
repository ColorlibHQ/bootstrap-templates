#!/usr/bin/env node
/**
 * Builds the picture gallery and the list of templates in README.md.
 *
 *   node _kit/gallery.mjs                 # README only, from the pictures that exist
 *   node _kit/gallery.mjs --shots         # take every screenshot again
 *   node _kit/gallery.mjs --shots tavola  # take only these again
 *   node _kit/gallery.mjs --check         # exit 1 when README.md is out of date
 *
 * Groups and their order are in gallery.json. A template folder that is missing
 * there stops the script, so nothing can be left out by accident.
 */
import { readFileSync, writeFileSync, existsSync, mkdirSync, readdirSync } from 'node:fs'
import { createServer } from 'node:http'
import { extname, join, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const ROOT = resolve(fileURLToPath(new URL('..', import.meta.url)))
const SHOTS = '.github/screenshots'
const COLUMNS = 3
const args = process.argv.slice(2)
const groups = JSON.parse(readFileSync(join(ROOT, '_kit/gallery.json'), 'utf8'))
const slugs = Object.values(groups).flat()

const folders = readdirSync(ROOT).filter((d) => existsSync(join(ROOT, d, 'template.json')))
const problems = [
  ...folders.filter((d) => !slugs.includes(d)).map((d) => `${d} is not in _kit/gallery.json`),
  ...slugs.filter((s) => !folders.includes(s)).map((s) => `${s} is in _kit/gallery.json but has no folder`),
  ...slugs.filter((s, i) => slugs.indexOf(s) !== i).map((s) => `${s} is listed twice`),
]
if (problems.length) { console.error(problems.join('\n')); process.exit(1) }

/* ---------------------------------------------------------- screenshots */

if (args.includes('--shots')) {
  const wanted = args.filter((a) => !a.startsWith('--'))
  const types = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.svg': 'image/svg+xml', '.avif': 'image/avif', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.png': 'image/png', '.woff2': 'font/woff2' }
  const server = createServer((req, res) => {
    const file = join(ROOT, decodeURIComponent(req.url.split('?')[0]))
    if (!file.startsWith(ROOT) || !extname(file) || !existsSync(file)) { res.writeHead(404); return res.end() }
    res.writeHead(200, { 'content-type': types[extname(file)] || 'application/octet-stream' })
    res.end(readFileSync(file))
  }).listen(0)
  const { chromium } = await import('playwright')
  const browser = await chromium.launch()
  mkdirSync(join(ROOT, SHOTS), { recursive: true })
  const queue = [...(wanted.length ? wanted : slugs)]
  const worker = async () => {
    const tool = await browser.newPage()
    for (let slug; (slug = queue.shift());) {
      const page = await browser.newPage({ viewport: { width: 1440, height: 978 }, reducedMotion: 'reduce', colorScheme: 'light' })
      await page.goto(`http://localhost:${server.address().port}/${slug}/index.html`, { waitUntil: 'networkidle' })
      await page.evaluate(() => document.fonts.ready)
      await page.waitForTimeout(900)
      const png = (await page.screenshot()).toString('base64')
      await page.close()
      const webp = await tool.evaluate(async (data) => {
        const img = new Image()
        img.src = `data:image/png;base64,${data}`
        await img.decode()
        const c = Object.assign(document.createElement('canvas'), { width: 800, height: 543 })
        const x = c.getContext('2d')
        x.imageSmoothingQuality = 'high'
        x.drawImage(img, 0, 0, 800, 543)
        return c.toDataURL('image/webp', 0.84).split(',')[1]
      }, png)
      writeFileSync(join(ROOT, SHOTS, `${slug}.webp`), Buffer.from(webp, 'base64'))
    }
  }
  await Promise.all([worker(), worker(), worker(), worker()])
  await browser.close()
  server.close()
}

/* --------------------------------------------------------------- README */

const plain = (s) => s.replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim()
const html = (s) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;')
const firstSentence = (s) => plain(s).match(/^.*?[.!?](?=\s+[A-Z]|$)/)?.[0] ?? plain(s)

const info = Object.fromEntries(slugs.map((slug) => {
  const m = JSON.parse(readFileSync(join(ROOT, slug, 'template.json'), 'utf8'))
  const [name, rest] = plain(m.title).split(' — ')
  const pack = m.kind === 'pack'
  const kind = pack ? rest : rest.replace(/^Free /, '').replace(/^Bootstrap 6 | Bootstrap 6(?= )/, '').replace(/( Website)? Template$/, '')
  // The description names the number of pages ("five-page", "19-page"); count the files when it does not.
  const words = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']
  const said = m.excerpt.match(/\b(\d+|[a-z]+)[ -]page(?= (?:Bootstrap|template|site)\b)/i)?.[1].toLowerCase()
  const pages = Number(said) || Math.max(0, words.indexOf(said)) ||
    readdirSync(join(ROOT, slug)).filter((f) => f.endsWith('.html') && f !== '404.html').length
  const build = readFileSync(join(ROOT, slug, 'assets/vendor/bootstrap6/js/bootstrap.bundle.min.js'), 'utf8').match(/Bootstrap v6\.0\.0-([\w.]+)/)[1]
  return [slug, { build, name: pack ? name.replace('Bootstrap 6 ', '') : name, kind, pack, pages, about: firstSentence(m.excerpt) }]
}))

const demo = (slug) => `https://uicookies.com/demo/#${slug}`
const count = ({ pages }) => `${pages} ${pages === 1 ? 'page' : 'pages'}`

const cell = (slug) => {
  const t = info[slug]
  const picture = `${SHOTS}/${slug}.webp`
  if (!existsSync(join(ROOT, picture))) { console.error(`no picture for ${slug}: run --shots ${slug}`); process.exit(1) }
  const alt = t.pack ? `Bootstrap 6 ${t.name}` : `${t.name}, free Bootstrap 6 ${t.kind} template`
  return `    <td align="center" valign="top" width="33%">
      <a href="${demo(slug)}"><img src="${picture}" alt="${html(alt)}" width="100%"></a><br>
      <strong>${html(t.name)}</strong><br>
      <sub>${html(t.pack ? t.kind : `${t.kind} · ${count(t)}`)}</sub><br>
      <sub><a href="${demo(slug)}">Live demo</a> · <a href="${slug}/">Code</a></sub>
    </td>`
}

const grid = (list) => {
  const rows = []
  for (let i = 0; i < list.length; i += COLUMNS) {
    const cells = list.slice(i, i + COLUMNS).map(cell)
    while (cells.length < COLUMNS) cells.push('    <td width="33%"></td>')
    rows.push(`  <tr>\n${cells.join('\n')}\n  </tr>`)
  }
  return `<table>\n${rows.join('\n')}\n</table>`
}

const anchor = (s) => s.toLowerCase().replace(/[^a-z0-9 -]/g, '').replace(/ /g, '-')
const templates = slugs.filter((s) => !info[s].pack)
const packs = slugs.filter((s) => info[s].pack)
const cap = (s) => s.replace(/\|/g, '\\|')

const gallery = [
  Object.keys(groups).map((g) => `[${g}](#${anchor(g)})`).join(' · '),
  ...Object.entries(groups).map(([g, list]) => `### ${g}\n\n${grid(list)}`),
  `<details>\n<summary><strong>All ${templates.length} templates and ${packs.length} component packs as a list</strong></summary>\n`,
  `| Template | For | Pages | Bootstrap 6 | What it is |\n| --- | --- | --- | --- | --- |\n${[...templates].sort().map((s) => `| [${info[s].name}](${s}/) | ${cap(info[s].kind)} | ${info[s].pages} | ${info[s].build} | ${cap(info[s].about)} |`).join('\n')}`,
  `| Component pack | Bootstrap 6 | What it is |\n| --- | --- | --- |\n${[...packs].sort().map((s) => `| [${info[s].name}](${s}/) | ${info[s].build} | ${cap(info[s].about)} |`).join('\n')}`,
  '</details>',
].join('\n\n')

const file = join(ROOT, 'README.md')
const before = readFileSync(file, 'utf8')
const after = before
  .replace(/(<!-- GALLERY:START[^>]*-->)[\s\S]*?(<!-- GALLERY:END -->)/, (_, a, b) => `${a}\n\n${gallery}\n\n${b}`)
  .replace(/\d+ full site templates and \d+ component packs/, `${templates.length} full site templates and ${packs.length} component packs`)
if (args.includes('--check')) {
  if (after !== before) { console.error('README.md is out of date: run node _kit/gallery.mjs'); process.exit(1) }
  console.log('README.md is up to date')
} else {
  writeFileSync(file, after)
  console.log(`${templates.length} templates, ${packs.length} packs`)
}
