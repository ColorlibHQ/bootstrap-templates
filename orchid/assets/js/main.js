/*!
 * Orchid: page scripts
 * One function per feature. A function does nothing on pages without its element.
 */

import { Carousel, Dialog } from 'bootstrap'
import { initBase, onReady } from './base.js'

const calm = window.matchMedia('(prefers-reduced-motion: reduce)')

/* The menu marks the section that is on the screen. */
const initSectionMarks = () => {
  const links = [...document.querySelectorAll('.main-nav a[href^="#"]')]
  if (links.length < 2) return

  const sections = links.map((link) => document.querySelector(link.hash))
  let waiting = false

  const mark = () => {
    waiting = false
    const line = window.innerHeight * .4
    const atEnd = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4
    let now = 0
    sections.forEach((section, i) => {
      if (section.getBoundingClientRect().top <= line) now = i
    })
    if (atEnd) now = links.length - 1
    links.forEach((link, i) => {
      if (i === now) link.setAttribute('aria-current', 'true')
      else link.removeAttribute('aria-current')
    })
  }

  window.addEventListener('scroll', () => {
    if (waiting) return
    waiting = true
    window.requestAnimationFrame(mark)
  }, { passive: true })
  mark()
}

/* The round arrow appears after the first screen. */
const initToTop = () => {
  const link = document.getElementById('toTop')
  if (!link) return
  const show = () => link.classList.toggle('is-on', window.scrollY > window.innerHeight)
  window.addEventListener('scroll', show, { passive: true })
  show()
}

/* Sliders that fade have no scroll area, so a swipe is read here. */
const initSwipe = () => {
  document.querySelectorAll('.carousel-fade').forEach((slider) => {
    let start = null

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

    slider.style.touchAction = 'pan-y'
  })
}

/* Work: filter and the button for the rest. "All" starts with six projects. */
const initWork = () => {
  const bar = document.getElementById('filter')
  const grid = document.getElementById('grid')
  const more = document.getElementById('moreWorks')
  if (!bar || !grid || !more) return

  const status = document.getElementById('filterStatus')
  const items = [...grid.children]
  let name = 'all'
  let open = false

  const show = () => {
    let count = 0
    items.forEach((item) => {
      item.hidden = name === 'all'
        ? !open && item.hasAttribute('data-extra')
        : !item.dataset.group.split(' ').includes(name)
      if (!item.hidden) count += 1
    })
    bar.querySelectorAll('button').forEach((button) => {
      button.setAttribute('aria-pressed', String(button.dataset.filter === name))
    })
    more.hidden = name !== 'all' || open
    return count
  }

  bar.addEventListener('click', (e) => {
    const button = e.target.closest('button')
    if (!button) return
    name = button.dataset.filter
    status.textContent = `${show()} projects shown`
  })

  more.addEventListener('click', () => {
    open = true
    status.textContent = `${show()} projects shown`
    items.find((item) => item.hasAttribute('data-extra'))?.querySelector('button').focus()
  })

  show()
}

/* Buttons with data-ask open the message form and fill in the subject. */
const initAsk = () => {
  const form = document.getElementById('feedModal')
  if (!form) return

  document.querySelectorAll('[data-ask]').forEach((button) => {
    button.addEventListener('click', () => {
      const openNow = button.closest('dialog')
      const open = () => {
        form.querySelector('[name="subject"]').value = button.dataset.ask
        Dialog.getOrCreateInstance(form).show(button)
      }
      if (!openNow) {
        open()
        return
      }
      openNow.addEventListener('hidden.bs.dialog', open, { once: true })
      Dialog.getOrCreateInstance(openNow).hide()
    })
  })
}

/* Numbers count up once. The HTML holds the final number. */
const initCounters = () => {
  const box = document.getElementById('countUp')
  if (!box || calm.matches) return

  const DURATION = 1400
  const numbers = [...box.querySelectorAll('[data-count]')].map((el) => ({
    el, text: el.textContent, end: Number(el.textContent.replace(/\D/g, '')),
  }))

  const run = () => {
    const start = performance.now()
    const step = (now) => {
      const part = Math.min(1, (now - start) / DURATION)
      const eased = 1 - (1 - part) ** 3
      numbers.forEach(({ el, text, end }) => {
        el.textContent = part < 1 ? Math.round(end * eased).toLocaleString('en-US') : text
      })
      if (part < 1) window.requestAnimationFrame(step)
    }
    window.requestAnimationFrame(step)
  }

  const observer = new IntersectionObserver(([entry]) => {
    if (!entry.isIntersecting) return
    observer.disconnect()
    run()
  }, { threshold: .4 })
  observer.observe(box)
}

