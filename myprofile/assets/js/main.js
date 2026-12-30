/*
 * MyProfile: page script. One function per feature; each does nothing when its
 * markup is not on the page.
 */

import { Dialog } from 'bootstrap'
import { initBase, onReady } from './base.js'

/* ---------------------------------------------------------------
   Reviews: a row that scrolls sideways. The browser does the swipe and the
   arrow keys; this adds one dot per view and the two buttons. It never moves
   on its own.
   --------------------------------------------------------------- */

const initReviews = () => {
  const row = document.getElementById('review')
  const nav = document.querySelector('[data-reviews-nav]')
  if (!row || !nav) return

  const cards = [...row.children]
  const dots = nav.querySelector('[data-reviews-dots]')
  const prev = nav.querySelector('[data-reviews-prev]')
  const next = nav.querySelector('[data-reviews-next]')
  let perView = 0
  let pages = 0
  let now = 0

  const go = (page) => {
    const card = cards[Math.min(Math.max(page, 0) * perView, cards.length - 1)]
    row.scrollTo({ left: card.offsetLeft - cards[0].offsetLeft })
  }

  const mark = () => {
    const end = row.scrollWidth - row.clientWidth
    const page = row.scrollLeft >= end - 4 ? pages - 1 : Math.round(row.scrollLeft / (row.clientWidth + 1))
    now = Math.min(Math.max(page, 0), pages - 1)
    ;[...dots.children].forEach((dot, i) => dot.setAttribute('aria-current', String(i === now)))
    prev.disabled = now === 0
    next.disabled = now === pages - 1
  }

  const build = () => {
    const fits = Math.max(1, Math.round(row.clientWidth / cards[0].offsetWidth))
    if (fits !== perView) {
      perView = fits
      pages = Math.ceil(cards.length / perView)
      nav.hidden = pages < 2
      dots.replaceChildren(...Array.from({ length: pages }, (_, i) => {
        const dot = document.createElement('button')
        dot.type = 'button'
        dot.setAttribute('aria-label', `Reviews, view ${i + 1} of ${pages}`)
        dot.addEventListener('click', () => go(i))
        return dot
      }))
    }
    mark()
  }

  prev.addEventListener('click', () => go(now - 1))
  next.addEventListener('click', () => go(now + 1))
  row.addEventListener('scroll', mark, { passive: true })
  new ResizeObserver(build).observe(row)
  build()
}

/* ---------------------------------------------------------------
   Portfolio: opens the pictures large, with arrows, keys and swipe.
   Without JavaScript the links simply open the picture.
   --------------------------------------------------------------- */

const initLightbox = () => {
  const box = document.getElementById('lightbox')
  const links = [...document.querySelectorAll('[data-lightbox]')]
  if (!box || !links.length) return

  const img = box.querySelector('[data-lightbox-img]')
  const source = box.querySelector('[data-lightbox-avif]')
  const title = box.querySelector('[data-lightbox-title]')
  const text = box.querySelector('[data-lightbox-text]')
  let now = 0

  const show = (i) => {
    now = (i + links.length) % links.length
    const link = links[now]
    source.srcset = link.dataset.avif
    img.src = link.href
    img.alt = link.querySelector('img').alt
    title.textContent = link.querySelector('.work-title').textContent
    text.textContent = link.dataset.text
  }

  links.forEach((link, i) => link.addEventListener('click', (e) => {
    if (e.metaKey || e.ctrlKey || e.shiftKey) return
    e.preventDefault()
    show(i)
    Dialog.getOrCreateInstance(box).show(link)
  }))

  box.querySelector('[data-lightbox-prev]').addEventListener('click', () => show(now - 1))
  box.querySelector('[data-lightbox-next]').addEventListener('click', () => show(now + 1))
  box.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') show(now - 1)
    if (e.key === 'ArrowRight') show(now + 1)
  })

  let startX = null
  img.addEventListener('pointerdown', (e) => { startX = e.clientX })
  img.addEventListener('pointerup', (e) => {
    if (startX === null) return
    const moved = e.clientX - startX
    startX = null
    if (Math.abs(moved) > 40) show(moved < 0 ? now + 1 : now - 1)
  })
}

onReady(() => {
  initBase()
  initReviews()
  initLightbox()
})
