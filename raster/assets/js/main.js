/*!
 * Raster — graphic design studio, Bootstrap 6 template
 */

import { Dialog, Drawer } from 'bootstrap'
import { initBase, onReady } from './base.js'
import { OFFICES, POSTAGE, POSTAGE_FREE, PRODUCTS, PROJECTS, SIZES, TILES } from './data.js'

const $ = (sel, root = document) => root.querySelector(sel)
const $$ = (sel, root = document) => [...root.querySelectorAll(sel)]

const el = (tag, props = {}, ...children) => {
  const node = Object.assign(document.createElement(tag), props)
  node.append(...children)
  return node
}

/* ---------------------------------------------------------------- work
   Everything the visitor picks is kept in the address, so a view can be sent
   to somebody else and the back button undoes one choice at a time:
   portfolio.html?view=index&discipline=books&year=2024&work=low-water */
const initWork = () => {
  const work = $('[data-work]')
  const dialogEl = $('#workDialog')
  if (!work || !dialogEl) return

  const items = $$('.work-item', work)
  const preview = $('[data-work-preview]', work)
  const bySlug = new Map(PROJECTS.map((p) => [p.slug, p]))
  const defaults = { view: 'grid', discipline: 'all', year: 'all', work: '' }
  const allowed = {
    view: ['grid', 'index'],
    discipline: ['all', ...new Set(PROJECTS.map((p) => p.id))],
    year: ['all', ...new Set(PROJECTS.map((p) => String(p.year)))],
    work: ['', ...bySlug.keys()]
  }

  const read = () => {
    const query = new URLSearchParams(location.search)
    return Object.fromEntries(Object.entries(defaults).map(([key, value]) => {
      const given = query.get(key)
      return [key, allowed[key].includes(given) ? given : value]
    }))
  }

  const write = (change, how = 'pushState', mark = null) => {
    const state = { ...read(), ...change }
    const query = new URLSearchParams()
    Object.entries(state).forEach(([key, value]) => { if (value !== defaults[key]) query.set(key, value) })
    const search = query.toString()
    history[how](mark, '', location.pathname + (search ? `?${search}` : ''))
    render()
  }

  const showPreview = (slug) => {
    const p = bySlug.get(slug)
    if (!p || !preview) return
    const img = $('img', preview)
    if (img.getAttribute('src') !== p.src) {
      Object.assign(img, { src: p.src, width: p.w, height: p.h })
    }
    $('.cap', preview).textContent = `${p.kind}, ${p.size}`
    items.forEach((item) => item.classList.toggle('is-shown', item.dataset.slug === slug))
  }

  const fillDialog = (p) => {
    const art = el('img', { src: p.src, width: p.w, height: p.h, alt: p.alt })
    $('[data-dialog-art]').replaceChildren(art)
    $('[data-dialog-title]').textContent = p.name
    $('[data-dialog-text]').textContent = p.text
    $('[data-dialog-ask]').href = `contact.html?discipline=${p.id}#write`
    const facts = [['Client', p.client], ['Piece', p.kind], ['Size', p.size], ['Discipline', p.discipline], ['Year', p.year], ['Office', p.place]]
    $('[data-dialog-facts]').replaceChildren(...facts.map(([k, v]) =>
      el('div', {}, el('dt', { textContent: k }), el('dd', { textContent: String(v) }))))
  }

  const matches = (p, s) => (s.discipline === 'all' || p.id === s.discipline) && (s.year === 'all' || String(p.year) === s.year)

  const render = () => {
    const state = read()
    work.dataset.view = state.view

    ;['view', 'discipline', 'year'].forEach((key) => {
      $$(`[data-set-${key}]`).forEach((btn) => {
        btn.setAttribute('aria-pressed', String(btn.getAttribute(`data-set-${key}`) === state[key]))
      })
    })

    const visible = PROJECTS.filter((p) => matches(p, state)).map((p) => p.slug)
    items.forEach((item) => { item.hidden = !visible.includes(item.dataset.slug) })
    $('[data-work-yours]').hidden = visible.length !== PROJECTS.length
    $('[data-work-none]').hidden = visible.length > 0
    work.hidden = visible.length === 0
    $('[data-work-number]').textContent = String(visible.length)
    $('[data-work-status]').textContent = `${visible.length} ${visible.length === 1 ? 'project' : 'projects'} shown`
    if (visible.length) showPreview(visible[0])

    const dialog = Dialog.getOrCreateInstance(dialogEl)
    if (state.work) {
      fillDialog(bySlug.get(state.work))
      dialogEl.scrollTop = 0
      if (!dialogEl.open) dialog.show()
    } else if (dialogEl.open) {
      dialog.hide()
    }
  }

  ;['view', 'discipline', 'year'].forEach((key) => {
    $$(`[data-set-${key}]`).forEach((btn) => btn.addEventListener('click', () => {
      const value = btn.getAttribute(`data-set-${key}`)
      if (read()[key] !== value) write({ [key]: value })
    }))
  })

  $('[data-work-clear]').addEventListener('click', () => {
    write({ discipline: 'all', year: 'all' })
    $('[data-set-discipline="all"]').focus()
  })

  items.forEach((item) => {
    const link = $('.work-link', item)
    const { slug } = item.dataset
    link.addEventListener('mouseenter', () => showPreview(slug))
    link.addEventListener('focus', () => showPreview(slug))
    link.addEventListener('click', (e) => {
      const p = bySlug.get(slug)
      if (p.page || e.metaKey || e.ctrlKey || e.shiftKey) return
      e.preventDefault()
      write({ work: slug }, 'pushState', { opened: true })
    })
  })

  $$('[data-dialog-step]').forEach((btn) => btn.addEventListener('click', () => {
    const state = read()
    const list = PROJECTS.filter((p) => matches(p, state) && !p.page)
    const all = list.some((p) => p.slug === state.work) && list.length > 1 ? list : PROJECTS.filter((p) => !p.page)
    const at = all.findIndex((p) => p.slug === state.work)
    write({ work: all[(at + Number(btn.dataset.dialogStep) + all.length) % all.length].slug }, 'replaceState', history.state)
  }))

  // Closed with the button, Escape or a click beside it: take the project out of the address again.
  dialogEl.addEventListener('hidden.bs.dialog', () => {
    if (!read().work) return
    if (history.state?.opened) history.back()
    else write({ work: '' }, 'replaceState')
  })

  window.addEventListener('popstate', render)
  render()
}

