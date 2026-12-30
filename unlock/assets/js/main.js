/*
 * Unlock: page script. One function per feature; each does nothing when its
 * markup is not on the page.
 */

import { Dialog } from 'bootstrap'
import { initBase, onReady } from './base.js'

/* ---------------------------------------------------------------
   Photo grid: opens the pictures large, with arrows, keys and swipe.
   Without JavaScript the links simply open the picture.
   --------------------------------------------------------------- */

const initLightbox = () => {
  const box = document.getElementById('lightbox')
  const links = [...document.querySelectorAll('[data-lightbox]')]
  if (!box || !links.length) return

  const img = box.querySelector('[data-lightbox-img]')
  const source = box.querySelector('[data-lightbox-avif]')
  const title = box.querySelector('[data-lightbox-title]')
  const count = box.querySelector('[data-lightbox-count]')
  let now = 0

  const show = (i) => {
    now = (i + links.length) % links.length
    const link = links[now]
    source.srcset = link.dataset.avif
    img.src = link.href
    img.alt = link.querySelector('img').alt
    title.textContent = link.dataset.lightbox
    count.textContent = `${now + 1} of ${links.length}`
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

/* Show and hide the password */
const initPasswordToggle = () => {
  document.querySelectorAll('[data-password-toggle]').forEach((btn) => {
    const input = document.getElementById(btn.dataset.passwordToggle)
    if (!input) return
    const set = (visible) => {
      input.type = visible ? 'text' : 'password'
      btn.textContent = visible ? 'Hide' : 'Show'
      btn.setAttribute('aria-label', visible ? 'Hide password' : 'Show password')
    }
    btn.addEventListener('click', () => set(input.type === 'password'))
    input.form?.addEventListener('reset', () => set(false))
  })
}

/* Links such as contact.html?about=press start the message for the visitor */
const initTopic = () => {
  const message = document.getElementById('message')
  if (!message) return
  const topics = {
    jobs: 'I would like to work at Unlock.',
    press: 'I am writing about Unlock and have a question.',
    support: 'I need help with my account.',
    password: 'I cannot log in because I forgot my password.',
    clubs: 'I would like to use Unlock for a school or a club.'
  }
  const text = topics[new URLSearchParams(location.search).get('about')]
  if (text) message.value = `${text}\n\n`
}

onReady(() => {
  initBase()
  initLightbox()
  initPasswordToggle()
  initTopic()
})
