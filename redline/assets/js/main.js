/*!
 * Redline: behaviour of the template. Bootstrap brings drawer, dialog, accordion.
 *
 * initWipes(root)   before and after sliders
 * initSpeedCheck()  load time from page size and connection
 * initBuilder()     package, price and weeks, kept in the address
 * initContact()     summary of the package, honest "done" text
 * initReader()      cases and articles in a dialog, with their own address
 * initStrikes(root) red lines through the old texts
 */

import { Dialog, Range } from 'bootstrap'
import { initBase, onReady } from './base.js'

const $ = (sel, root = document) => root.querySelector(sel)
const $$ = (sel, root = document) => [...root.querySelectorAll(sel)]
const calm = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches
const clamp = (n, min, max) => Math.min(max, Math.max(min, n))

/* Bootstrap paints the filled part of a range; tell it when a script moved one. */
const repaint = (input) => Range.getOrCreateInstance(input.closest('.form-range')).update()

/* ---------------------------------------------------------------
   Your prices and numbers
   Some of them also stand as text in the pages. README.md lists where.
   --------------------------------------------------------------- */

/* Dollars. The upper price is the sum times "spread". */
const PRICES = {
  base: 2200, // design, build and move
  page: 180, // each page
  shop: 2600,
  language: 250, // each language after the first ...
  languagePage: 60, // ... and for each page in it
  texts: { own: 0, edit: 45, write: 120 }, // each page
  care: { none: 0, basic: 45, full: 120 }, // a month
  spread: 1.15,
}

/* Weeks of work, rounded up. The page shows this number and one more. */
const weeksFor = (p) => 3 + p.pages / 6 + (p.shop === 'yes' ? 2 : 0) + (p.lang - 1) / 2 + (p.texts === 'write' ? p.pages / 10 : 0)

/* Connections of the load-time check: megabits a second, and the delay of one round trip in seconds. */
const NETS = {
  weak: { mbps: 1.6, delay: .3 },
  '4g': { mbps: 9, delay: .17 },
  cafe: { mbps: 20, delay: .06 },
  home: { mbps: 100, delay: .02 },
}

/* Size of a page after your work, in megabytes. */
const LIGHT_PAGE = .5

/* ---------------------------------------------------------------
   Before and after
   The range input holds the value and speaks it. A pointer moves it from
   anywhere on the picture; a finger that scrolls up or down does not.
   --------------------------------------------------------------- */

const initWipes = (root = document) => {
  const seen = new IntersectionObserver((entries) => entries.forEach((e) => {
    if (!e.isIntersecting) return
    seen.unobserve(e.target)
    if (!e.target.dataset.touched) e.target.setAttribute('data-line-in', '')
  }), { threshold: .35 })

  $$('[data-wipe]', root).forEach((box) => {
    const range = $('.wipe-range', box)
    if (!range) return

    const show = () => {
      box.dataset.touched = '1'
      box.removeAttribute('data-intro')
      box.removeAttribute('data-line-in')
      const v = Number(range.value)
      box.style.setProperty('--x', `${v}%`)
      const side = v === 0 ? ', only the old site shows' : v === 100 ? ', only the new site shows' : ''
      range.setAttribute('aria-valuetext', `${v} percent swept${side}`)
    }

    const toPointer = (e) => {
      const r = box.getBoundingClientRect()
      range.value = Math.round(clamp((e.clientX - r.left) / r.width, 0, 1) * 100)
      show()
    }

    range.addEventListener('input', show)
    range.addEventListener('keydown', (e) => {
      const step = { ArrowLeft: -5, ArrowDown: -5, ArrowRight: 5, ArrowUp: 5 }[e.key]
      if (!step) return
      e.preventDefault()
      range.value = Number(range.value) + step
      show()
    })

    // The range itself takes no pointer: browsers would move it when a finger only scrolls.
    const area = range.parentElement
    let start = null
    area.addEventListener('pointerdown', (e) => {
      if (e.button || !e.isPrimary) return
      e.preventDefault()
      range.focus({ preventScroll: true, focusVisible: false })
      start = { x: e.clientX, id: e.pointerId, moving: e.pointerType === 'mouse' }
      area.setPointerCapture(e.pointerId)
      if (start.moving) toPointer(e)
    })
    area.addEventListener('pointermove', (e) => {
      if (!start || e.pointerId !== start.id) return
      if (!start.moving && Math.abs(e.clientX - start.x) < 6) return
      start.moving = true
      toPointer(e)
    })
    area.addEventListener('pointerup', (e) => {
      if (start?.id === e.pointerId) toPointer(e)
      start = null
    })
    area.addEventListener('pointercancel', () => { start = null })

    if (!box.hasAttribute('data-intro') && !calm()) seen.observe(box)
  })
}

