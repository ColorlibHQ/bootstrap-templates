/*!
 * Locale — Bootstrap 6 directory template
 */

import { Tooltip } from 'bootstrap'
import { initBase, onReady } from './base.js'

const bindRange = (rangeId, outId, format) => {
  const range = document.getElementById(rangeId)
  const out = document.getElementById(outId)
  if (!range || !out) return

  const sync = () => { out.textContent = format(range.value) }
  range.addEventListener('input', sync)
  sync()
}

/* Hovering a listing highlights its map pin */
const initMapSync = () => {
  const pins = document.querySelectorAll('.map-pin')
  const listings = document.querySelectorAll('.listing')
  if (!pins.length || !listings.length) return

  listings.forEach((listing, i) => {
    const pin = pins[i]
    if (!pin) return
    const on = () => { pins.forEach((p) => p.classList.remove('is-active')); pin.classList.add('is-active') }
    listing.addEventListener('mouseenter', on)
    listing.addEventListener('focusin', on)
  })
}

/* Hearts: a saved place stays saved in this browser, on every page. */
const initSaved = () => {
  const KEY = 'locale-saved'
  const name = (heart) => heart.getAttribute('aria-label').replace('Save ', '')

  let saved = []
  try { saved = JSON.parse(localStorage.getItem(KEY)) ?? [] } catch { /* nothing stored */ }

  document.querySelectorAll('.listing-save, [data-save]').forEach((heart) => {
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

/* Search, "Popular", the category row and the header menu filter the places on this page.
   Area and category of a place stand in data-area and data-category, a finer one in data-kind. */
const initSearch = () => {
  const form = document.getElementById('placeSearch')
  const found = document.getElementById('placesFound')
  const categories = document.getElementById('categories')
  const popular = document.getElementById('popular')
  const pages = document.querySelector('[aria-label="Results pages"]')
  const places = [...document.querySelectorAll('#places > *')]
  if (!form || !found || !places.length) return

  const plain = (text) => text.toLowerCase().replace(/\s+/g, ' ').trim()

  const markCategory = (label) => {
    categories?.querySelectorAll('a').forEach((link) => {
      const on = plain(link.textContent) === label
      link.classList.toggle('active', on)
      if (on) link.setAttribute('aria-current', 'page')
      else link.removeAttribute('aria-current')
    })
  }

  const showAll = () => {
    places.forEach((place) => { place.hidden = false })
    found.replaceChildren()
    markCategory('all')
    if (pages) pages.hidden = false
  }

  const filter = (test) => {
    let count = 0
    for (const place of places) {
      place.hidden = !test(place)
      if (!place.hidden) count += 1
    }
    if (count === places.length) { showAll(); return }
    if (pages) pages.hidden = true

    const all = Object.assign(document.createElement('button'), { type: 'button', className: 'btn-link', textContent: 'Show all' })
    all.addEventListener('click', showAll)
    found.replaceChildren(count ? `Showing ${count} of ${places.length} places on this page. ` : 'No place on this page matches. ', all)
  }

  // "Restaurants" has to find "Restaurant".
  const has = (place, query) => plain(query).split(' ').filter(Boolean)
    .every((word) => plain(place.textContent).includes(word.replace(/s$/, '')))

  form.addEventListener('submit', (event) => {
    event.preventDefault()
    const data = new FormData(form)
    const area = String(data.get('area') ?? '')
    const kinds = String(data.get('category') ?? '').split(',').filter(Boolean)
    markCategory('all')
    filter((place) => has(place, String(data.get('what') ?? ''))
      && (!area || place.dataset.area === area)
      && (!kinds.length || kinds.includes(place.dataset.category)))
    document.getElementById('results').scrollIntoView()
  })

  popular?.addEventListener('click', (event) => {
    const link = event.target.closest('a')
    if (!link) return
    markCategory('all')
    filter((place) => has(place, link.textContent))
  })

  categories?.addEventListener('click', (event) => {
    const link = event.target.closest('a')
    if (!link) return
    const label = plain(link.textContent)
    if (label === 'all') showAll()
    else {
      filter((place) => [place.dataset.category, place.dataset.kind].includes(label))
      markCategory(label)
    }
  })

  // The "Categories" menu in the header, here and from the page of one place (?category=bars).
  const showCategory = (value) => {
    markCategory('all')
    filter((place) => place.dataset.category === value)
  }

  document.querySelectorAll('a[data-show]').forEach((link) => {
    link.addEventListener('click', (event) => {
      event.preventDefault()
      showCategory(link.dataset.show)
      document.getElementById('results').scrollIntoView()
    })
  })

  const wanted = new URLSearchParams(window.location.search).get('category')
  if (wanted) showCategory(wanted)

  // Filter chips: the cross takes one away, "Clear all" the whole row.
  const bar = document.querySelector('.filter-bar')
  bar?.addEventListener('click', (event) => {
    const button = event.target.closest('button')
    if (!button) return
    button.closest('.chip')?.remove()
    if (!button.matches('.chip-dismiss') || !bar.querySelector('.chip')) bar.remove()
  })
}

const initCopyLink = () => {
  const copy = document.getElementById('copyLink')
  if (!copy) return

  copy.addEventListener('click', async () => {
    let text = 'Link copied'
    try {
      await navigator.clipboard.writeText(window.location.href.split('#')[0])
    } catch {
      text = 'Not copied. Please copy the address bar.'
    }

    const tooltip = Tooltip.getOrCreateInstance(copy)
    tooltip.setContent({ '.tooltip-inner': text })
    tooltip.show()
    copy.setAttribute('aria-label', text)

    window.setTimeout(() => {
      tooltip.setContent({ '.tooltip-inner': 'Copy link' })
      tooltip.hide()
      copy.setAttribute('aria-label', 'Copy link')
    }, 2500)
  })
}

onReady(() => {
  initBase()
  initSaved()
  initSearch()
  initCopyLink()
  bindRange('ratingRange', 'ratingOut', (v) => Number(v).toFixed(1))
  initMapSync()
})
