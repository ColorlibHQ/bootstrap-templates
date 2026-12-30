/*
 * Pixels: page script. One function per feature; each does nothing when its
 * markup is not on the page.
 */

import { Carousel } from 'bootstrap'
import { initBase, onReady } from './base.js'

/* ---------------------------------------------------------------
   Title slides and client quotes. Nothing starts on its own. The title
   slides fade and have no scroll area, so a swipe is read here.
   --------------------------------------------------------------- */

const initSliders = () => {
  document.querySelectorAll('.carousel').forEach((slider) => {
    const carousel = Carousel.getOrCreateInstance(slider)
    if (!slider.classList.contains('carousel-fade')) return

    let start = null
    slider.style.touchAction = 'pan-y'
    slider.addEventListener('pointerdown', (e) => {
      start = e.pointerType === 'mouse' ? null : { x: e.clientX, y: e.clientY }
    })
    slider.addEventListener('pointerup', (e) => {
      if (!start) return
      const x = e.clientX - start.x
      const y = e.clientY - start.y
      start = null
      if (Math.abs(x) < 45 || Math.abs(x) < Math.abs(y) * 1.5) return
      if (x < 0) carousel.next()
      else carousel.prev()
    })
  })
}

/* ---------------------------------------------------------------
   Case studies and the list of services open in place. A link such as
   portfolio.html#watch-application opens the one it points to.
   --------------------------------------------------------------- */

const openFromAddress = () => {
  const id = decodeURIComponent(location.hash.slice(1))
  const target = id && document.getElementById(id)
  if (!target) return
  const details = target.matches('details') ? target : target.querySelector('.half-text > details')
  if (!details || target.id === 'services') return
  details.open = true
  target.scrollIntoView()
}

const initCaseStudies = () => {
  if (!document.querySelector('details.more')) return
  openFromAddress()
  window.addEventListener('hashchange', openFromAddress)
}

/* ---------------------------------------------------------------
   Large screens: near the end of the page the footer lies under it (class
   is-under), and the page slides up and uncovers it. When the keyboard
   reaches a link in the footer, the page moves up so that it can be seen.
   --------------------------------------------------------------- */

const initFooter = () => {
  const footer = document.querySelector('.site-footer')
  if (!footer) return
  window.addEventListener('scroll', () => {
    const rest = document.documentElement.scrollHeight - window.scrollY - window.innerHeight
    footer.classList.toggle('is-under', rest < footer.offsetHeight + window.innerHeight)
  }, { passive: true })
  footer.addEventListener('focusin', () => {
    if (getComputedStyle(footer).position !== 'sticky') return
    window.scrollTo({ top: document.documentElement.scrollHeight, behavior: 'instant' })
  })
}

/* "Back to top" shows after the first screen. On phones, where it would lie
   on the text, it waits until the footer is there. */
const initToTop = () => {
  const link = document.querySelector('.to-top')
  const footer = document.querySelector('.site-footer')
  if (!link || !footer) return

  const small = window.matchMedia('(width < 992px)')
  const update = () => {
    const atEnd = window.scrollY + window.innerHeight > document.documentElement.scrollHeight - footer.offsetHeight / 2
    link.classList.toggle('is-visible', window.scrollY > 500 && (!small.matches || atEnd))
  }
  window.addEventListener('scroll', update, { passive: true })
  window.addEventListener('resize', update)
  update()
}

onReady(() => {
  initBase()
  initSliders()
  initCaseStudies()
  initFooter()
  initToTop()
})
