/*
 * Verso: page script. One function per feature, each does nothing when its
 * markup is missing. initBase() brings the colour mode switch, the contents
 * drawer, the year in the footer and the simple demo form handling.
 */

import { Drawer } from 'bootstrap'
import { initBase, onReady } from './base.js'

const $ = (sel, root = document) => root.querySelector(sel)
const $$ = (sel, root = document) => [...root.querySelectorAll(sel)]

/* svg('path', { d: '...' }) and h('td', { class: 'r' }, 'text') */
const make = (ns) => (tag, attrs = {}, ...kids) => {
  const el = ns ? document.createElementNS(ns, tag) : document.createElement(tag)
  for (const [k, v] of Object.entries(attrs)) if (v != null) el.setAttribute(k, v)
  el.append(...kids.filter((x) => x != null))
  return el
}
const h = make(null)
const svg = make('http://www.w3.org/2000/svg')

const minus = (s) => s.replace('-', '−')
const pct = (x, digits = 1) => `${minus(x.toFixed(digits)).replace(/\.0$/, '')}%`

const dollars = (x) => {
  const n = Math.abs(x)
  const digits = n < 10000 ? 0 : n < 100000 ? 2 : 3
  const step = digits === 0 ? 1 : 100
  return `${x < 0 ? '−' : ''}$${(Math.round(n / step) * step).toLocaleString('en-US')}`
}
const short = (x) => {
  const n = Math.abs(x)
  const s = n >= 1e6 ? `${+(n / 1e6).toFixed(1)}M` : n >= 1000 ? `${+(n / 1000).toFixed(n < 10000 ? 1 : 0)}k` : `${+n.toFixed(0)}`
  return `${x < 0 ? '−' : ''}$${s}`
}

/* ---------------------------------------------------------------
   Charts: a small label that follows the pointer. Every value it
   shows is also in the table under the chart.
   --------------------------------------------------------------- */

const tip = () => {
  let el = $('.tip')
  if (!el) {
    el = h('div', { class: 'tip', 'aria-hidden': 'true', hidden: '' })
    document.body.append(el)
  }
  return el
}

const showTip = (e, value, label) => {
  const el = tip()
  el.replaceChildren(h('b', {}, value), label)
  el.hidden = false
  const r = el.getBoundingClientRect()
  el.style.left = `${Math.max(8, Math.min(innerWidth - r.width - 8, e.clientX - r.width / 2))}px`
  el.style.top = `${Math.max(8, e.clientY - r.height - 16)}px`
}

const initChartTips = () => {
  document.addEventListener('pointermove', (e) => {
    const mark = e.target.closest?.('[data-tip]')
    if (mark) {
      const [value, label] = mark.dataset.tip.split('|')
      showTip(e, value, label)
    } else if (!e.target.closest?.('#priceChart')) {
      const el = $('.tip')
      if (el) el.hidden = true
    }
  })
  addEventListener('scroll', () => { const el = $('.tip'); if (el) el.hidden = true }, { passive: true })
}

/* ---------------------------------------------------------------
   Pricing check

   profit(v) = turnover × ((margin + change) × (1 − v) − margin)
   break-even: v = change ÷ (margin + change)
   --------------------------------------------------------------- */

const readNumber = (text) => {
  const s = String(text).trim().toLowerCase().replace(/[−–]/g, '-').replace(/[$,%\s]/g, '')
  const m = s.match(/^([+-]?(?:\d+\.?\d*|\.\d+))(k|m)?$/)
  return m ? Number(m[1]) * ({ k: 1e3, m: 1e6 }[m[2]] ?? 1) : NaN
}

const LIMITS = {
  turnover: (x) => x >= 1 && x <= 1e9,
  margin: (x) => x >= 1 && x <= 95,
  price: (x) => x >= -30 && x <= 30,
  loss: (x) => x >= -100 && x <= 90
}
const SHORT = { turnover: 't', margin: 'm', price: 'p', loss: 'v' }

const niceStep = (span, count) => {
  const raw = span / count
  const mag = 10 ** Math.floor(Math.log10(raw))
  return [1, 2, 2.5, 5, 10].map((k) => k * mag).find((s) => s >= raw)
}

