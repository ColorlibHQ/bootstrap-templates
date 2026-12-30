/*!
 * Unship: page scripts
 * One function per feature. A function does nothing on pages without its element.
 */

import { Carousel, Menu } from 'bootstrap'
import { initBase, onReady } from './base.js'
import languageWords from './languages.js'
import searchIndex from './search-index.js'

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

/* Large view of the pictures. Arrow keys, buttons and swipe move, Esc closes. */
const initLightbox = () => {
  if (!document.querySelector('[data-lightbox]')) return

  const icon = (path) => `<svg class="icon" viewBox="0 0 16 16" aria-hidden="true"><path d="${path}"/></svg>`
  const box = document.createElement('dialog')
  box.className = 'lightbox'
  box.setAttribute('aria-label', 'Large picture')
  box.innerHTML = `
    <figure><figcaption aria-live="polite"></figcaption></figure>
    <button type="button" class="lb-prev" aria-label="Previous picture">${icon('M11.4 1.6 5 8l6.4 6.4-1.1 1.1L2.8 8 10.3.5z')}</button>
    <button type="button" class="lb-next" aria-label="Next picture">${icon('M4.6 1.6 11 8l-6.4 6.4 1.1 1.1L13.2 8 5.7.5z')}</button>
    <button type="button" class="lb-close" aria-label="Close">${icon('m8 6.9 5-5L14.1 3l-5 5 5 5-1.1 1.1-5-5-5 5L1.9 13l5-5-5-5L3 1.9z')}</button>`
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
    image.alt = link.querySelector('img')?.alt ?? ''
    caption.textContent = `${link.dataset.lightbox} (${current + 1} of ${links.length})`
  }

  document.addEventListener('click', (e) => {
    const link = e.target.closest('[data-lightbox]')
    if (!link || e.ctrlKey || e.metaKey) return
    e.preventDefault()
    links = [...(link.closest('.carousel, ul') ?? document).querySelectorAll('[data-lightbox]')]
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

/* One page, several entries: service-single.html#trucking, blog-single.html#night-shift.
   Returns nothing; `after` runs each time another entry is shown. */
const initEntries = (after) => {
  const root = document.querySelector('[data-entries]')
  if (!root) return

  const entries = [...root.querySelectorAll(':scope > article')]
  const title = document.querySelector('.page-title-section h1')
  const crumb = document.querySelector('.crumbs [aria-current]')
  const pageTitle = document.title

  const show = (scroll) => {
    const entry = entries.find((item) => item.id === location.hash.slice(1)) ?? entries[0]
    entries.forEach((item) => { item.hidden = item !== entry })

    document.querySelectorAll('[data-entry-link]').forEach((link) => {
      markCurrent(link, link.hash === `#${entry.id}`)
    })

    if (!('keepTitle' in root.dataset)) {
      title.textContent = entry.dataset.title
      crumb.textContent = entry.dataset.title
    }
    document.title = entry === entries[0] ? pageTitle : `${entry.dataset.title} | Unship`

    // Three related posts, never the open one
    let shown = 0
    document.querySelectorAll('[data-related]').forEach((item) => {
      item.hidden = item.dataset.related === entry.id || shown === 3
      if (!item.hidden) shown += 1
    })

    let comments = false
    document.querySelectorAll('[data-comments]').forEach((list) => {
      list.hidden = list.dataset.comments !== entry.id
      if (!list.hidden) comments = true
    })
    const none = document.querySelector('.no-comments')
    if (none) none.hidden = comments

    after()

    if (scroll) {
      window.scrollTo({ top: 0, behavior: 'instant' })
      const heading = entry.querySelector('h2')
      heading.tabIndex = -1
      heading.focus({ preventScroll: true })
    }
  }

  show(false)
  if (entries.some((entry) => `#${entry.id}` === location.hash)) window.scrollTo({ top: 0, behavior: 'instant' })
  window.addEventListener('hashchange', () => {
    if (!location.hash || entries.some((entry) => `#${entry.id}` === location.hash)) show(true)
  })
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
  const page = Math.min(pages, Math.max(1, Number(params.get('page')) || 1))

  list.replaceChildren(...found.slice((page - 1) * PER_PAGE, page * PER_PAGE))

  document.getElementById('blogSearch').value = query

  if (query || category || month || tag) {
    const link = month && [...document.querySelectorAll('.link-list a')].find((a) => a.search === `?month=${month}`)
    const label = query ? `for “${query}”` : `in “${category ?? tag ?? (link?.textContent.trim() || month)}”`
    const count = found.length === 1 ? '1 post' : `${found.length} posts`
    const all = document.createElement('a')
    all.href = 'blog.html'
    all.textContent = 'Show all posts'
    status.replaceChildren(`${count} ${label}. `, all)
    status.hidden = false
  }

  const address = (number) => {
    const next = new URLSearchParams(params)
    if (number === 1) next.delete('page')
    else next.set('page', number)
    return `blog.html${next.size ? `?${next}` : ''}`
  }

  const step = (link, number) => {
    if (number < 1 || number > pages) {
      link.setAttribute('aria-disabled', 'true')
      link.removeAttribute('href')
    } else {
      link.removeAttribute('aria-disabled')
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
  pager.hidden = pages < 2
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

/* Search over all pages. The words stand in search-index.js. */
const initSearch = () => {
  const dialog = document.getElementById('search')
  const open = document.getElementById('searchOpen')
  if (!dialog || !open) return

  const field = dialog.querySelector('input')
  const status = document.getElementById('searchStatus')
  const results = document.getElementById('searchResults')

  const show = () => {
    const words = field.value.trim().toLowerCase().split(/\s+/).filter(Boolean)
    if (!words.length) {
      results.replaceChildren()
      status.textContent = ''
      return
    }

    const inTitle = (entry) => words.every((word) => entry.title.toLowerCase().includes(word))
    const found = searchIndex
      .filter((entry) => words.every((word) => `${entry.title} ${entry.text}`.toLowerCase().includes(word)))
      .sort((a, b) => inTitle(b) - inTitle(a))
      .slice(0, 6)

    results.replaceChildren(...found.map((entry) => {
      const item = document.createElement('li')
      const link = document.createElement('a')
      const title = document.createElement('strong')
      title.textContent = entry.title
      link.href = entry.url
      link.append(title, entry.text)
      item.append(link)
      return item
    }))
    status.textContent = found.length
      ? `${found.length} ${found.length === 1 ? 'result' : 'results'}`
      : 'Nothing found. Try one word, such as “storage” or “customs”.'
  }

  open.addEventListener('click', () => {
    document.documentElement.style.overflow = 'hidden'
    dialog.showModal()
    field.focus()
  })
  field.addEventListener('input', show)
  dialog.querySelector('form').addEventListener('submit', (e) => {
    e.preventDefault()
    show()
    results.querySelector('a')?.focus()
  })
  dialog.addEventListener('click', (e) => {
    if (e.target === dialog || e.target.closest('.search-close, a')) dialog.close()
  })
  dialog.addEventListener('close', () => {
    document.documentElement.style.overflow = ''
    field.value = ''
    show()
  })
}

/* The film on the page of the single service plays only after a click. */
const initFilm = () => {
  const film = document.getElementById('bgndVideo')
  const button = document.getElementById('togglePlay')
  if (!film || !button) return

  const mark = () => {
    button.classList.toggle('is-playing', !film.paused)
    button.setAttribute('aria-label', film.paused ? 'Play the film' : 'Pause the film')
  }
  button.addEventListener('click', () => {
    if (film.paused) film.play().catch(mark)
    else film.pause()
  })
  film.addEventListener('play', mark)
  film.addEventListener('pause', mark)
}

const initToTop = () => {
  const link = document.querySelector('.to-top')
  if (!link) return
  const mark = () => link.classList.toggle('is-shown', window.scrollY > 600)
  mark()
  window.addEventListener('scroll', mark, { passive: true })
  link.addEventListener('click', (e) => {
    e.preventDefault()
    window.scrollTo({ top: 0, behavior: calm.matches ? 'instant' : 'smooth' })
    document.querySelector('.brand')?.focus({ preventScroll: true })
  })
}

/* Language menu. It shows the words of languages.js in the chosen language.
   Text that is not in that list stays as it is. Returns a function that
   translates the page again after a script has changed a text. */
const initLanguages = () => {
  const buttons = [...document.querySelectorAll('[data-lang]')]
  if (!buttons.length) return () => {}

  const KEY = 'unship-language'
  const columns = { fr: 0, es: 1, bn: 2 }
  const words = new Map(Object.entries(languageWords).map(([english, others]) => [english.toLowerCase(), others]))
  const originals = new WeakMap()
  let current = 'en'

  const translate = (english) => words.get(english.replace(/\s+/g, ' ').trim().toLowerCase())?.[columns[current]]

  const apply = () => {
    const texts = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT)
    for (let node = texts.nextNode(); node; node = texts.nextNode()) {
      const parent = node.parentElement
      if (!node.nodeValue.trim() || parent.closest('script, style, [data-lang], .language-note')) continue

      const english = originals.get(node) ?? node.nodeValue
      const word = translate(parent.dataset.words ?? english)
      if (word !== undefined) {
        originals.set(node, english)
        node.nodeValue = english.match(/^\s*/)[0] + word + english.match(/\s*$/)[0]
        parent.lang = current
      } else if (originals.has(node)) {
        node.nodeValue = english
        parent.removeAttribute('lang')
      }
    }

    document.querySelectorAll('input[placeholder]').forEach((field) => {
      const english = originals.get(field) ?? field.placeholder
      originals.set(field, english)
      field.placeholder = translate(english) ?? english
    })

    buttons.forEach((button) => button.setAttribute('aria-pressed', String(button.dataset.lang === current)))
  }

  // A browser can block the storage. The choice then lasts for this page only.
  try {
    const saved = localStorage.getItem(KEY)
    if (saved in columns) current = saved
  } catch { /* stays English */ }

  const note = document.createElement('p')
  note.className = 'language-note'
  note.setAttribute('role', 'status')
  note.hidden = true

  document.addEventListener('click', (e) => {
    const button = e.target.closest('[data-lang]')
    if (!button) {
      note.hidden = true
      return
    }

    current = button.dataset.lang
    try { localStorage.setItem(KEY, current) } catch { /* lasts for this page only */ }
    apply()

    // Inside the open side panel the note has to stand in the panel
    ;(button.closest('.drawer-more') ?? document.body).append(note)
    note.hidden = false
    note.textContent = current === 'en'
      ? 'The page is in English.'
      : `The menu, the main titles, the buttons and the forms are now in ${button.textContent.trim()}. The other sample text stays in English.`
  })
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') note.hidden = true })

  if (current !== 'en') apply()
  return () => { if (current !== 'en') apply() }
}

onReady(() => {
  initBase()
  initHoverMenus()
  initSwipe()
  initLightbox()
  initBlog()
  initReplies()
  initSearch()
  initFilm()
  initToTop()
  const translateAgain = initLanguages()
  initEntries(translateAgain)
})