/* The slider on the first screen only lies over the window, not over the links. */
const initHeroBand = () => {
  const hero = $('.hero')
  const band = $('.hero-band')
  const win = $('.hero-win')
  if (!hero || !band || !win) return
  const place = () => {
    band.style.top = `${win.offsetTop}px`
    band.style.height = `${win.offsetHeight}px`
    // On phones a row of text covers the foot of the line: lift the handle and the sizes above it.
    const below = hero.offsetHeight - win.offsetTop - win.offsetHeight
    hero.style.setProperty('--lift', `${Math.max(0, below)}px`)
    hero.style.setProperty('--win', `${win.offsetHeight}px`)
    hero.classList.toggle('is-lifted', below > 1)
  }
  const watch = new ResizeObserver(place)
  watch.observe(win)
  watch.observe(hero)
  document.fonts?.ready.then(place)
  place()
}

/* ---------------------------------------------------------------
   Page-weight check
   seconds = 4 round trips + megabytes x 8 / megabits per second
   --------------------------------------------------------------- */

const initSpeedCheck = () => {
  const form = $('#speedForm')
  if (!form) return

  const num = $('#mb')
  const range = $('#mbRange')
  const err = $('#mbErr')
  const btn = $('#raceBtn')
  const say = $('#speedSay')
  const out = { now: $('#secNow'), new: $('#secNew') }
  const bar = { now: $('#barNow'), new: $('#barNew') }
  const short = (n) => String(Math.round(n * 100) / 100)
  const secs = (t) => (t >= 100 ? `${Math.round(t)} s` : `${t.toFixed(1)} s`)
  let now = 0
  let after = 0
  let frame = 0

  const stop = () => {
    cancelAnimationFrame(frame)
    frame = 0
    btn.textContent = 'Feel the wait'
    Object.values(bar).forEach((b) => { b.style.transform = '' ; b.style.transition = '' })
  }

  const verdict = () => {
    if (now - after < .05) return 'Your page is already as light as ours. You do not need us for the speed.'
    return `That is ${secs(now - after).replace(' s', '')} seconds less on every first visit.`
  }

  const show = () => {
    stop()
    const mb = num.valueAsNumber
    if (!(mb >= .1 && mb <= 100)) {
      err.textContent = 'Enter a size between 0.1 and 100 MB.'
      num.setAttribute('aria-invalid', 'true')
      return
    }
    err.textContent = ''
    num.removeAttribute('aria-invalid')

    const { mbps, delay } = NETS[form.elements.net.value]
    const time = (size) => 4 * delay + size * 8 / mbps
    const light = Math.min(mb, LIGHT_PAGE)
    now = time(mb)
    after = time(light)

    out.now.textContent = secs(now)
    out.new.textContent = secs(after)
    bar.now.style.width = '100%'
    bar.new.style.width = `${Math.max(after / now * 100, .5)}%`
    $('#mbNew').textContent = `${Math.round(light * 1000)} KB`
    $('#formula').textContent = `4 × ${short(delay)} s + ${short(mb)} MB × 8 ÷ ${short(mbps)} Mbps = ${secs(now)}`
    say.textContent = verdict()
  }

  /* Both bars fill in real time, so the difference can be felt. */
  const race = () => {
    if (frame) { show(); return }
    btn.textContent = 'Stop'
    say.textContent = 'Loading both pages now, in real time.'
    const t0 = performance.now()
    let newDone = false
    Object.values(bar).forEach((b) => { b.style.transition = 'none' })
    const tick = (t) => {
      const real = Math.max(0, (t - t0) / 1000)
      const at = calm() ? Math.floor(real) : real
      for (const [k, total] of [['now', now], ['new', after]]) {
        const s = real >= total ? total : Math.min(at, total)
        bar[k].style.transform = `scaleX(${s / total})`
        out[k].textContent = secs(s)
      }
      if (!newDone && real >= after && after < now) {
        newDone = true
        say.textContent = 'The light page is there. The other one is still loading.'
      }
      if (real >= now) { show(); return }
      frame = requestAnimationFrame(tick)
    }
    frame = requestAnimationFrame(tick)
  }

  num.addEventListener('input', () => {
    if (num.valueAsNumber) range.value = clamp(num.valueAsNumber, .1, 20)
    repaint(range)
    show()
  })
  range.addEventListener('input', () => { num.value = range.value; show() })
  $$('[name=net]', form).forEach((r) => r.addEventListener('change', show))
  form.addEventListener('submit', (e) => e.preventDefault())
  btn.addEventListener('click', () => (err.textContent ? num.focus() : race()))
  show()
}