const priceModel = ({ turnover, margin, price, loss }) => {
  const m = margin / 100
  const p = price / 100
  const at = (v) => turnover * ((m + p) * (1 - v / 100) - m)
  return { before: turnover * m, after: turnover * (m + p) * (1 - loss / 100), gain: at(loss), at, unit: m + p, even: m + p > 1e-9 ? (p / (m + p)) * 100 : null }
}

const drawPrice = (box, input, model) => {
  const W = Math.max(260, Math.round(box.clientWidth))
  const H = Math.round(Math.min(380, Math.max(260, W * 0.58)))
  const { loss, price } = input
  const { at, even } = model

  // The part of the line worth seeing: zero, the expected loss and the break-even point
  const points = [0, loss, ...(even != null && Math.abs(even) <= 100 ? [even] : [])]
  let lo = Math.min(...points)
  let hi = Math.max(...points)
  const pad = Math.max((hi - lo) * 0.35, 4)
  lo = lo < 0 ? Math.max(-100, lo - pad) : 0
  hi = hi > 0 ? Math.min(100, hi + pad) : 0
  if (hi - lo < 10) hi = lo + 10

  const L = 58
  const R = W - 6
  const T = 34
  const B = H - 44
  const ya = Math.max(at(lo), at(hi), 0)
  const yb = Math.min(at(lo), at(hi), 0)
  const step = niceStep(ya - yb || 1, 5)
  const y1 = Math.ceil(ya / step - 1e-9) * step
  const y0 = Math.floor(yb / step + 1e-9) * step
  const x = (v) => L + ((v - lo) / (hi - lo)) * (R - L)
  const y = (v) => B - ((v - y0) / (y1 - y0 || 1)) * (B - T)

  const el = svg('svg', { class: 'chart', viewBox: `0 0 ${W} ${H}`, width: W, height: H, role: 'img', 'aria-label': `Line of the change in profit against the volume lost. ${$('#beText').textContent}` })
  for (let v = y0; v <= y1 + step / 2; v += step) {
    const zero = Math.abs(v) < step / 1000
    el.append(svg('path', { class: zero ? 'base' : 'grid', d: `M${L} ${y(v)}H${R}` }), svg('text', { x: 0, y: y(v) + 4 }, zero ? '$0' : short(v)))
  }
  const xs = niceStep(hi - lo, W < 420 ? 4 : 7)
  for (let v = Math.ceil(lo / xs) * xs; v <= hi + 1e-6; v += xs) {
    el.append(svg('text', { x: x(v), y: B + 20, 'text-anchor': v - lo < xs / 3 ? 'start' : hi - v < xs / 3 ? 'end' : 'middle' }, pct(Math.abs(v))))
  }
  if (lo < 0 && hi > 0) {
    el.append(svg('text', { x: L, y: H - 4 }, 'Volume gained'), svg('text', { x: R, y: H - 4, 'text-anchor': 'end' }, 'Volume lost'))
  } else {
    el.append(svg('text', { x: R, y: H - 4, 'text-anchor': 'end' }, lo < 0 ? 'Volume gained' : 'Volume lost'))
  }

  // Shade the side on which the firm earns more than today
  if (even == null || even > lo) {
    const end = even == null ? null : Math.min(even, hi)
    if (end != null && at(lo) > 0) el.append(svg('path', { class: 'wash-mark', d: `M${x(lo)} ${y(0)}L${x(lo)} ${y(at(lo))}L${x(end)} ${y(at(end))}L${x(end)} ${y(0)}Z` }))
  }
  el.append(svg('path', { class: 's-ctx', d: `M${x(lo)} ${y(at(lo))}L${x(hi)} ${y(at(hi))}` }))

  if (even != null && even >= lo && even <= hi && price !== 0) {
    const right = x(even) > (L + R) / 2
    el.append(
      svg('path', { class: 's-ink', d: `M${x(even)} ${y(0) - 5}V${y(0) + 5}` }),
      svg('text', { class: 'tx-ink', x: x(even) + (right ? -8 : 8), y: y(0) + 20, 'text-anchor': right ? 'end' : 'start' }, `Break-even ${pct(Math.abs(even))}`)
    )
  }
  const px = x(loss)
  const py = y(at(loss))
  const flip = px > W * 0.62
  el.append(
    svg('path', { class: 's-mark', 'stroke-width': 1.5, d: `M${px} ${y(0)}V${py}` }),
    svg('circle', { class: 'f-mark', cx: px, cy: py, r: 7 }),
    svg('text', { class: 'tx-ink', x: px + (flip ? -12 : 12), y: Math.max(14, py - 10), 'text-anchor': flip ? 'end' : 'start' }, `You: ${at(loss) > 0 ? '+' : ''}${short(at(loss))}`)
  )

  // Read any point of the line
  const cross = svg('path', { class: 'grid', d: '' })
  const dot = svg('circle', { class: 'f-ctx', r: 5, visibility: 'hidden' })
  const hit = svg('rect', { class: 'hit', x: L, y: T, width: R - L, height: B - T })
  el.append(cross, dot, hit)
  hit.addEventListener('pointermove', (e) => {
    const r = el.getBoundingClientRect()
    const v = Math.min(hi, Math.max(lo, lo + ((e.clientX - r.left) * (W / r.width) - L) / (R - L) * (hi - lo)))
    cross.setAttribute('d', `M${x(v)} ${T}V${B}`)
    dot.setAttribute('cx', x(v))
    dot.setAttribute('cy', y(at(v)))
    dot.setAttribute('visibility', 'visible')
    showTip(e, `${at(v) > 0 ? '+' : ''}${dollars(at(v))}`, `${pct(Math.abs(v))} of volume ${v < 0 ? 'gained' : 'lost'}`)
  })
  hit.addEventListener('pointerleave', () => {
    cross.setAttribute('d', '')
    dot.setAttribute('visibility', 'hidden')
    tip().hidden = true
  })
  box.replaceChildren(el)

  const ts = niceStep(hi - lo, 7)
  const rows = []
  for (let v = Math.ceil(lo / ts) * ts; v <= hi + 1e-6; v += ts) {
    rows.push(h('tr', {}, h('th', { scope: 'row' }, pct(Math.abs(v)) + (v < -1e-9 ? ' gained' : '')), h('td', { class: 'r' }, dollars(at(v)))))
  }
  $('#priceTable')?.replaceChildren(h('table', { class: 'data' },
    h('caption', {}, `Turnover ${dollars(input.turnover)}, margin ${pct(input.margin)}, price change ${pct(price)}`),
    h('thead', {}, h('tr', {}, h('th', { scope: 'col' }, 'Volume lost'), h('th', { scope: 'col', class: 'r' }, 'Change in gross profit'))),
    h('tbody', {}, ...rows)))
}

