/*!
 * Transportation: page scripts
 * One function per feature. A function does nothing on pages without its element.
 */

import { Carousel, Dialog, Drawer, Menu, Tab } from 'bootstrap'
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

/* index.html#trackable opens the tab with that id. */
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

/* Partner logos: a row that scrolls. The arrows move it by one screenful. */
const initPartners = () => {
  const box = document.getElementById('partner-carousel')
  if (!box) return

  const track = box.querySelector('.partner-track')
  const prev = box.querySelector('.prev')
  const next = box.querySelector('.next')

  const mark = () => {
    prev.disabled = track.scrollLeft < 4
    next.disabled = track.scrollLeft > track.scrollWidth - track.clientWidth - 4
  }

  const move = (way) => track.scrollBy({ left: way * track.clientWidth, behavior: calm.matches ? 'auto' : 'smooth' })
  prev.addEventListener('click', () => move(-1))
  next.addEventListener('click', () => move(1))
  track.addEventListener('scroll', mark, { passive: true })
  window.addEventListener('resize', mark)
  mark()
}

/* Counters run up once, when they come into view. */
const initCounters = () => {
  const numbers = document.querySelectorAll('[data-count]')
  if (!numbers.length || calm.matches) return

  const run = (el) => {
    const end = Number(el.dataset.count)
    const begin = performance.now()
    const step = (time) => {
      const part = Math.min(1, (time - begin) / 1100)
      el.textContent = Math.round(end * (1 - (1 - part) ** 3)).toLocaleString('en-US')
      if (part < 1) requestAnimationFrame(step)
    }
    requestAnimationFrame(step)
  }

  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return
      observer.unobserve(entry.target)
      run(entry.target)
    })
  }, { threshold: .6 })
  numbers.forEach((el) => observer.observe(el))
}

/* Search in the header: reads the pages of the menu once and looks for all words. */
const initSiteSearch = () => {
  const box = document.getElementById('search')
  if (!box) return

  const form = box.querySelector('form')
  const input = box.querySelector('input')
  const results = box.querySelector('.search-results')
  let pages = null

  const load = () => {
    const links = [...document.querySelectorAll('#sideDrawer .drawer-nav a, .footer-links a, .legal-links a')]
    const files = [...new Set([...links.map((link) => link.getAttribute('href').split('#')[0]), 'about-member.html', 'job-post.html'])]
    return Promise.all(files.map(async (file) => {
      try {
        const answer = await fetch(file)
        const page = new DOMParser().parseFromString(await answer.text(), 'text/html')
        const main = page.querySelector('main')
        main.querySelectorAll('svg, script, .side, .blog-side, .visually-hidden').forEach((el) => el.remove())
        // innerText needs a visible page, so put a space between the blocks by hand.
        const words = []
        const walker = document.createTreeWalker(main, NodeFilter.SHOW_TEXT)
        while (walker.nextNode()) words.push(walker.currentNode.data)
        return { file, title: page.title, text: words.join(' ').replace(/\s+/g, ' ').trim() }
      } catch { return null }
    })).then((list) => list.filter(Boolean))
  }

  const show = async () => {
    const words = input.value.trim().toLowerCase().split(/\s+/).filter((word) => word.length > 1)
    if (!words.length) { results.replaceChildren(); return }
    pages ??= load()
    const asked = input.value
    const found = (await pages).filter((page) => words.every((word) => `${page.title} ${page.text}`.toLowerCase().includes(word)))
    if (asked !== input.value) return

    const info = document.createElement('p')
    info.textContent = found.length ? `${found.length} ${found.length === 1 ? 'page' : 'pages'} found` : 'No page has these words. Try a shorter one.'
    const list = document.createElement('ul')
    found.forEach((page) => {
      const at = Math.max(0, page.text.toLowerCase().indexOf(words[0]) - 50)
      const link = document.createElement('a')
      link.href = page.file
      const head = document.createElement('b')
      head.textContent = page.title
      const part = document.createElement('small')
      part.textContent = `${at ? '… ' : ''}${page.text.slice(at ? page.text.indexOf(' ', at) + 1 : 0, at + 150)} …`
      link.append(head, part)
      const item = document.createElement('li')
      item.append(link)
      list.append(item)
    })
    results.replaceChildren(info, list)
  }

  let timer = 0
  input.addEventListener('input', () => { window.clearTimeout(timer); timer = window.setTimeout(show, 180) })
  form.addEventListener('submit', (e) => { e.preventDefault(); show() })
  box.addEventListener('shown.bs.dialog', () => input.focus())
}

