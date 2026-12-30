/*
 * Law: page script. Menu, sliders, accordion, dialogs and form checks come
 * from Bootstrap. One function per feature; each does nothing when its markup
 * is not on the page.
 */

import { Carousel, Drawer } from 'bootstrap'
import { initBase, onReady } from './base.js'

/* The header is transparent over the photo and turns white further down */
const initHeader = () => {
  const header = document.querySelector('.site-header')
  if (!header) return
  const set = () => header.classList.toggle('stuck', window.scrollY > 150)
  window.addEventListener('scroll', set, { passive: true })
  set()
}

/* A link in the phone menu closes the menu, then the page moves to its section */
const initDrawerLinks = () => {
  const drawer = document.getElementById('navDrawer')
  if (!drawer) return
  drawer.addEventListener('click', (e) => {
    const link = e.target.closest('a[href^="#"]')
    if (!link || !drawer.matches(':modal')) return
    e.preventDefault()
    drawer.addEventListener('hidden.bs.drawer', () => { location.hash = link.hash }, { once: true })
    Drawer.getOrCreateInstance(drawer).hide()
  })
}

/* Bootstrap starts a slider at the first click. Starting all of them at once keeps
   dots and arrows right for people who swipe. When a slider comes near the window,
   the pictures of its other slides load too. */
const initSliders = () => {
  const near = new IntersectionObserver((entries) => {
    entries.filter((entry) => entry.isIntersecting).forEach(({ target }) => {
      target.querySelectorAll('img[loading="lazy"]').forEach((img) => { img.loading = 'eager' })
      near.unobserve(target)
    })
  }, { rootMargin: '600px' })

  document.querySelectorAll('.carousel').forEach((slider) => {
    Carousel.getOrCreateInstance(slider)
    near.observe(slider)
  })
}

/* Links such as #area-family show that slide of "Practice Areas",
   from the picture strip and also from another website */
const initAreaLinks = () => {
  const slider = document.getElementById('areas')
  if (!slider) return
  const inner = slider.querySelector('.carousel-inner')
  const slides = [...slider.querySelectorAll('.carousel-item')]

  const open = (hash) => {
    const area = /^#area-[\w-]+$/.test(hash) && slider.querySelector(hash)
    if (!area) return false
    const slide = area.closest('.carousel-item')
    inner.scrollTo({ left: slide.offsetLeft - slides[0].offsetLeft, behavior: 'instant' })
    slider.scrollIntoView({ block: 'start' })
    area.tabIndex = -1
    area.focus({ preventScroll: true })
    return true
  }

  document.addEventListener('click', (e) => {
    const link = e.target.closest('a[href^="#area-"]')
    if (!link || e.metaKey || e.ctrlKey || e.shiftKey) return
    if (open(link.hash)) {
      e.preventDefault()
      history.pushState(null, '', link.hash)
    }
  })
  window.addEventListener('popstate', () => open(location.hash))
  window.addEventListener('load', () => open(location.hash))
}

onReady(() => {
  initBase()
  initHeader()
  initDrawerLinks()
  initSliders()
  initAreaLinks()
})
