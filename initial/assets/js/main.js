/*
 * Initial: page script. One function per feature; each does nothing when its
 * markup is not on the page.
 */

import { initBase, onReady } from './base.js'

const ARROW = {
  left: 'M168.49,199.51a12,12,0,0,1-17,17l-80-80a12,12,0,0,1,0-17l80-80a12,12,0,0,1,17,17L97,128Z',
  right: 'M184.49,136.49l-80,80a12,12,0,0,1-17-17L159,128,87.51,56.49a12,12,0,1,1,17-17l80,80A12,12,0,0,1,184.49,136.49Z'
}

/* ---------------------------------------------------------------
   Rows that scroll sideways. The browser does the scrolling: swipe,
   trackpad and arrow keys work without this script. It adds dots,
   two buttons and dragging with the mouse. Nothing moves by itself.
   --------------------------------------------------------------- */

const initSlides = () => {
  const calm = window.matchMedia('(prefers-reduced-motion: reduce)')

  document.querySelectorAll('[data-slides]').forEach((box) => {
    const row = box.querySelector('.slides-row')
    if (!row) return
    const items = [...row.children]

    const nav = document.createElement('div')
    nav.className = 'slides-nav'
    const dots = document.createElement('div')
    dots.className = 'slides-dots'
    const button = (side, label, step) => {
      const btn = document.createElement('button')
      btn.type = 'button'
      btn.className = 'slides-arrow'
      btn.setAttribute('aria-label', label)
      btn.innerHTML = `<svg viewBox="0 0 256 256" fill="currentColor" aria-hidden="true"><path d="${ARROW[side]}"/></svg>`
      btn.addEventListener('click', () => go((now() + step + pages) % pages))
      return btn
    }
    nav.append(button('left', 'Back', -1), dots, button('right', 'Next', 1))
    box.append(nav)

    let per = 0
    let pages = 1

    const left = (i) => items[i].offsetLeft - items[0].offsetLeft
    const end = () => row.scrollWidth - row.clientWidth
    const stop = (p) => Math.min(left(p * per), end())
    const now = () => {
      let best = 0
      for (let p = 1; p < pages; p++) {
        if (Math.abs(stop(p) - row.scrollLeft) < Math.abs(stop(best) - row.scrollLeft)) best = p
      }
      return best
    }
    const go = (p) => row.scrollTo({ left: stop(p), behavior: calm.matches ? 'auto' : 'smooth' })

    const mark = () => {
      const p = now()
      ;[...dots.children].forEach((dot, i) => {
        if (i === p) dot.setAttribute('aria-current', 'true')
        else dot.removeAttribute('aria-current')
      })
    }

    /* One dot for each full row of cards; counted again when the window changes */
    const build = () => {
      const fits = Math.max(1, Math.round(row.clientWidth / items[0].offsetWidth))
      if (fits !== per) {
        per = fits
        pages = Math.ceil(items.length / per)
        dots.replaceChildren(...Array.from({ length: pages }, (_, p) => {
          const dot = document.createElement('button')
          const from = p * per + 1
          const to = Math.min(from + per - 1, items.length)
          dot.type = 'button'
          dot.className = 'slides-dot'
          dot.setAttribute('aria-label', from === to ? `Show ${from} of ${items.length}` : `Show ${from} to ${to} of ${items.length}`)
          dot.addEventListener('click', () => go(p))
          return dot
        }))
        nav.hidden = pages < 2
      }
      mark()
    }

    row.addEventListener('scroll', mark, { passive: true })
    new ResizeObserver(build).observe(row)
    build()

    /* Drag with the mouse. Touch screens scroll by themselves. */
    let from = null
    row.addEventListener('pointerdown', (e) => {
      if (e.pointerType === 'mouse' && e.button === 0) from = { x: e.clientX, left: row.scrollLeft, page: now() }
    })
    window.addEventListener('pointermove', (e) => {
      if (!from) return
      if (Math.abs(e.clientX - from.x) > 5) row.classList.add('is-dragged')
      if (row.classList.contains('is-dragged')) row.scrollLeft = from.left - (e.clientX - from.x)
    })
    const drop = (e) => {
      if (!from) return
      const { x, page } = from
      const moved = e.clientX - x
      from = null
      if (!row.classList.contains('is-dragged')) return
      const next = Math.abs(moved) > 60 ? page - Math.sign(moved) : page
      go(Math.max(0, Math.min(pages - 1, next)))
      setTimeout(() => row.classList.remove('is-dragged'), calm.matches ? 0 : 450)
    }
    window.addEventListener('pointerup', drop)
    window.addEventListener('pointercancel', drop)
  })
}

/* Links such as contact.html?about=letter start the message for the visitor */
const initTopic = () => {
  const message = document.getElementById('message')
  if (!message) return
  const topics = {
    letter: 'Please put me on the list for your monthly letter.',
    jobs: 'I would like to work at Initial.',
    press: 'I am writing about Initial and have a question.',
    support: 'I need help with my website.',
    charity: 'We are a charity and need a website.'
  }
  const text = topics[new URLSearchParams(location.search).get('about')]
  if (text) message.value = `${text}\n\n`
}

onReady(() => {
  initBase()
  initSlides()
  initTopic()
})