/* -------------------------------------------------------------- basket
   Only id, format and number are stored. Names and prices always come from
   data.js, so a stored basket never shows an old price. */
const BASKET_KEY = 'format-basket'

const loadBasket = () => {
  try {
    const list = JSON.parse(localStorage.getItem(BASKET_KEY) ?? '[]')
    return Array.isArray(list)
      ? list.filter((l) => Object.hasOwn(PRODUCTS, l?.id) && Object.hasOwn(PRODUCTS[l.id].prices, l.format) && Number.isInteger(l.qty) && l.qty > 0 && l.qty <= 20)
      : []
  } catch { return [] }
}

const saveBasket = (list) => {
  try { localStorage.setItem(BASKET_KEY, JSON.stringify(list)) } catch { /* lasts for this page only */ }
}

const initBasket = () => {
  const drawer = $('#basket')
  if (!drawer) return

  let list = loadBasket()
  const live = $('[data-basket-live]')

  const render = () => {
    const count = list.reduce((sum, l) => sum + l.qty, 0)
    const goods = list.reduce((sum, l) => sum + l.qty * PRODUCTS[l.id].prices[l.format], 0)
    const postage = goods >= POSTAGE_FREE ? 0 : POSTAGE

    $$('[data-basket-count]').forEach((n) => { n.textContent = String(count) })
    $('[data-basket-empty]').hidden = count > 0
    $('[data-basket-foot]').hidden = count === 0
    $('[data-basket-goods]').textContent = `£${goods}`
    $('[data-basket-postage]').textContent = postage ? `£${postage}` : 'Free'
    $('[data-basket-total]').textContent = `£${goods + postage}`
    $('[data-basket-hint]').textContent = postage ? `£${POSTAGE_FREE - goods} more and we pay the postage.` : 'We pay the postage on this order.'
    $('[data-basket-note]').textContent = ''

    $('[data-basket-lines]').replaceChildren(...list.map((line) => {
      const p = PRODUCTS[line.id]
      const name = `${p.name}, ${line.format}`
      const button = (text, label, act) => el('button', { type: 'button', textContent: text, ariaLabel: `${label} ${name}`, onclick: () => change(line, act, label) })
      const remove = button('Remove', 'Remove', -line.qty)
      remove.className = 'btn-plain basket-remove'
      const more = button('+', 'One more', 1)
      more.disabled = line.qty >= 20
      return el('li', { className: 'basket-line' },
        el('img', { src: p.src, alt: '', width: 64, height: 90 }),
        el('p', {}, el('b', { textContent: p.name }), el('br'), line.format),
        el('p', { className: 'basket-sum', textContent: `£${line.qty * p.prices[line.format]}` }),
        el('div', { className: 'basket-qty' }, button('−', 'One less', -1), el('output', { textContent: String(line.qty) }), more),
        remove)
    }))
  }

  const change = (line, by, label) => {
    const at = list.indexOf(line)
    line.qty += by
    const gone = line.qty <= 0
    if (gone) list = list.filter((l) => l !== line)
    saveBasket(list)
    render()
    live.textContent = gone ? `${PRODUCTS[line.id].name} removed` : `${PRODUCTS[line.id].name}, ${line.qty} in the basket`
    // The list was drawn again: put the focus back where it was.
    const row = $$('.basket-line', drawer)[Math.min(at, list.length - 1)]
    const same = !gone && $$('button', row).find((b) => b.ariaLabel.startsWith(label) && !b.disabled)
    ;(same || (row && $('button', row)) || $('[data-bs-dismiss]', drawer)).focus()
  }

  $$('[data-product]').forEach((card) => {
    const product = PRODUCTS[card.dataset.product]
    if (!product) return

    card.addEventListener('change', (e) => {
      if (e.target.type !== 'radio') return
      setFormat(card, product, e.target.value)
    })

    // A browser may restore an earlier choice after a reload.
    const checked = $('input:checked', card)
    if (checked) setFormat(card, product, checked.value)

    $('[data-add]', card)?.addEventListener('click', () => {
      const { product: id, format } = card.dataset
      const line = list.find((l) => l.id === id && l.format === format)
      if (line) line.qty = Math.min(20, line.qty + 1)
      else list.push({ id, format, qty: 1 })
      saveBasket(list)
      render()
      live.textContent = `${product.name}, ${format}, added to the basket`
      Drawer.getOrCreateInstance(drawer).show()
    })
  })

  $('[data-basket-checkout]').addEventListener('click', () => {
    $('[data-basket-note]').textContent = 'Demo: no order was placed and nothing was charged. Connect this button to your shop system.'
  })

  // Keep two open tabs in step.
  window.addEventListener('storage', (e) => {
    if (e.key !== BASKET_KEY) return
    list = loadBasket()
    render()
  })

  render()
}

