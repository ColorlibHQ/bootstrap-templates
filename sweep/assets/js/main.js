/*!
 * Sweep: page scripts
 * One function per feature. A function does nothing on pages without its element.
 */

import { Carousel, Dialog, Tab } from 'bootstrap'
import { initDemoForms, initDrawerAutoClose, initYear, onReady } from './base.js'

const calm = window.matchMedia('(prefers-reduced-motion: reduce)')

/* The bar lies over the photo and sticks to the top edge after 150 px. */
const initStickyMenu = () => {
  const header = document.getElementById('menu-wrapper')
  if (!header) return

  const update = () => header.classList.toggle('is-stuck', window.scrollY > 150)
  update()
  window.addEventListener('scroll', update, { passive: true })
}

/* The menu item of the visible section stands out in the color of that section. */
const initActiveMenu = () => {
  const links = [...document.querySelectorAll('#menu a[href^="#"], .drawer-nav a[href^="#"]')]
  if (!links.length) return

  const targets = [...new Set(links.map((a) => a.hash))].map((hash) => document.querySelector(hash)).filter(Boolean)
  let current = ''

  const update = () => {
    const line = window.innerHeight * .4
    const atEnd = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4
    const passed = targets.filter((el) => el.getBoundingClientRect().top <= line)
    const id = (atEnd ? targets.at(-1) : passed.at(-1) ?? targets[0]).id
    if (id === current) return
    current = id
    links.forEach((a) => {
      if (a.hash === `#${id}`) a.setAttribute('aria-current', 'true')
      else a.removeAttribute('aria-current')
    })
  }

  update()
  window.addEventListener('scroll', update, { passive: true })
  window.addEventListener('resize', update)
}

/* The slider at the top fades and has no scroll area, so a swipe is read here. */
const initHeroSwipe = () => {
  const slider = document.querySelector('#main-slider .carousel')
  if (!slider) return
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
    const carousel = Carousel.getOrCreateInstance(slider)
    if (x < 0) carousel.next()
    else carousel.prev()
  })
}

/* Portfolio and team: rows that scroll sideways, with two round buttons. */
const initRows = () => {
  document.querySelectorAll('[data-row]').forEach((controls) => {
    const row = document.getElementById(controls.dataset.row)
    if (!row) return
    const [prev, next] = controls.querySelectorAll('button')

    const update = () => {
      const room = row.scrollWidth - row.clientWidth
      controls.hidden = room < 4
      prev.disabled = row.scrollLeft < 4
      next.disabled = row.scrollLeft > room - 4
    }

    const move = (side) => {
      const item = row.children[0].getBoundingClientRect().width
      const count = Math.max(1, Math.floor(row.clientWidth / item))
      row.scrollBy({ left: side * count * item, behavior: calm.matches ? 'auto' : 'smooth' })
    }

    prev.addEventListener('click', () => move(-1))
    next.addEventListener('click', () => move(1))
    row.addEventListener('scroll', update, { passive: true })
    const watch = new ResizeObserver(update)
    watch.observe(row)
    watch.observe(row.children[0])
    update()
  })
}

/* Rings draw themselves once, when they come into view. */
const initRings = () => {
  const rings = document.querySelector('.rings')
  if (!rings || calm.matches) return

  rings.classList.add('is-waiting')
  new IntersectionObserver(([entry], observer) => {
    if (!entry.isIntersecting) return
    rings.classList.remove('is-waiting')
    observer.disconnect()
  }, { threshold: .4 }).observe(rings)
}

/* Blog: five titles at a time. A title opens its post beside the list.
   index.html?tag=Phones shows the posts with one tag. */
const PER_PAGE = 5