/* ---------------------------------------------------------------
   Package builder
   --------------------------------------------------------------- */

const LANG = ['', 'one language', 'two languages', 'three languages', 'four languages']
const TEXTS = { own: 'you write the texts', edit: 'we edit your texts', write: 'we write the texts' }
const CARE = { none: 'no care plan', basic: 'basic care', full: 'full care' }
const KEYS = ['pages', 'shop', 'lang', 'texts', 'care']
const usd = (n) => `$${n.toLocaleString('en-US')}`

const priceOf = (p) => {
  const c = PRICES
  const lines = [['Design, build and move', c.base], [`${p.pages} ${p.pages === 1 ? 'page' : 'pages'}`, c.page * p.pages]]
  if (p.shop === 'yes') lines.push(['Shop', c.shop])
  if (p.lang > 1) lines.push([`${p.lang - 1} more ${p.lang === 2 ? 'language' : 'languages'}`, (p.lang - 1) * (c.language + c.languagePage * p.pages)])
  if (c.texts[p.texts]) lines.push([p.texts === 'edit' ? 'Editing your texts' : 'Writing the texts', c.texts[p.texts] * p.pages])

  const total = lines.reduce((sum, l) => sum + l[1], 0)
  const r50 = (n) => Math.round(n / 50) * 50
  const from = Math.ceil(weeksFor(p) - 1e-9)
  return { lines, lo: r50(total), hi: r50(total * c.spread), from, to: from + 1, care: c.care[p.care] }
}

