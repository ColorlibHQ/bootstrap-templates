/*
 * Format: page script. One function per feature; each does nothing when its
 * markup is not on the page.
 */

import { Dialog } from 'bootstrap'
import { initBase, onReady } from './base.js'

const plainClick = (e) => !(e.metaKey || e.ctrlKey || e.shiftKey)

/* ---------------------------------------------------------------
   "Watch the video": opens the film in a window and stops it when the
   window closes. Without JavaScript the link opens the file.
   --------------------------------------------------------------- */

const initVideo = () => {
  document.querySelectorAll('[data-video]').forEach((link) => {
    const box = document.getElementById(link.dataset.video)
    const video = box?.querySelector('video')
    if (!video) return

    link.addEventListener('click', (e) => {
      if (!plainClick(e)) return
      e.preventDefault()
      Dialog.getOrCreateInstance(box).show(link)
      video.currentTime = 0
      video.play().catch(() => { /* the visitor can press play */ })
    })
    box.addEventListener('close', () => video.pause())
  })
}

/* ---------------------------------------------------------------
   portfolio-single.html?project=pink-lips shows the project of that name.
   Without the ending the first one stays.
   --------------------------------------------------------------- */

const initProject = () => {
  const shown = document.querySelector('[data-project]')
  const wanted = new URLSearchParams(location.search).get('project')
  if (!shown || !wanted) return

  const template = [...document.querySelectorAll('template')]
    .find((item) => item.content.querySelector('[data-project]')?.dataset.project === wanted)
  if (!template) return

  const project = document.importNode(template.content.querySelector('[data-project]'), true)
  shown.replaceWith(project)
  document.querySelector('[data-project-title]').textContent = project.dataset.title
  document.querySelector('[data-project-lead]').textContent = project.dataset.lead
  document.title = `${project.dataset.title} | Format`
}

/* ---------------------------------------------------------------
   Project pictures: open large, with arrows, keys and swipe.
   Without JavaScript the links open the picture.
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
    if (!plainClick(e)) return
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

/* ---------------------------------------------------------------
   Thumbs up and down. One vote per product, kept in this browser.
   To count for real, send the vote to your server in save().
   --------------------------------------------------------------- */

const initVotes = () => {
  const read = (id) => { try { return localStorage.getItem(`format-vote-${id}`) } catch { return null } }
  const save = (id, vote) => {
    try {
      if (vote) localStorage.setItem(`format-vote-${id}`, vote)
      else localStorage.removeItem(`format-vote-${id}`)
    } catch { /* storage is blocked: the vote lasts until the page is left */ }
  }

  document.querySelectorAll('[data-votes]').forEach((group) => {
    const id = group.dataset.votes
    const buttons = [...group.querySelectorAll('[data-vote]')]
    const start = buttons.map((btn) => Number(btn.querySelector('[data-count]').textContent))
    let vote = read(id)

    const show = () => buttons.forEach((btn, i) => {
      const mine = btn.dataset.vote === vote
      btn.setAttribute('aria-pressed', String(mine))
      btn.querySelector('[data-count]').textContent = String(start[i] + (mine ? 1 : 0))
    })

    buttons.forEach((btn) => btn.addEventListener('click', () => {
      vote = btn.dataset.vote === vote ? null : btn.dataset.vote
      save(id, vote)
      show()
    }))
    show()
  })
}

/* Links such as contact.html?product=bright-rooms fill in the subject */
const initSubject = () => {
  const subject = document.getElementById('subject')
  if (!subject) return
  const params = new URLSearchParams(location.search)
  const subjects = {
    services: 'A question about your services',
    price: 'What would this cost?',
    'bright-rooms': 'Photo set: Bright Rooms',
    'blue-water-set': 'Photo set: Blue Water',
    'corner-buildings': 'Photo set: Corner Buildings',
    'shades-of-pink': 'Photo set: Shades of Pink',
    'painted-houses': 'Photo set: Painted Houses',
    'above-the-clouds': 'Photo set: Above the Clouds'
  }
  const text = subjects[params.get('product') ?? params.get('about')]
  if (text) subject.value = text
}

onReady(() => {
  initBase()
  initVideo()
  initProject()
  initLightbox()
  initVotes()
  initSubject()
})