const breakEvenSentence = ({ price }, { even, unit }) => {
  if (price === 0) return 'Without a change in price, every sale you lose costs you its margin.'
  if (unit <= 1e-9) return `After a cut of ${pct(Math.abs(price))} nothing is left on a sale. No extra volume makes up for that.`
  if (price > 0) return `At a price rise of ${pct(price)}, you can lose ${pct(even)} of your volume before you are worse off.`
  return `After a price cut of ${pct(Math.abs(price))}, you need ${pct(Math.abs(even))} more volume to earn what you earn today.`
}

const initPricingCheck = () => {
  const form = $('#priceForm')
  if (!form) return

  const fields = Object.fromEntries(Object.keys(LIMITS).map((k) => [k, $(`#${k}`, form)]))
  const slider = (k) => $(`[data-for="${k}"]`, form)
  const example = Object.fromEntries(Object.entries(fields).map(([k, f]) => [k, f.value]))
  let sayTimer
  let last

  const update = (announce = true) => {
    const input = {}
    let ok = true
    for (const [k, f] of Object.entries(fields)) {
      input[k] = readNumber(f.value)
      const good = LIMITS[k](input[k])
      f.setAttribute('aria-invalid', String(!good))
      $(`#${k}-err`).hidden = good
      if (!good) ok = false
      else if (slider(k) && document.activeElement !== slider(k)) slider(k).value = input[k]
    }
    $('#priceOut').style.opacity = ok ? '' : '0.4'
    if (!ok) return

    last = { input, model: priceModel(input) }
    const { gain, before, after, even } = last.model
    $('#gain').textContent = dollars(Math.abs(gain))
    $('#gain').style.setProperty('--len', $('#gain').textContent.length)
    $('#gainLabel').textContent = Math.abs(gain) < 0.5 ? 'Profit does not change' : gain > 0 ? 'Profit goes up by' : 'Profit goes down by'
    $('#beText').textContent = breakEvenSentence(input, last.model)
    const cells = $$('#formula b')
    cells[0].textContent = dollars(before)
    cells[1].textContent = dollars(after)
    cells[2].textContent = even == null ? 'none' : even < 0 ? `${pct(-even)} more needed` : pct(even)
    drawPrice($('#priceChart'), input, last.model)

    // The figures stay in the address, and travel to the contact form
    const q = new URLSearchParams(location.search)
    const changed = Object.entries(fields).some(([k, f]) => readNumber(f.value) !== readNumber(example[k]))
    for (const k of Object.keys(fields)) changed ? q.set(SHORT[k], input[k]) : q.delete(SHORT[k])
    history.replaceState(history.state, '', `${location.pathname}${q.size ? `?${q}` : ''}${location.hash}`)
    const send = new URLSearchParams({ about: 'review', ...Object.fromEntries(Object.keys(fields).map((k) => [SHORT[k], input[k]])) })
    $('#priceSend').href = `contact.html?${send}`

    clearTimeout(sayTimer)
    if (announce) sayTimer = setTimeout(() => { $('#priceSay').textContent = `${$('#gainLabel').textContent} ${Math.abs(gain) < 0.5 ? '' : dollars(Math.abs(gain))}. ${$('#beText').textContent}` }, 700)
  }

  const asked = new URLSearchParams(location.search)
  for (const [k, f] of Object.entries(fields)) {
    const v = readNumber(asked.get(SHORT[k]) ?? '')
    if (LIMITS[k](v)) f.value = k === 'turnover' ? v.toLocaleString('en-US') : minus(String(v))
    f.addEventListener('input', () => update())
    slider(k)?.addEventListener('input', (e) => { f.value = minus(e.target.value); update() })
  }
  fields.turnover.addEventListener('blur', () => {
    const v = readNumber(fields.turnover.value)
    if (LIMITS.turnover(v)) fields.turnover.value = Math.round(v).toLocaleString('en-US')
  })
  form.addEventListener('submit', (e) => e.preventDefault())
  form.addEventListener('reset', () => setTimeout(update))

  let width = 0
  new ResizeObserver(([entry]) => {
    if (!last || Math.abs(entry.contentRect.width - width) < 2) return
    width = entry.contentRect.width
    drawPrice($('#priceChart'), last.input, last.model)
  }).observe($('#priceChart'))
  update(false)
}