const initBuilder = () => {
  const form = $('#builder')
  if (!form) return

  const f = form.elements
  let chosen = false

  const read = () => ({ pages: Number(f.pages.value), shop: f.shop.value, lang: Number(f.lang.value), texts: f.texts.value, care: f.care.value })

  /* Wrong or missing values in the address are ignored, one by one. */
  const fromAddress = () => {
    const q = new URLSearchParams(location.search)
    if (!KEYS.some((k) => q.has(k))) return false
    const pages = Number.parseInt(q.get('pages'), 10)
    if (pages) f.pages.value = clamp(pages, 1, 40)
    KEYS.slice(1).forEach((k) => {
      const hit = [...f[k]].find((r) => r.value === q.get(k))
      if (hit) hit.checked = true
    })
    return true
  }

  const sheets = (p) => {
    const box = $('#sheets')
    const make = (cls) => Object.assign(document.createElement('i'), { className: cls })
    const all = Array.from({ length: p.pages }, () => make(''))
    if (p.shop === 'yes') all.push(...Array.from({ length: 4 }, () => make('is-shop')))
    if (p.lang > 1) all.push(...Array.from({ length: p.lang - 1 }, () => make('is-extra')))
    box.replaceChildren(...all)
  }

  const carry = (p, r) => {
    const care = r.care ? `, then ${usd(r.care)} a month` : ''
    const text = `${p.pages} ${p.pages === 1 ? 'page' : 'pages'}, ${p.shop === 'yes' ? 'with a shop' : 'no shop'}, ${LANG[p.lang]}, ${TEXTS[p.texts]}, ${CARE[p.care]}. ${usd(r.lo)} to ${usd(r.hi)}${care}. ${r.from} to ${r.to} weeks.`
    const out = $('#carriedText')
    if (!out) return
    out.textContent = text
    $('#cPlan').value = text
    $('#carriedActs').hidden = false
  }

  const show = () => {
    const p = read()
    const r = priceOf(p)
    $('#bPagesOut').textContent = p.pages
    $('#sumLo').textContent = usd(r.lo)
    $('#sumHi').textContent = usd(r.hi)
    $('#sumWeeks').textContent = `${r.from} to ${r.to} weeks`
    $('#sumCare').textContent = r.care ? `, then ${usd(r.care)} a month` : ''
    $('#sumLines').replaceChildren(...r.lines.map(([name, sum]) => {
      const tr = document.createElement('tr')
      const th = Object.assign(document.createElement('th'), { scope: 'row', textContent: name })
      tr.append(th, Object.assign(document.createElement('td'), { textContent: usd(sum) }))
      return tr
    }))
    sheets(p)
    if (chosen) carry(p, r)
  }

  const address = () => {
    const q = new URLSearchParams(location.search)
    Object.entries(read()).forEach(([k, v]) => q.set(k, v))
    return `${location.pathname}?${q}`
  }

  const choose = () => {
    chosen = true
    show()
    history.replaceState(history.state, '', address() + location.hash)
  }

  form.addEventListener('input', () => { chosen = true; show() })
  form.addEventListener('change', choose)
  form.addEventListener('submit', (e) => e.preventDefault())
  $('#usePlan').addEventListener('click', choose)

  $('#copyPlan').addEventListener('click', async (e) => {
    choose()
    const btn = e.currentTarget
    const link = `${location.origin}${address()}#price`
    try {
      await navigator.clipboard.writeText(link)
      btn.textContent = 'Link copied'
    } catch {
      btn.textContent = 'Copy it from the address bar'
    }
    setTimeout(() => { btn.textContent = 'Copy a link to it' }, 2500)
  })

  $('#dropPlan').addEventListener('click', () => {
    chosen = false
    $('#cPlan').value = ''
    $('#carriedText').textContent = 'No package. We will suggest one when we have seen your site.'
    $('#carriedActs').hidden = true
    history.replaceState(history.state, '', location.pathname + location.hash)
    $('#cSite').focus()
  })

  const sync = () => { if (fromAddress()) chosen = true; repaint(f.pages); show() }
  document.addEventListener('redline:address', sync)
  sync()
}

/* ---------------------------------------------------------------
   Contact form
   To connect a server: send new FormData(form) to your address here and show
   the text when the server has answered.
   --------------------------------------------------------------- */

const initContact = () => {
  const form = $('#contactForm')
  if (!form) return
  form.addEventListener('submit', () => {
    if (!form.checkValidity()) return
    const done = $('#contactDone')
    const plan = $('#cPlan').value
    done.classList.add('is-done')
    done.textContent = `Demo: nothing was sent. On a live site Marcus would now look at ${$('#cSite').value.trim()}${plan ? ' with your package beside it' : ''}.`
  })
}

/* ---------------------------------------------------------------
   Cases and articles in a dialog
   Each opens as an entry in the browser history: back closes it, forward opens
   it again, a reload or a shared link shows the full page.
   --------------------------------------------------------------- */

