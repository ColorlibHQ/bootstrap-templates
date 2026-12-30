/*!
 * Primex: page scripts
 * One function per feature. A function does nothing on pages without its element.
 */

import { Carousel, Menu, Tab } from 'bootstrap'
import { initBase, onReady } from './base.js'

/* aria-current needs a value: an empty one counts as false. */
const markCurrent = (el, on) => (on ? el.setAttribute('aria-current', 'true') : el.removeAttribute('aria-current'))

const calm = window.matchMedia('(prefers-reduced-motion: reduce)')

/* Menus open on hover with a mouse. Click, touch and keyboard are Bootstrap's own. */
const initHoverMenus = () => {
  if (!window.matchMedia('(hover: hover) and (pointer: fine)').matches) return

  document.querySelectorAll('.main-nav > li:has(.menu)').forEach((item) => {
    const button = item.querySelector('[data-bs-toggle="menu"]')
    const menu = Menu.getOrCreateInstance(button)
    let byHover = false
    let timer = 0

    item.addEventListener('pointerenter', (e) => {
      if (e.pointerType !== 'mouse') return
      window.clearTimeout(timer)
      if (button.classList.contains('show')) return
      byHover = true
      menu.show()
    })

    item.addEventListener('pointerleave', (e) => {
      if (e.pointerType !== 'mouse') return
      byHover = false
      timer = window.setTimeout(() => menu.hide(), 160)
    })

    // A mouse click on a menu that hover has opened must not close it. Keyboard clicks have detail 0.
    // Bootstrap listens on document while the event travels down, so this has to be one level higher.
    window.addEventListener('click', (e) => {
      if (!byHover || e.detail === 0 || !button.contains(e.target)) return
      e.preventDefault()
      e.stopPropagation()
    }, true)
  })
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

/* Rings draw themselves once, when they come into view. */
const initRings = () => {
  const groups = document.querySelectorAll('.rings')
  if (!groups.length || calm.matches) return

  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return
      entry.target.classList.add('is-seen')
      observer.unobserve(entry.target)
    })
  }, { threshold: .3 })

  groups.forEach((group) => {
    group.classList.add('js-rings')
    observer.observe(group)
  })
}

/* index.html#skills opens the tab with that id. */
const initTabFromHash = () => {
  const open = () => {
    if (!location.hash) return
    const button = document.querySelector(`[data-bs-toggle="tab"][data-bs-target="#${CSS.escape(location.hash.slice(1))}"]`)
    if (!button) return
    Tab.getOrCreateInstance(button).show()
    button.closest('section')?.scrollIntoView()
  }
  open()
  window.addEventListener('hashchange', open)
}

/* Portfolio: filter pills. The choice stays in the address (?filter=stock). */
const initPortfolioFilter = () => {
  const bar = document.getElementById('filter')
  const grid = document.getElementById('grid')
  if (!bar || !grid) return

  const buttons = [...bar.querySelectorAll('button')]
  const status = document.getElementById('filterStatus')

  const show = (name) => {
    buttons.forEach((button) => button.setAttribute('aria-pressed', String(button.dataset.filter === name)))
    let count = 0
    grid.querySelectorAll('li').forEach((item) => {
      item.hidden = name !== 'all' && item.dataset.group !== name
      if (!item.hidden) count += 1
    })
    if (status) status.textContent = `${count} projects shown`
  }

  bar.addEventListener('click', (e) => {
    const button = e.target.closest('button')
    if (!button) return
    const name = button.dataset.filter
    const address = new URL(location.href)
    if (name === 'all') address.searchParams.delete('filter')
    else address.searchParams.set('filter', name)
    history.replaceState(null, '', address)
    show(name)
  })

  const wanted = new URLSearchParams(location.search).get('filter')
  if (buttons.some((button) => button.dataset.filter === wanted)) show(wanted)
}