const setFormat = (card, product, format) => {
  card.dataset.format = format
  $('[data-price]', card).textContent = `£${product.prices[format]}`
  $('[data-size]', card).textContent = SIZES[format]
}

/* --------------------------------------------------------------- hours */
const DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
const minutes = (hhmm) => { const [h, m] = hhmm.split(':').map(Number); return h * 60 + m }
const clock = (min) => { const m = ((min % 1440) + 1440) % 1440; return `${String(Math.floor(m / 60)).padStart(2, '0')}:${String(m % 60).padStart(2, '0')}` }

const localTime = (tz, now) => {
  const parts = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: tz, weekday: 'long', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' })
    .formatToParts(now).map((p) => [p.type, p.value]))
  return { day: DAYS.indexOf(parts.weekday), min: minutes(`${parts.hour}:${parts.minute}`) }
}

const officeStatus = (office, now) => {
  const { day, min } = localTime(office.tz, now)
  const workday = (d) => d >= 1 && d <= 5
  const opens = minutes(office.open)
  const open = workday(day) && min >= opens && min < minutes(office.close)
  let text = `Open now, until ${office.close}`
  if (!open) {
    let ahead = workday(day) && min < opens ? 0 : 1
    while (!workday((day + ahead) % 7)) ahead += 1
    const when = ahead === 0 ? 'today' : ahead === 1 ? 'tomorrow' : `on ${DAYS[(day + ahead) % 7]}`
    text = `Closed, opens ${when} at ${office.open}`
  }
  return { day, min, open, text }
}

