/*!
 * Haven Homes — Bootstrap 6 real estate template
 */

import { initBase, onReady } from './base.js'

const bindRange = (id, outId, fmt) => {
  const r = document.getElementById(id)
  const o = document.getElementById(outId)
  if (!r || !o) return
  const sync = () => { o.textContent = fmt(r.value) }
  r.addEventListener('input', sync)
  sync()
}

/* Hearts: a saved home stays saved in this browser. */
const initSaved = () => {
  const KEY = 'havenhomes-saved'
  const name = (heart) => heart.getAttribute('aria-label').replace('Save ', '')

  let saved = []
  try { saved = JSON.parse(localStorage.getItem(KEY)) ?? [] } catch { /* nothing stored */ }

  document.querySelectorAll('.property-fav').forEach((heart) => {
    heart.setAttribute('aria-pressed', String(saved.includes(name(heart))))

    heart.addEventListener('click', () => {
      const on = heart.getAttribute('aria-pressed') !== 'true'
      heart.setAttribute('aria-pressed', String(on))
      saved = saved.filter((item) => item !== name(heart))
      if (on) saved.push(name(heart))
      try { localStorage.setItem(KEY, JSON.stringify(saved)) } catch { /* private window */ }
    })
  })
}

/* Homes: the search panel, the "Refine" drawer and the page numbers all work
   on the cards in #homes. What a card is stands in its data-* attributes, how
   many cards make a page in data-per-page. */
const initHomes = () => {
  const row = document.getElementById('homes')
  const pages = document.getElementById('homesPages')
  const found = document.getElementById('homesFound')
  const search = document.getElementById('homeSearch')
  const drawer = document.getElementById('filterDrawer')
  if (!row || !pages || !search || !drawer) return

  const cards = [...row.children]
  const perPage = Number(row.dataset.perPage) || cards.length
  let matches = cards
  let page = 1

  const show = (next) => {
    const last = Math.max(1, Math.ceil(matches.length / perPage))
    page = Math.min(Math.max(next, 1), last)

    const visible = matches.slice((page - 1) * perPage, page * perPage)
    cards.forEach((card) => { card.hidden = !visible.includes(card) })

    pages.hidden = last === 1
    pages.querySelectorAll('.page-link').forEach((link) => {
      const target = link.dataset.page
      const off = (target === 'prev' && page === 1) || (target === 'next' && page === last)
      link.classList.toggle('disabled', off)
      link.setAttribute('aria-disabled', String(off))

      const number = Number(target)
      if (!number) return
      link.parentElement.hidden = number > last
      link.classList.toggle('active', number === page)
      if (number === page) link.setAttribute('aria-current', 'page')
      else link.removeAttribute('aria-current')
    })
  }

  const tell = () => {
    if (matches.length === cards.length) { found.replaceChildren(); return }
    const all = Object.assign(document.createElement('button'), { type: 'button', className: 'btn-link', textContent: 'Show all homes' })
    all.addEventListener('click', () => { matches = cards; tell(); show(1) })
    found.replaceChildren(matches.length ? `Found ${matches.length} of ${cards.length} homes. ` : 'No home matches. ', all)
  }

  const inPanel = (card) => {
    const data = new FormData(search)
    const place = String(data.get('place') ?? '').toLowerCase().trim()
    const types = String(data.get('ptype') ?? '').split(',').filter(Boolean)
    const beds = Number(data.get('beds')) || 0
    return card.querySelector('.property-address').textContent.toLowerCase().includes(place)
      && (!types.length || types.includes(card.dataset.type))
      && Number(card.dataset.beds) >= beds
  }

  const inDrawer = (card) => {
    const on = (id) => document.getElementById(id).checked
    const { price, status, has } = card.dataset
    const wants = [...drawer.querySelectorAll('.chip')].map((chip) => chip.textContent.trim().toLowerCase())
    if (Number(price) > Number(document.getElementById('maxPrice').value)) return false
    if (!wants.every((want) => has.includes(want))) return false
    if (on('fChain')) return status === 'chain-free'
    if (on('fAvail') === on('fOffer')) return true
    return on('fOffer') === (status === 'offer')
  }

  const filter = (test) => { matches = cards.filter(test); tell(); show(1) }

  search.addEventListener('submit', (event) => {
    event.preventDefault()
    filter(inPanel)
    document.getElementById('listings').scrollIntoView()
  })

  document.getElementById('refineHomes').addEventListener('click', () => filter((card) => inPanel(card) && inDrawer(card)))

  pages.addEventListener('click', (event) => {
    const link = event.target.closest('.page-link')
    if (!link) return
    if (link.classList.contains('disabled')) { event.preventDefault(); return }
    const target = link.dataset.page
    show(target === 'prev' ? page - 1 : target === 'next' ? page + 1 : Number(target))
  })

  show(1)
}

onReady(() => {
  initBase()
  initSaved()
  initHomes()
  bindRange('vlGuide', 'vlGuideOut', (v) => `£${v}k`)
  bindRange('maxPrice', 'maxPriceOut', (v) => `£${v}k`)
})