const initBlog = () => {
  const list = document.getElementById('blog-list')
  const controls = document.getElementById('blog-controls')
  const bar = document.getElementById('blog-tag')
  if (!list || !controls || !bar) return

  const items = [...list.children]
  const [prev, next] = controls.querySelectorAll('button')
  let shown = items
  let page = 0

  const draw = () => {
    const visible = shown.slice(page * PER_PAGE, (page + 1) * PER_PAGE)
    items.forEach((item) => { item.hidden = !visible.includes(item) })
    controls.hidden = shown.length <= PER_PAGE
    prev.disabled = page === 0
    next.disabled = (page + 1) * PER_PAGE >= shown.length
  }

  const open = (item) => Tab.getOrCreateInstance(item.querySelector('button')).show()

  const showTag = (tag) => {
    const found = items.filter((item) => item.dataset.tags.split(', ').includes(tag))
    shown = found.length ? found : items
    page = 0
    bar.hidden = !found.length
    bar.querySelector('b').textContent = tag
    draw()
    open(shown[0])
  }

  prev.addEventListener('click', () => { page -= 1; draw() })
  next.addEventListener('click', () => { page += 1; draw() })

  // Arrow keys can reach a title on the other page of the list.
  list.addEventListener('shown.bs.tab', (e) => {
    const item = e.target.closest('li')
    const place = shown.indexOf(item)
    if (!item.hidden || place < 0) return
    page = Math.floor(place / PER_PAGE)
    draw()
    e.target.focus()
  })

  // On a phone the post stands below the list, so go there after a tap.
  list.addEventListener('click', (e) => {
    const button = e.target.closest('[data-bs-target]')
    const posts = document.getElementById('blog-posts')
    if (!button || posts.getBoundingClientRect().top < window.innerHeight * .7) return
    posts.scrollIntoView({ behavior: calm.matches ? 'auto' : 'smooth' })
  })

  bar.querySelector('button').addEventListener('click', () => {
    history.replaceState(history.state, '', `${location.pathname}#blog-wrapper`)
    showTag('')
  })

  const tag = new URLSearchParams(location.search).get('tag')
  if (tag) showTag(tag)
  else draw()
}

/* Projects and articles are whole pages. On the start page they open in a window:
   the script reads the page and shows its #single-content. The back button of the
   browser closes the window again. */
const initWindow = () => {
  const box = document.getElementById('modal-window')
  if (!box) return

  const body = box.querySelector('.window-body')
  const dialog = Dialog.getOrCreateInstance(box)
  let job = 0

  const load = async (href) => {
    const mine = ++job
    body.innerHTML = '<p class="window-loading" role="status">Loading…</p>'
    try {
      const answer = await fetch(href)
      if (!answer.ok) throw new Error(String(answer.status))
      const page = new DOMParser().parseFromString(await answer.text(), 'text/html')
      if (mine !== job) return
      const content = page.getElementById('single-content')
      const title = content.querySelector('h1')
      const h2 = page.createElement('h2')
      h2.className = title.className
      h2.id = 'window-title'
      h2.tabIndex = -1
      h2.textContent = title.textContent
      title.replaceWith(h2)
      box.dataset.look = page.body.dataset.look
      body.replaceChildren(...content.childNodes)
      body.scrollTop = 0
      h2.focus({ preventScroll: true })
    } catch {
      if (mine === job) location.href = href
    }
  }

  const plainClick = (e) => !(e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button)

  document.addEventListener('click', (e) => {
    const link = e.target.closest('a[data-window]')
    if (!link || !plainClick(e)) return
    e.preventDefault()
    box.dataset.look = link.dataset.window
    history.pushState({ sweepWindow: true }, '')
    load(link.getAttribute('href'))
    dialog.show(link)
  })

  box.addEventListener('click', (e) => {
    const link = e.target.closest('a')
    if (!link || !plainClick(e)) return
    if (link.matches('.close-window')) {
      e.preventDefault()
      dialog.hide()
    } else if (link.matches('.prev-items, .next-items')) {
      e.preventDefault()
      load(link.getAttribute('href'))
    }
  })

  box.addEventListener('hidden.bs.dialog', () => {
    job += 1
    body.replaceChildren()
    if (history.state?.sweepWindow) history.back()
  })

  window.addEventListener('popstate', () => {
    if (box.open && !history.state?.sweepWindow) dialog.hide()
  })

  // After a reload there is no window, so the mark in the history has to go.
  if (history.state?.sweepWindow) history.replaceState(null, '')
}

/* Reply puts the name into the comment form and jumps there. */
const initReply = () => {
  document.addEventListener('click', (e) => {
    const button = e.target.closest('[data-reply]')
    if (!button) return
    const form = button.closest('#comments').querySelector('form')
    form.elements.subject.value = `Reply to ${button.dataset.reply}`
    form.scrollIntoView({ block: 'center', behavior: calm.matches ? 'auto' : 'smooth' })
    form.elements.name.focus({ preventScroll: true })
  })
}

onReady(() => {
  initDrawerAutoClose()
  initDemoForms()
  initYear()
  initStickyMenu()
  initActiveMenu()
  initHeroSwipe()
  initRows()
  initRings()
  initBlog()
  initWindow()
  initReply()
})