/* ---------------------------------------------------------------
   Projects: one filter for three lists, kept in the address
   ?sector=food&topic=pricing (and &sort=people&dir=desc in the table)
   --------------------------------------------------------------- */

const initProjects = () => {
  const bar = $('#filters')
  if (!bar) return

  const items = $$('[data-project]')
  const buttons = $$('[data-filter]', bar)
  const known = (name, value) => buttons.some((b) => b.dataset.filter === name && b.dataset.value === value)
  const state = () => {
    const q = new URLSearchParams(location.search)
    return Object.fromEntries(['sector', 'topic'].map((k) => [k, known(k, q.get(k) ?? '') ? q.get(k) ?? '' : '']))
  }

  const apply = () => {
    const now = state()
    const shown = items.filter((el) => {
      const fits = (!now.sector || el.dataset.sector === now.sector) && (!now.topic || el.dataset.topic === now.topic)
      el.hidden = !fits
      return fits
    })
    if ($('.story')) shown.forEach((el, i) => el.classList.toggle('flip', i % 2 === 1))
    buttons.forEach((b) => b.setAttribute('aria-pressed', String(now[b.dataset.filter] === b.dataset.value)))
    const any = Boolean(now.sector || now.topic)
    $('#count').textContent = any ? `${shown.length} of ${items.length} projects` : `All ${items.length} projects`
    $('#clearFilters').hidden = !any
    $('#empty').hidden = shown.length > 0
    const table = $('#projectTable')
    if (table) table.closest('.tb').hidden = !shown.length
    $$('[data-view]', bar).forEach((a) => {
      const q = new URLSearchParams(Object.entries(now).filter(([, v]) => v))
      a.href = a.getAttribute('href').split('?')[0] + (q.size ? `?${q}` : '')
    })
  }

  const go = (change) => {
    const q = new URLSearchParams(location.search)
    for (const [k, v] of Object.entries(change)) v ? q.set(k, v) : q.delete(k)
    history.pushState(null, '', location.pathname + (q.size ? `?${q}` : ''))
    apply()
  }

  bar.addEventListener('click', (e) => {
    const b = e.target.closest('[data-filter]')
    if (b) go({ [b.dataset.filter]: b.dataset.value })
  })
  $('#clearFilters').addEventListener('click', () => {
    go({ sector: '', topic: '' })
    buttons[0].focus()
  })
  addEventListener('popstate', apply)
  apply()

  // A link to one project wins over a filter that would hide it
  const target = location.hash && document.getElementById(location.hash.slice(1))
  if (target?.hidden) {
    history.replaceState(null, '', location.pathname + location.hash)
    apply()
    target.scrollIntoView()
  }
}