/* Blog: search, categories, months, tags and pages, all through the address. */
const initBlog = () => {
  const list = document.getElementById('posts')
  if (!list) return

  const PER_PAGE = 3
  const posts = [...list.querySelectorAll('.post')]
  const pager = document.getElementById('pager')
  const status = document.getElementById('blogStatus')
  const params = new URLSearchParams(location.search)
  const query = (params.get('q') ?? '').trim()
  const category = params.get('category')
  const month = params.get('month')
  const tag = params.get('tag')

  const found = posts.filter((post) => (
    (!query || query.toLowerCase().split(/\s+/).every((word) => post.textContent.toLowerCase().includes(word)))
    && (!category || post.dataset.category.split(',').includes(category))
    && (!month || post.dataset.month === month)
    && (!tag || post.dataset.tags.split(',').includes(tag))
  ))

  const pages = Math.max(1, Math.ceil(found.length / PER_PAGE))
  const hashPost = found.findIndex((post) => `#${post.id}` === location.hash)
  const asked = hashPost >= 0 ? Math.floor(hashPost / PER_PAGE) + 1 : Number(params.get('page')) || 1
  const page = Math.min(pages, Math.max(1, asked))

  const shown = found.slice((page - 1) * PER_PAGE, page * PER_PAGE)
  posts.forEach((post) => { post.hidden = !shown.includes(post) })
  if (hashPost >= 0) found[hashPost].scrollIntoView()
  // A link to a post on another page of the list: build the list again for it.
  window.addEventListener('hashchange', () => {
    if (posts.some((post) => post.hidden && `#${post.id}` === location.hash)) location.reload()
  })

  const search = document.querySelector('.search input[name="q"]')
  if (search) search.value = query

  if (query || category || month || tag) {
    const monthName = month && document.querySelector(`.sidebar a[href="blog.html?month=${CSS.escape(month)}"]`)?.textContent
    const label = query ? `for “${query}”` : `in “${category ?? tag ?? monthName ?? month}”`
    const count = found.length === 1 ? '1 post' : `${found.length} posts`
    status.textContent = `${count} ${label}. `
    const all = document.createElement('a')
    all.href = 'blog.html'
    all.textContent = 'Show all posts'
    status.append(all)
    status.hidden = false

    document.querySelectorAll('.sidebar .widget-list a, .sidebar .tags a').forEach((link) => {
      const own = new URL(link.href).searchParams
      const same = ['category', 'month', 'tag'].some((key) => own.has(key) && own.get(key) === params.get(key))
      if (same) link.setAttribute('aria-current', 'true')
    })
  }

  const address = (number) => {
    const next = new URLSearchParams(params)
    if (number === 1) next.delete('page')
    else next.set('page', number)
    return `blog.html${next.size ? `?${next}` : ''}`
  }

  const step = (link, number) => {
    if (number < 1 || number > pages) return
    link.removeAttribute('aria-disabled')
    link.removeAttribute('role')
    link.href = address(number)
  }

  step(pager.querySelector('.prev'), page - 1)
  step(pager.querySelector('.next'), page + 1)
  pager.querySelector('.pager-pages').replaceChildren(...Array.from({ length: pages }, (_, i) => {
    const link = document.createElement('a')
    link.href = address(i + 1)
    link.textContent = i + 1
    link.setAttribute('aria-label', `Page ${i + 1} of ${pages}`)
    if (i + 1 === page) link.setAttribute('aria-current', 'page')
    return link
  }))
  pager.hidden = pages < 2
}

/* "Read More" opens the rest of a post in place. */
const initReadMore = () => {
  document.querySelectorAll('[data-more]').forEach((button) => {
    const rest = document.getElementById(button.dataset.more)
    if (!rest) return
    const title = button.closest('.post')?.querySelector('h2')?.textContent ?? ''
    const name = (text) => {
      button.textContent = text
      button.setAttribute('aria-label', `${text}: ${title}`)
    }
    rest.hidden = true
    button.hidden = false
    button.setAttribute('aria-controls', rest.id)
    button.setAttribute('aria-expanded', 'false')
    name('Read More')
    button.addEventListener('click', () => {
      rest.hidden = !rest.hidden
      button.setAttribute('aria-expanded', String(!rest.hidden))
      name(rest.hidden ? 'Read More' : 'Read Less')
    })
  })
}

/* Sidebar photos in large. Buttons and arrow keys move, Esc closes. */
const initPhotos = () => {
  const links = [...document.querySelectorAll('[data-photo]')]
  const box = document.getElementById('photoDialog')
  if (!links.length || !box) return

  const image = box.querySelector('.dialog-body img')
  const caption = box.querySelector('.photo-bar p')
  let current = 0

  const go = (index) => {
    current = (index + links.length) % links.length
    image.src = links[current].href
    image.alt = links[current].dataset.photo
    caption.textContent = `${links[current].dataset.photo} (${current + 1}\u00a0of\u00a0${links.length})`
  }

  links.forEach((link, i) => link.addEventListener('click', (e) => {
    if (e.ctrlKey || e.metaKey) return
    e.preventDefault()
    go(i)
    Dialog.getOrCreateInstance(box).show(link)
  }))
  box.querySelectorAll('[data-step]').forEach((button) => {
    button.addEventListener('click', () => go(current + Number(button.dataset.step)))
  })
  box.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') go(current - 1)
    if (e.key === 'ArrowRight') go(current + 1)
  })
}

/* Comments: "Reply" puts the name into the comment field. */
const initReplies = () => {
  const field = document.getElementById('exampleInputMessage')
  if (!field) return
  document.querySelectorAll('.reply').forEach((button) => {
    button.addEventListener('click', () => {
      field.value = `@${button.dataset.name} `
      field.focus()
    })
  })
}

onReady(() => {
  initBase()
  initSectionMarks()
  initToTop()
  initSwipe()
  initWork()
  initAsk()
  initCounters()
  initReadMore()
  initBlog()
  initPhotos()
  initReplies()
})