/* Large view of the pictures. Arrow keys, buttons and swipe move, Esc closes. */
const initLightbox = () => {
  if (!document.querySelector('[data-lightbox]')) return

  const icon = (path) => `<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="${path}"/></svg>`
  const box = document.createElement('dialog')
  box.className = 'lightbox'
  box.setAttribute('aria-label', 'Large picture')
  box.innerHTML = `
    <figure><figcaption aria-live="polite"></figcaption></figure>
    <button type="button" class="lb-prev" aria-label="Previous picture">${icon('M11.400 1.600 5 8l6.400 6.400-1.100 1.100L2.800 8 10.300.500z')}</button>
    <button type="button" class="lb-next" aria-label="Next picture">${icon('M4.600 1.600 11 8l-6.400 6.400 1.100 1.100L13.200 8 5.700.500z')}</button>
    <button type="button" class="lb-close" aria-label="Close">${icon('m8 6.900 5-5L14.100 3l-5 5 5 5-1.100 1.100-5-5-5 5L1.900 13l5-5-5-5L3 1.900z')}</button>`
  document.body.append(box)

  const image = new Image()
  const caption = box.querySelector('figcaption')
  let links = []
  let current = 0
  let startX = null

  const go = (index) => {
    current = (index + links.length) % links.length
    const link = links[current]
    image.src = link.href
    image.alt = link.closest('.single-portfolio')?.querySelector('img')?.alt ?? ''
    caption.textContent = `${link.dataset.lightbox} (${current + 1} of ${links.length})`
  }

  document.addEventListener('click', (e) => {
    const link = e.target.closest('[data-lightbox]')
    if (!link || e.ctrlKey || e.metaKey) return
    e.preventDefault()
    const group = link.closest('ul') ?? document
    links = [...group.querySelectorAll('li:not([hidden]) [data-lightbox]')]
    if (!links.length) links = [link]
    caption.before(image)
    go(links.indexOf(link))
    document.documentElement.style.overflow = 'hidden'
    box.showModal()
    box.querySelector('.lb-close').focus()
  })

  box.querySelector('.lb-prev').addEventListener('click', () => go(current - 1))
  box.querySelector('.lb-next').addEventListener('click', () => go(current + 1))
  box.querySelector('.lb-close').addEventListener('click', () => box.close())
  box.addEventListener('click', (e) => { if (e.target.matches('figure, dialog')) box.close() })
  box.addEventListener('close', () => { document.documentElement.style.overflow = '' })
  box.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') go(current - 1)
    if (e.key === 'ArrowRight') go(current + 1)
  })
  box.addEventListener('pointerdown', (e) => { startX = e.pointerType === 'mouse' ? null : e.clientX })
  box.addEventListener('pointerup', (e) => {
    if (startX === null) return
    const way = e.clientX - startX
    startX = null
    if (Math.abs(way) > 45) go(current + (way < 0 ? 1 : -1))
  })
}

/* Related projects: one pill per screenful. Without this script the row scrolls. */
const initRelatedProjects = () => {
  const track = document.querySelector('.related-track')
  const pills = document.querySelector('.related .pills')
  if (!track || !pills) return

  const items = [...track.children]
  const perView = () => Math.max(1, Math.round(track.clientWidth / items[0].offsetWidth))

  const mark = () => {
    const end = track.scrollLeft >= track.scrollWidth - track.clientWidth - 4
    const page = end ? pills.children.length - 1 : Math.round(track.scrollLeft / track.clientWidth)
    ;[...pills.children].forEach((pill, i) => {
      pill.classList.toggle('active', i === page)
      markCurrent(pill, i === page)
    })
  }

  const build = () => {
    const pages = Math.ceil(items.length / perView())
    if (pills.children.length !== pages) {
      pills.replaceChildren(...Array.from({ length: pages }, (_, i) => {
        const pill = document.createElement('button')
        pill.type = 'button'
        pill.setAttribute('aria-label', `Projects, part ${i + 1} of ${pages}`)
        pill.addEventListener('click', () => {
          const first = items[i * perView()]
          track.scrollTo({ left: first.offsetLeft - items[0].offsetLeft, behavior: calm.matches ? 'auto' : 'smooth' })
        })
        return pill
      }))
    }
    mark()
  }

  build()
  track.addEventListener('scroll', mark, { passive: true })
  window.addEventListener('resize', build)
}

/* One page, several entries: about-me.html#bryan-soto, job-page.html#web-developer. */
const initEntries = () => {
  const root = document.querySelector('[data-entries]')
  if (!root) return

  const entries = [...root.querySelectorAll(':scope > article')]
  const crumb = document.querySelector('.crumbs [aria-current]')

  const show = (scroll) => {
    const entry = entries.find((item) => item.id === location.hash.slice(1)) ?? entries[0]
    entries.forEach((item) => { item.hidden = item !== entry })
    document.querySelectorAll('[data-entry-link]').forEach((link) => {
      markCurrent(link, link.hash === `#${entry.id}`)
    })
    if (crumb) crumb.textContent = entry.dataset.title
    if (scroll) {
      window.scrollTo({ top: 0 })
      const heading = entry.querySelector('h2')
      heading.tabIndex = -1
      heading.focus({ preventScroll: true })
    }
  }

  show(false)
  window.addEventListener('hashchange', () => show(true))
}