const initSort = () => {
  const table = $('#projectTable')
  if (!table) return

  const body = $('tbody', table)
  const original = $$('tr', body)
  const heads = $$('[data-sort]', table)
  const numeric = ['people', 'finished', 'weeks']

  const apply = () => {
    const q = new URLSearchParams(location.search)
    const key = heads.some((b) => b.dataset.sort === q.get('sort')) ? q.get('sort') : null
    const dir = q.get('dir') === 'desc' ? -1 : 1
    const value = (tr) => numeric.includes(key) ? Number(tr.dataset[key]) : tr.dataset[key]
    const rows = key
      ? [...original].sort((a, b) => dir * (numeric.includes(key) ? value(a) - value(b) : value(a).localeCompare(value(b))))
      : original
    body.append(...rows)
    heads.forEach((b) => {
      const th = b.closest('th')
      b.dataset.sort === key ? th.setAttribute('aria-sort', dir > 0 ? 'ascending' : 'descending') : th.removeAttribute('aria-sort')
    })
  }

  heads.forEach((b) => b.addEventListener('click', () => {
    const q = new URLSearchParams(location.search)
    const same = q.get('sort') === b.dataset.sort
    const first = ['people', 'finished'].includes(b.dataset.sort) ? 'desc' : 'asc'
    const now = q.get('dir') ?? 'asc'
    q.set('sort', b.dataset.sort)
    q.set('dir', same ? (now === 'asc' ? 'desc' : 'asc') : first)
    history.replaceState(null, '', `${location.pathname}?${q}`)
    apply()
  }))
  addEventListener('popstate', apply)
  apply()
}

/* ---------------------------------------------------------------
   Questions: search opens the answers that match and marks the words
   --------------------------------------------------------------- */

const plain = (s) => s.toLowerCase().replace(/[’‘]/g, "'")

const unmark = (root) => $$('mark', root).forEach((m) => { m.replaceWith(m.textContent); })

const markWords = (root, words) => {
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT)
  const nodes = []
  while (walker.nextNode()) nodes.push(walker.currentNode)
  const safe = words.map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/'/g, "['’‘]"))
  const re = new RegExp(`(${safe.join('|')})`, 'gi')
  nodes.forEach((n) => {
    const parts = n.textContent.split(re)
    if (parts.length < 2) return
    n.replaceWith(...parts.map((p, i) => (i % 2 ? h('mark', {}, p) : p)))
  })
}

const initFaq = () => {
  const input = $('#faqSearch')
  if (!input) return

  const items = $$('.faq-item')
  const groups = $$('.faq-group')
  const count = $('#faqCount')
  const rest = count.textContent
  const texts = new Map(items.map((el) => [el, plain(el.textContent)]))

  const search = (openAll = true) => {
    const words = plain(input.value).split(/[\s,]+/).filter((w) => w.length > 1)
    items.forEach((el) => { unmark(el); el.normalize() })
    let hits = 0
    items.forEach((el) => {
      const fits = words.every((w) => texts.get(el).includes(w))
      el.hidden = !fits
      if (fits) hits++
      if (words.length) {
        el.open = fits && openAll
        if (fits) markWords(el, words)
      } else {
        el.open = false
      }
    })
    groups.forEach((g) => { g.hidden = !$$('.faq-item', g).some((el) => !el.hidden) })
    $('#faqEmpty').hidden = hits > 0
    $('#faqClear').hidden = !input.value
    count.textContent = !words.length ? rest : hits === 1 ? '1 answer, opened below' : hits ? `${hits} answers, opened below` : 'No answer contains that'
    const q = new URLSearchParams(location.search)
    words.length ? q.set('q', input.value.trim()) : q.delete('q')
    history.replaceState(null, '', location.pathname + (q.size ? `?${q}` : '') + (words.length ? '' : location.hash))
  }

  input.addEventListener('input', () => search())
  input.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape' || !input.value) return
    e.preventDefault()
    input.value = ''
    search()
  })
  $('#faqForm').addEventListener('submit', (e) => {
    e.preventDefault()
    $('.faq-item:not([hidden]) summary')?.focus()
  })
  $('#faqForm').addEventListener('reset', () => setTimeout(() => { search(); input.focus() }))

  const asked = new URLSearchParams(location.search).get('q')
  if (asked) {
    input.value = asked
    search()
  }
}