const initReader = () => {
  const box = $('#reader')
  const here = location.pathname

  // A full page that was reloaded inside such a history: load what the address says.
  if (!box) {
    window.addEventListener('popstate', () => { if (location.pathname !== here) location.reload() })
    return
  }

  const body = $('#readerBody')
  const dialog = Dialog.getOrCreateInstance(box)
  const title = document.title
  let depth = 0
  let opener = null
  let after = null
  let turn = 0

  const fill = async (href) => {
    const mine = ++turn
    const res = await fetch(href)
    if (!res.ok) throw new Error(String(res.status))
    const doc = new DOMParser().parseFromString(await res.text(), 'text/html')
    const article = $('main > article', doc)
    if (!article) throw new Error('no article')
    if (mine !== turn) return false
    body.replaceChildren(document.importNode(article, true))
    const h1 = $('h1', body)
    h1.id = 'readerTitle'
    box.removeAttribute('aria-label')
    box.setAttribute('aria-labelledby', 'readerTitle')
    document.title = doc.title
    $('#readerAddress').textContent = href
    $('#readerAddress').href = href
    initWipes(body)
    initStrikes(body)
    if (!box.open) await dialog.show()
    body.scrollTop = 0
    return true
  }

  const open = async (href) => {
    try {
      if (!await fill(href)) return
      depth += 1
      history.pushState({ reader: href, depth }, '', href)
    } catch {
      location.href = href
    }
  }

  const close = () => { if (depth) history.go(-depth) }

  document.addEventListener('click', (e) => {
    if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return
    const link = e.target.closest('a')
    if (!link) return

    if (link.matches('a[data-reader]')) {
      e.preventDefault()
      if (!box.open) opener = link
      open(link.getAttribute('href'))
    } else if (box.contains(link) && link.id !== 'readerAddress' && link.getAttribute('href').startsWith('index.html')) {
      // Back to a section of this page, perhaps with a package in the address.
      e.preventDefault()
      after = new URL(link.href)
      close()
    }
  })

  $('#readerAddress').addEventListener('click', (e) => { e.preventDefault(); location.reload() })
  $('#readerClose').addEventListener('click', close)

  // Escape and a click beside the dialog go back too, so the address stays right.
  box.addEventListener('hide.bs.dialog', (e) => {
    if (e.target === box && depth) { e.preventDefault(); close() }
  })

  window.addEventListener('popstate', async (e) => {
    const state = e.state
    if (state?.reader) {
      depth = state.depth
      try { await fill(state.reader) } catch { location.reload() }
      return
    }
    turn += 1
    depth = 0
    document.title = title
    if (box.open) await dialog.hide()
    body.replaceChildren()
    if (after) {
      const { search, hash } = after
      after = null
      const q = search || location.search
      history.replaceState(null, '', here + q + hash)
      if (search) document.dispatchEvent(new Event('redline:address'))
      $(hash)?.scrollIntoView()
    } else {
      opener?.focus({ preventScroll: true })
    }
  })
}

/* ---------------------------------------------------------------
   Client list: phones start with six rows
   --------------------------------------------------------------- */

const initMoreSites = () => {
  const btn = $('#moreSites')
  const table = $('#client')
  if (!btn || !table) return
  const set = (all) => {
    table.classList.toggle('is-short', !all)
    btn.setAttribute('aria-expanded', String(all))
    btn.textContent = all ? 'Show only six' : 'Show all twelve'
  }
  btn.hidden = false
  btn.addEventListener('click', () => set(table.classList.contains('is-short')))
  set(false)
}

/* ---------------------------------------------------------------
   Red lines through the old texts, once they come into view
   --------------------------------------------------------------- */

const initStrikes = (root = document) => {
  const items = $$('.sv-old, .cutlist li, .seven-old', root)
  if (!items.length || calm()) return
  const seen = new IntersectionObserver((entries) => entries.forEach((e) => {
    if (!e.isIntersecting) return
    e.target.classList.add('is-swept')
    seen.unobserve(e.target)
  }), { rootMargin: '0px 0px -18% 0px' })
  items.forEach((el) => { el.classList.add('js-strike'); seen.observe(el) })
}

onReady(() => {
  initBase()
  initHeroBand()
  initWipes()
  initSpeedCheck()
  initMoreSites()
  initBuilder()
  initContact()
  initReader()
  initStrikes()
})
