/*!
 * Metallix: site script. Slider, strips, tabs, drawer and form checks come from Bootstrap.
 */

import { Carousel } from 'bootstrap'
import { initBase, onReady } from './base.js'
import entries from './search-index.js'

/* Services menu: opens on hover (CSS), with the arrow button and closes with Escape. */
const initSubMenu = () => {
  const item = document.querySelector('.has-sub')
  if (!item) return
  const button = item.querySelector('.sub-toggle')

  const set = (open) => {
    item.classList.toggle('open', open)
    button.setAttribute('aria-expanded', String(open))
  }

  button.addEventListener('click', () => set(!item.classList.contains('open')))
  document.addEventListener('click', (e) => { if (!item.contains(e.target)) set(false) })
  item.addEventListener('focusout', (e) => { if (!item.contains(e.relatedTarget)) set(false) })
  item.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape' || !item.classList.contains('open')) return
    set(false)
    button.focus()
  })
}

/* The slider does not start by itself for people who ask for reduced motion.
   The button then says "Play" and they can still start it. */
const initSlider = () => {
  const slider = document.querySelector('[data-bs-autoplay="true"]')
  if (!slider || !window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
  slider.dataset.bsAutoplay = 'false'
  Carousel.getOrCreateInstance(slider)
}

/* Search: looks through search-index.js. A word may be the start of any word in a
   title or text. Page names come first, then section names, then texts. */
const words = (text) => text.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').match(/[a-z0-9]+/g) || []

const findEntries = (query) => {
  const terms = words(query)
  if (!terms.length) return []

  return entries
    .map((entry) => {
      // "Tanks: Oil Tanks" is the section "Oil Tanks" on the page "Tanks"
      const [name, section] = entry.title.split(': ')
      const title = words(section || name)
      const text = words(`${section ? name : ''} ${entry.text}`)
      let score = 0
      for (const term of terms) {
        // "tank" finds "tanks" and "tanks" finds "tank"
        const fits = (word) => word.startsWith(term) || (term.length > 3 && term.endsWith('s') && word === term.slice(0, -1))
        if (title.some(fits)) score += entry.url.includes('#') ? 3 : 5
        else if (text.some(fits)) score += 1
        else return null
      }
      return { entry, score }
    })
    .filter(Boolean)
    .sort((a, b) => b.score - a.score)
    .slice(0, 6)
    .map((hit) => hit.entry)
}

const initSearch = () => {
  document.querySelectorAll('[data-site-search]').forEach((form) => {
    const input = form.querySelector('input')
    const box = form.querySelector('.search-results')
    const status = form.querySelector('[role="status"]')

    const close = () => { box.hidden = true }

    const show = () => {
      const query = input.value.trim()
      box.replaceChildren()
      if (!query) {
        status.textContent = ''
        close()
        return
      }

      const hits = findEntries(query)
      if (hits.length) {
        const list = document.createElement('ul')
        for (const hit of hits) {
          const link = document.createElement('a')
          const title = document.createElement('strong')
          const text = document.createElement('span')
          link.href = hit.url
          title.textContent = hit.title
          text.textContent = hit.text
          link.append(title, ' ', text)
          const item = document.createElement('li')
          item.append(link)
          list.append(item)
        }
        box.append(list)
      } else {
        const none = document.createElement('p')
        const link = document.createElement('a')
        link.href = 'service.html'
        link.textContent = 'See all services'
        none.append(`Nothing found for “${query}”. `, link)
        box.append(none)
      }
      status.textContent = hits.length ? `${hits.length} results` : 'Nothing found'
      box.hidden = false
    }

    input.addEventListener('input', show)
    input.addEventListener('focus', () => { if (input.value.trim()) show() })

    // Enter opens the best result
    form.addEventListener('submit', (e) => {
      e.preventDefault()
      const [best] = findEntries(input.value)
      if (best) {
        close()
        location.href = best.url
        return
      }
      input.focus()
      show()
    })

    // Arrow keys move through the list, Escape closes it
    form.addEventListener('keydown', (e) => {
      if (box.hidden) return
      if (e.key === 'Escape') {
        e.preventDefault()
        e.stopPropagation()
        input.focus()
        close()
        return
      }
      if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return
      e.preventDefault()
      const stops = [input, ...box.querySelectorAll('a')]
      const step = e.key === 'ArrowDown' ? 1 : -1
      stops[(stops.indexOf(document.activeElement) + step + stops.length) % stops.length].focus()
    })

    form.addEventListener('focusout', (e) => { if (e.relatedTarget && !form.contains(e.relatedTarget)) close() })
    document.addEventListener('click', (e) => { if (!form.contains(e.target)) close() })
  })
}

/* A link in the phone menu that leads to a place on the same page closes the menu. */
const initDrawerLinks = () => {
  const drawer = document.getElementById('menu')
  if (!drawer) return
  drawer.addEventListener('click', (e) => {
    const link = e.target.closest('a[href]')
    if (link && link.pathname === location.pathname && link.hash) {
      drawer.querySelector('[data-bs-dismiss]').click()
    }
  })
}

/* Links such as index.html#magazine open the tab, also from the page itself. */
const initTabLinks = () => {
  const open = () => {
    const id = decodeURIComponent(location.hash.slice(1))
    if (!id) return
    const tab = document.querySelector(`[data-bs-toggle="tab"][data-bs-target="#${CSS.escape(id)}"]`)
    if (!tab) return
    tab.click()
    tab.closest('section').scrollIntoView({ block: 'start' })
  }
  window.addEventListener('hashchange', open)
  open()
}

/* Back to top shows after the first screen. */
const initToTop = () => {
  const link = document.getElementById('toTop')
  const header = document.querySelector('.site-header')
  if (!link || !header) return
  new IntersectionObserver(([entry]) => {
    link.classList.toggle('show', !entry.isIntersecting)
  }, { rootMargin: '400px 0px 0px' }).observe(header)
}

onReady(() => {
  initBase()
  initSubMenu()
  initSlider()
  initSearch()
  initDrawerLinks()
  initTabLinks()
  initToTop()
})