/* Links to one answer or one note (#who-tells-customers) open it */
const initOpenTarget = () => {
  const open = () => {
    const el = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)))
    if (el?.tagName !== 'DETAILS') return
    el.open = true
    el.scrollIntoView()
  }
  addEventListener('hashchange', open)
  open()
}

/* ---------------------------------------------------------------
   Forms
   --------------------------------------------------------------- */

/* contact.html?about=review&t=18400000&m=28&p=5&v=4 fills in what is known */
const initContactPrefill = () => {
  const form = $('#contactForm')
  if (!form) return

  const q = new URLSearchParams(location.search)
  const about = $('#about', form)
  if ([...about.options].some((o) => o.value === q.get('about'))) about.value = q.get('about')

  const [t, m, p, v] = ['t', 'm', 'p', 'v'].map((k) => readNumber(q.get(k) ?? ''))
  if ([t, m, p, v].some(Number.isNaN)) return
  const { gain } = priceModel({ turnover: t, margin: m, price: p, loss: v })
  $('#cText', form).value = `From the pricing check:\nTurnover ${dollars(t)}, gross margin ${pct(m)}, price change ${pct(p)}, volume lost ${pct(v)}.\nThat changes our profit by ${dollars(gain)} a year.\n\n`
}

/* To connect a server: send new FormData(form) to your address where the comment
   stands, and show the text once the server has answered. */
const initSendForms = () => {
  $$('form[data-send]').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault()
      if (!form.checkValidity()) {
        $(':invalid:not(fieldset)', form)?.focus()
        return
      }
      // fetch('/your-address', { method: 'POST', body: new FormData(form) })
      const done = $('.sent', form)
      const btn = $('[type="submit"]', form)
      done.hidden = false
      btn.disabled = true
      form.addEventListener('input', () => { done.hidden = true; btn.disabled = false }, { once: true })
    })
  })
}

const initJobLinks = () => {
  const role = $('#role')
  if (!role) return
  $$('[data-role]').forEach((a) => a.addEventListener('click', () => { role.value = a.dataset.role }))
}

/* A link in the contents to a place on the page that is already open: close the
   drawer first, then go there */
const initContentsLinks = () => {
  const drawer = $('#contents')
  if (!drawer) return
  drawer.addEventListener('click', (e) => {
    const a = e.target.closest('a[href]')
    if (!a || a.pathname !== location.pathname || e.metaKey || e.ctrlKey) return
    e.preventDefault()
    drawer.addEventListener('hidden.bs.drawer', () => {
      if (!a.hash) return scrollTo(0, 0)
      if (location.hash === a.hash) document.getElementById(a.hash.slice(1))?.scrollIntoView()
      else location.hash = a.hash
    }, { once: true })
    Drawer.getOrCreateInstance(drawer).hide()
  })
}

/* Buttons on the style page only show how they look */
const initDemoButtons = () => {
  $$('[data-demo]').forEach((b) => b.addEventListener('click', () => {
    const text = b.textContent
    b.textContent = 'Clicked'
    setTimeout(() => { b.textContent = text }, 900)
  }))
}

onReady(() => {
  initBase()
  initChartTips()
  initPricingCheck()
  initProjects()
  initSort()
  initFaq()
  initOpenTarget()
  initContactPrefill()
  initSendForms()
  initContentsLinks()
  initJobLinks()
  initDemoButtons()
})