/* contact.html?language=Spanish and contact.html?job=planner fill in the first words. */
const initContactWish = () => {
  const form = document.getElementById('mainContact')
  if (!form) return

  const asked = new URLSearchParams(location.search)
  const jobs = {
    director: 'Director of Logistics and Distribution',
    'us-head': 'Head of US Distribution and Logistics',
    planner: 'Planner/Shipping Specialist',
    manager: 'Logistics Manager',
  }
  const language = asked.get('language')
  const job = jobs[asked.get('job')]
  if (['French', 'Spanish', 'Bengali'].includes(language)) form.elements.message.value = `Please answer in ${language}.\n`
  if (job) form.elements.subject.value = `Application: ${job}`
}

/* The drawer holds the menu on small screens. A link inside it closes it. */
const initDrawerLinks = () => {
  const drawer = document.getElementById('sideDrawer')
  drawer?.addEventListener('click', (e) => {
    if (e.target.closest('a[href]')) Drawer.getOrCreateInstance(drawer).hide()
  })
}

/* index.html#quote opens the form for a rate. */
const initQuoteFromHash = () => {
  const open = () => {
    if (location.hash === '#quote') Dialog.getOrCreateInstance(document.getElementById('quoteModal')).show()
  }
  open()
  window.addEventListener('hashchange', open)
}

/* The heart under a post. The browser remembers it on this device. */
const initLikes = () => {
  document.querySelectorAll('[data-like]').forEach((button) => {
    const key = `like-${button.dataset.like}`
    const number = button.querySelector('span')
    const base = Number(number.textContent)
    const show = (on) => {
      button.setAttribute('aria-pressed', String(on))
      number.textContent = on ? base + 1 : base
    }
    const read = () => { try { return localStorage.getItem(key) === '1' } catch { return false } }
    show(read())
    button.addEventListener('click', () => {
      const on = button.getAttribute('aria-pressed') !== 'true'
      try { on ? localStorage.setItem(key, '1') : localStorage.removeItem(key) } catch { /* for this page only */ }
      show(on)
    })
  })
}

/* Large view of the pictures. Arrow keys, buttons and swipe move, Esc closes. */
const initLightbox = () => {
  if (!document.querySelector('[data-lightbox]')) return

  const icon = (path) => `<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="${path}"/></svg>`
  const box = document.createElement('dialog')
  box.className = 'lightbox'
  box.setAttribute('aria-label', 'Large picture')
  box.innerHTML = `
    <figure><figcaption aria-live="polite"></figcaption></figure>
    <button type="button" class="lb-prev" aria-label="Previous picture">${icon('m15 6-6 6 6 6')}</button>
    <button type="button" class="lb-next" aria-label="Next picture">${icon('m9 6 6 6-6 6')}</button>
    <button type="button" class="lb-close" aria-label="Close">${icon('M18 6 6 18M6 6l12 12')}</button>`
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
    image.alt = link.closest('.shot, li')?.querySelector('img')?.alt ?? ''
    caption.textContent = `${link.dataset.lightbox} (${current + 1} of ${links.length})`
  }

  document.addEventListener('click', (e) => {
    const link = e.target.closest('[data-lightbox]')
    if (!link || e.ctrlKey || e.metaKey) return
    e.preventDefault()
    const group = link.closest('.overview-shots, ul') ?? document
    links = [...group.querySelectorAll('[data-lightbox]')]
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

/* One page, several entries: about-member.html#bryan-soto, job-post.html#planner. */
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

  const PER_PAGE = 7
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

  const search = document.querySelector('.blog-search input')
  if (search) search.value = query

  if (query || category || month || tag) {
    const label = query ? `for “${query}”` : `in “${category ?? tag ?? document.querySelector(`[data-month-link="${CSS.escape(month)}"]`)?.textContent ?? month}”`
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
  pager.hidden = !found.length
}

/* "Continue reading" opens the rest of a short post in place. */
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
      button.textContent = rest.hidden ? 'Continue reading' : 'Show less'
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

onReady(() => {
  initBase()
  initHoverMenus()
  initSwipe()
  initTabFromHash()
  initPartners()
  initCounters()
  initSiteSearch()
  initContactWish()
  initDrawerLinks()
  initQuoteFromHash()
  initLikes()
  initLightbox()
  initEntries()
  initReadMore()
  initBlog()
  initReplies()
})