const initOffices = () => {
  const boxes = $$('[data-office]')
  if (!boxes.length) return
  const byId = Object.fromEntries(OFFICES.map((o) => [o.id, o]))

  const drawHours = (now) => {
    const box = $('[data-hours]')
    if (!box) return
    const [home, away] = OFFICES
    const here = localTime(home.tz, now)
    const there = localTime(away.tz, now)
    // Difference in minutes, right also in the weeks when only one city has changed its clocks.
    let shift = here.min - there.min
    if (shift > 720) shift -= 1440
    if (shift < -720) shift += 1440
    if (here.day !== there.day && shift < 0) shift += 1440

    const a = minutes(away.open) + shift
    const b = minutes(away.close) + shift
    const bar = $(`[data-bar="${away.id}"]`, box)
    bar.style.setProperty('--a', a / 60)
    bar.style.setProperty('--b', b / 60)

    const mark = $('[data-now]', box)
    mark.style.setProperty('--now', here.min / 60)
    mark.hidden = false

    const from = Math.max(a, minutes(home.open))
    const to = Math.min(b, minutes(home.close))
    $('[data-overlap]', box).textContent = to > from
      ? `Both offices are open from ${clock(from)} to ${clock(to)} in London, which is ${clock(from - shift)} to ${clock(to - shift)} in New York.`
      : 'The two offices are never open at the same time.'
  }

  const tick = () => {
    const now = new Date()
    boxes.forEach((box) => {
      const office = byId[box.dataset.office]
      if (!office) return
      const s = officeStatus(office, now)
      box.classList.toggle('is-open', s.open)
      $('[data-time]', box).textContent = clock(s.min)
      const status = $('[data-status]', box)
      if (status.textContent !== s.text) status.textContent = s.text
    })
    drawHours(now)
  }

  const next = () => { tick(); window.setTimeout(next, 60000 - (Date.now() % 60000) + 50) }
  next()
  document.addEventListener('visibilitychange', () => { if (!document.hidden) tick() })
}

/* A link such as contact.html?discipline=books picks the right line in the form. */
const initContactForm = () => {
  const select = $('#cWhat')
  const wanted = new URLSearchParams(location.search).get('discipline')
  if (!select || !wanted) return
  if ([...select.options].some((o) => o.value === wanted)) select.value = wanted
}

/* -------------------------------------------------------- tile alphabet */
const initTileSetter = () => {
  const box = $('[data-setter]')
  if (!box) return
  const input = $('#setterInput', box)
  const facts = $('[data-setter-facts]', box)
  const out = $('[data-setter-out]', box)
  const NS = 'http://www.w3.org/2000/svg'

  const draw = () => {
    let x = 0
    let count = 0
    let path = ''
    let missing = ''
    for (const ch of input.value.toUpperCase()) {
      const rows = TILES[ch]
      if (!rows) { missing += ch; continue }
      rows.forEach((row, y) => [...row].forEach((v, i) => {
        if (v !== '#') return
        count += 1
        path += `M${x + i + 0.03} ${y + 1.03}h.94v.94h-.94z`
      }))
      x += rows[0].length + 1
    }
    const width = Math.max(0, x - 1)
    // Short words are not blown up: the wall is at least forty tiles wide.
    const cols = Math.max(40, width + 1)
    let grid = ''
    for (let i = 0; i <= cols; i += 1) grid += `M${i} 0v9`
    for (let i = 1; i < 9; i += 1) grid += `M0 ${i}h${cols}`

    const svg = document.createElementNS(NS, 'svg')
    svg.setAttribute('viewBox', `0 0 ${cols} 9`)
    svg.setAttribute('class', 'tiles')
    svg.setAttribute('aria-hidden', 'true')
    ;[['tile-grid', grid], ['', path]].forEach(([cls, d]) => {
      const p = document.createElementNS(NS, 'path')
      if (cls) p.setAttribute('class', cls)
      else p.setAttribute('fill', 'currentColor')
      p.setAttribute('d', d)
      svg.append(p)
    })
    out.replaceChildren(svg)

    const said = count ? `${(width * 0.05).toFixed(2)} m wide and 0.35 m high, made of ${count} tiles.` : 'Type a word to see it in tiles.'
    facts.textContent = missing ? `${said} Not in the set: ${[...new Set(missing)].join(' ')}` : said
  }

  $('[data-setter-form]', box).addEventListener('submit', (e) => e.preventDefault())
  input.addEventListener('input', draw)
  draw()
}

onReady(() => {
  initBase()
  initWork()
  initBasket()
  initOffices()
  initContactForm()
  initTileSetter()
})