/* Blog: search, categories, months, tags and pages, all through the address. */
const initBlog = () => {
  const list = document.getElementById('posts')
  if (!list) return

  const PER_PAGE = 5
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
    && (!category || post.dataset.category === category)
    && (!month || post.dataset.month === month)
    && (!tag || post.dataset.tags.split(',').includes(tag))
  ))

  const pages = Math.max(1, Math.ceil(found.length / PER_PAGE))
  const hashPost = found.findIndex((post) => `#${post.id}` === location.hash)
  const asked = hashPost >= 0 ? Math.floor(hashPost / PER_PAGE) + 1 : Number(params.get('page')) || 1
  const page = Math.min(pages, Math.max(1, asked))

  posts.forEach((post) => {
    const place = found.indexOf(post)
    post.hidden = place < (page - 1) * PER_PAGE || place >= page * PER_PAGE
  })
  if (hashPost >= 0) found[hashPost].scrollIntoView()
  // A link to a post on another page of the list: build the list again for it.
  window.addEventListener('hashchange', () => {
    if (posts.some((post) => post.hidden && `#${post.id}` === location.hash)) location.reload()
  })

  const search = document.querySelector('.search input[name="q"]')
  if (search) search.value = query

  if (query || category || month || tag) {
    const label = query ? `for “${query}”` : `in “${category ?? tag ?? document.querySelector(`[data-month="${CSS.escape(month)}"] span`)?.textContent ?? month}”`
    const count = found.length === 1 ? '1 post' : `${found.length} posts`
    status.textContent = `${count} ${label}. `
    const all = document.createElement('a')
    all.href = 'blog.html'
    all.textContent = 'Show all posts'
    status.append(all)
    status.hidden = false
  }

  const address = (number) => {
    const next = new URLSearchParams(params)
    if (number === 1) next.delete('page')
    else next.set('page', number)
    return `blog.html${next.size ? `?${next}` : ''}`
  }

  const step = (link, number) => {
    const off = number < 1 || number > pages
    link.removeAttribute('aria-disabled')
    if (off) {
      link.setAttribute('aria-disabled', 'true')
      link.removeAttribute('href')
    } else {
      link.href = address(number)
    }
  }

  step(pager.querySelector('.prev'), page - 1)
  step(pager.querySelector('.next'), page + 1)
  pager.querySelector('.pager-pages').replaceChildren(...Array.from({ length: pages }, (_, i) => {
    const link = document.createElement('a')
    link.href = address(i + 1)
    link.textContent = i + 1
    link.setAttribute('aria-label', `Page ${i + 1}`)
    if (i + 1 === page) link.setAttribute('aria-current', 'page')
    return link
  }))
  pager.querySelector('p').textContent = `Page ${page} of ${pages}`
  pager.hidden = !found.length
}

/* "Read More" opens the rest of a short post in place. */
const initReadMore = () => {
  document.querySelectorAll('[data-more]').forEach((button) => {
    const rest = document.getElementById(button.dataset.more)
    if (!rest) return
    rest.hidden = true
    button.hidden = false
    button.setAttribute('aria-controls', rest.id)
    button.setAttribute('aria-expanded', 'false')
    button.addEventListener('click', () => {
      rest.hidden = !rest.hidden
      button.setAttribute('aria-expanded', String(!rest.hidden))
      button.textContent = rest.hidden ? 'Read More' : 'Read Less'
    })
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

/* Questions: search and topics. A search opens the answers it finds. */
const initQuestions = () => {
  const form = document.getElementById('faqSearch')
  const list = document.getElementById('accordion')
  if (!form || !list) return

  const items = [...list.querySelectorAll('.accordion-item')]
  const topics = [...document.querySelectorAll('[data-topic-button]')]
  const status = document.getElementById('faqStatus')
  const input = form.querySelector('input')
  let topic = 'all'

  const show = (open) => {
    const words = input.value.trim().toLowerCase().split(/\s+/).filter(Boolean)
    let count = 0
    items.forEach((item) => {
      const fits = (topic === 'all' || item.dataset.topic === topic)
        && words.every((word) => item.textContent.toLowerCase().includes(word))
      item.hidden = !fits
      if (fits && open && words.length && !count) item.open = true
      if (fits) count += 1
    })
    topics.forEach((button) => button.setAttribute('aria-pressed', String(button.dataset.topicButton === topic)))
    status.textContent = count
      ? `${count} of ${items.length} questions shown.`
      : 'No question has these words. Try one word, or write to us on the contact page.'
    status.hidden = topic === 'all' && !words.length
  }

  form.addEventListener('submit', (e) => { e.preventDefault(); show(true) })
  input.addEventListener('input', () => show(false))
  topics.forEach((button) => button.addEventListener('click', () => {
    topic = button.dataset.topicButton
    show(false)
  }))

  const asked = new URLSearchParams(location.search).get('topic')
  if (topics.some((button) => button.dataset.topicButton === asked)) {
    topic = asked
    show(false)
  }
}

onReady(() => {
  initBase()
  initHoverMenus()
  initSwipe()
  initRings()
  initTabFromHash()
  initPortfolioFilter()
  initLightbox()
  initRelatedProjects()
  initEntries()
  initReadMore()
  initBlog()
  initReplies()
  initQuestions()
})
