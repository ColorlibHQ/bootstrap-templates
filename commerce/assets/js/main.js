/*!
 * Commerce — Bootstrap 6 e-commerce template
 */

import { Chips, Combobox, Datepicker, Drawer, Tab } from 'bootstrap'
import { initBase, onReady } from './base.js'

/* What the visitor keeps in this browser: the cart and the saved products.
   A browser can block storage; both then last for this page only. */
const recall = (key, fallback) => {
  try { return JSON.parse(localStorage.getItem(key)) ?? fallback } catch { return fallback }
}
const remember = (key, value) => {
  try { localStorage.setItem(key, JSON.stringify(value)) } catch { /* this page only */ }
}

const money = (amount) => `$${amount.toLocaleString('en-US', { minimumFractionDigits: Number.isInteger(amount) ? 0 : 2 })}`

/* Price filter readout */
const initPriceFilter = () => {
  const range = document.getElementById('priceRange')
  const out = document.getElementById('priceOut')
  if (!range || !out) return

  const sync = () => { out.textContent = `$${range.value}` }
  range.addEventListener('input', sync)
  sync()
}

/* Shop: search, filters, sorting, saved products and pages.
   The cards in #productGrid say what they are: data-id, data-category, data-material,
   data-price, data-added (higher = newer) and, where it applies, data-sale or
   data-stock="out". A new card needs nothing else.
   A link or button with data-show="kitchen" (a category), "new", "popular", "sale"
   or "all" sets the filters, and so does index.html?show=kitchen#shop. */
const initShop = () => {
  const grid = document.getElementById('productGrid')
  if (!grid) return

  const perPage = 6
  const cards = [...grid.children]
  const byId = (id) => document.getElementById(id)
  const range = byId('priceRange')
  const count = byId('shopCount')
  const chipBar = byId('shopChips')
  const chipPattern = chipBar.querySelector('.chip')
  const searchForm = byId('searchForm')
  const searchInput = searchForm.querySelector('input')
  const materials = Chips.getOrCreateInstance(byId('materialInput').closest('[data-bs-chips]'))
  const saved = new Set(recall('commerce-saved', []))
  let query = ''
  let page = 1

  const plain = (text) => text.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').trim()
  const picked = (name) => [...document.querySelectorAll(`#shop [data-bs-name="${name}"] + .menu .selected`)]

  // Every word has to be in the name, room or material. "bowls" also finds "bowl".
  const has = (card, words) => {
    const text = plain(`${card.querySelector('.product-title').textContent} ${card.dataset.category} ${card.dataset.material}`)
    return plain(words).split(/\s+/).every((word) => text.includes(word.length > 3 ? word.replace(/s$/, '') : word))
  }

  const matches = (card) => {
    const kinds = picked('category').map((item) => item.dataset.bsValue)
    const wanted = materials.getValues().map(plain)
    return has(card, query)
      && (!kinds.length || kinds.includes(card.dataset.category))
      && (!wanted.length || wanted.some((material) => card.dataset.material.includes(material)))
      && Number(card.dataset.price) <= Number(range.value)
      && (!byId('fStock').checked || card.dataset.stock !== 'out')
      && (!byId('fSale').checked || 'sale' in card.dataset)
      && (!byId('fSaved').checked || saved.has(card.dataset.id))
  }

  const setPrice = (value) => {
    range.value = value
    range.dispatchEvent(new Event('input', { bubbles: true }))
  }

  // One chip above the products for each filter in use: its text and what the cross undoes.
  const filters = () => [
    query && [`"${query}"`, () => { query = '' }],
    ...picked('category').map((item) => [item.textContent.trim(), () => item.click()]),
    ...materials.getValues().map((value) => [value, () => materials.remove(value)]),
    range.value !== range.max && [`up to $${range.value}`, () => setPrice(range.max)],
    byId('fSale').checked && ['on sale', () => { byId('fSale').checked = false }],
    byId('fSaved').checked && ['saved', () => { byId('fSaved').checked = false }]
  ].filter(Boolean)

  const makeChip = ([label, undo]) => {
    const chip = chipPattern.cloneNode(true)
    const cross = chip.querySelector('button')
    chip.firstChild.textContent = `${label} `
    cross.setAttribute('aria-label', `Remove ${label} filter`)
    cross.addEventListener('click', () => {
      undo()
      render()
      ;(chipBar.querySelector('button') ?? count).focus()
    })
    return chip
  }

  const pageLink = (label, target, last) => {
    const off = target < 1 || target > last ? ' disabled" aria-disabled="true' : `" href="#shop" data-page="${target}`
    const now = label === target && target === page ? ' active" aria-current="page' : ''
    return `<li class="page-item"><a class="page-link${now}${off}">${label}</a></li>`
  }

  const render = () => {
    const by = {
      low: (a, b) => a.dataset.price - b.dataset.price,
      high: (a, b) => b.dataset.price - a.dataset.price,
      new: (a, b) => b.dataset.added - a.dataset.added
    }[picked('sort')[0]?.dataset.bsValue]
    const found = cards.filter(matches).sort(by ?? (() => 0))
    const last = Math.max(1, Math.ceil(found.length / perPage))
    page = Math.min(page, last)
    const shown = found.slice((page - 1) * perPage, page * perPage)

    cards.forEach((card) => { card.hidden = !shown.includes(card) })
    grid.append(...shown)
    count.innerHTML = `Showing <strong class="fg-1">${shown.length}</strong> of ${cards.length} products`
    chipBar.replaceChildren(...filters().map(makeChip))
    byId('shopEmpty').hidden = found.length > 0
    byId('shopPages').hidden = !found.length
    byId('shopPages').innerHTML = pageLink('Previous', page - 1, last)
      + Array.from({ length: last }, (_, i) => pageLink(i + 1, i + 1, last)).join('')
      + pageLink('Next', page + 1, last)
  }

  const restart = () => { page = 1; render() }

  const show = (what) => {
    query = ''
    picked('category').forEach((item) => item.click())
    materials.clear()
    byId('fSale').checked = what === 'sale'
    byId('fSaved').checked = false
    setPrice(range.max)
    document.querySelector(`#shop .menu [data-bs-value="${CSS.escape(what)}"]`)?.click()
  }

  const search = (words) => {
    show('all')
    query = words
    restart()
  }

  // On a phone the filters fill the first screen, so go to the products below them.
  const goToResults = () => {
    byId(window.innerWidth < 1024 ? 'shopCount' : 'shop').scrollIntoView()
  }

  document.querySelectorAll('#shop .combobox-toggle').forEach((toggle) => {
    Combobox.getOrCreateInstance(toggle) // ready now, for index.html?show=...
    toggle.addEventListener('change.bs.combobox', restart)
  })
  byId('materialInput').closest('[data-bs-chips]').addEventListener('change.bs.chips', restart)
  range.addEventListener('input', restart)
  ;['fStock', 'fSale', 'fSaved'].forEach((id) => byId(id).addEventListener('change', restart))

  byId('shopPages').addEventListener('click', (e) => {
    const link = e.target.closest('[data-page]')
    if (!link) return
    page = Number(link.dataset.page)
    render()
  })

  document.addEventListener('click', (e) => {
    const link = e.target.closest('[data-show], [data-search]')
    if (!link) return
    e.preventDefault()
    link.dataset.show ? show(link.dataset.show) : search(link.dataset.search)
    goToResults()
    if (link.matches('button')) count.focus({ preventScroll: true })
  })

  searchInput.addEventListener('input', () => {
    const words = searchInput.value.trim()
    const found = cards.filter((card) => has(card, words)).length
    byId('searchNote').textContent = !words
      ? 'Searches the names, rooms and materials in the shop.'
      : `${found || 'No'} ${found === 1 ? 'product' : 'products'} found for "${words}".`
  })
  searchForm.addEventListener('submit', (e) => {
    e.preventDefault()
    const words = searchInput.value.trim()
    if (!words) return searchInput.focus()
    Drawer.getOrCreateInstance(searchForm.closest('dialog')).hide()
    search(words)
    goToResults()
  })

  const showSaved = () => {
    cards.forEach((card) => {
      card.querySelector('.product-fav').setAttribute('aria-pressed', String(saved.has(card.dataset.id)))
    })
    byId('savedCount').textContent = String(cards.filter((card) => saved.has(card.dataset.id)).length)
  }
  grid.addEventListener('click', (e) => {
    const heart = e.target.closest('.product-fav')
    if (!heart) return
    const { id } = heart.closest('[data-id]').dataset
    saved.has(id) ? saved.delete(id) : saved.add(id)
    remember('commerce-saved', [...saved])
    showSaved()
    if (!byId('fSaved').checked) return
    render()
    count.focus()
  })

  showSaved()
  const wanted = new URLSearchParams(window.location.search).get('show')
  wanted ? show(wanted) : render()
  if (wanted) window.addEventListener('load', goToResults)
}

/* Cart: the same contents in the drawer, the header and the checkout.
   Only id, note and quantity are kept; name, price and picture come from this list. */
const products = {
  kettle: { name: 'Ridge copper kettle', price: 148, image: 'img/kettle.jpg' },
  bowls: { name: 'Marl stoneware bowls', price: 96, image: 'img/bowls.jpg' },
  throw: { name: 'Flax linen throw', price: 89, image: 'img/throw.jpg' }
}
const sampleCart = [
  { id: 'kettle', note: 'Copper · 1.7 L', qty: 1 },
  { id: 'bowls', note: 'Set of 4', qty: 1 },
  { id: 'throw', note: 'Oat', qty: 1 }
]
const promoCode = 'AUTUMN10'

const initCart = () => {
  const lists = [...document.querySelectorAll('[data-cart-lines]')]
  const patterns = lists.map((list) => list.firstElementChild.cloneNode(true))
  const promo = document.getElementById('promoInput')?.closest('[data-bs-chips]')
  const codes = promo && Chips.getOrCreateInstance(promo)
  const read = () => {
    const lines = recall('commerce-cart', sampleCart)
    return (Array.isArray(lines) ? lines : []).filter((line) => products[line?.id] && line.qty > 0)
  }
  let cart = read()

  const write = (name, text) => document.querySelectorAll(`[data-cart="${name}"]`)
    .forEach((el) => { el.textContent = text })

  const render = () => {
    const count = cart.reduce((sum, line) => sum + line.qty, 0)
    const subtotal = cart.reduce((sum, line) => sum + line.qty * products[line.id].price, 0)
    const shipping = !count || subtotal > 75 ? 0 : 6.5
    // Discount and tax belong to the checkout; the drawer has no promo field.
    const discount = codes?.getValues().includes(promoCode) ? Math.round(subtotal * 0.1) : 0
    const tax = codes ? Math.round((subtotal - discount) * 0.11) : 0
    const total = subtotal - discount + shipping + tax

    lists.forEach((list, i) => list.replaceChildren(...cart.map((line) => {
      const item = patterns[i].cloneNode(true)
      const part = (name) => item.querySelector(`[data-line="${name}"]`)
      const { name, price, image } = products[line.id]
      part('image').src = image
      part('name').textContent = name
      part('note').textContent = line.note
      part('qty').textContent = String(line.qty)
      part('price').textContent = money(price * line.qty)
      part('remove').setAttribute('aria-label', `Remove ${name}`)
      item.querySelector('.qty').setAttribute('aria-label', `Quantity, ${name}`)
      return item
    })))

    Object.entries({ count: String(count), subtotal: money(subtotal), discount: money(discount), tax: money(tax), total: money(total), shipping: shipping ? money(shipping) : 'Free' })
      .forEach(([name, text]) => write(name, text))
    document.querySelectorAll('[data-cart="shipping"]').forEach((el) => el.classList.toggle('fg-success', !shipping))
    document.querySelectorAll('[data-cart-label]').forEach((el) => {
      el.setAttribute('aria-label', `${el.dataset.cartLabel} (${count} ${count === 1 ? 'item' : 'items'})`)
    })
    lists.forEach((list) => { list.hidden = !count })
    document.querySelectorAll('[data-cart-empty]').forEach((el) => { el.hidden = count > 0 })
    document.querySelectorAll('[data-needs-cart]').forEach((el) => {
      el.toggleAttribute(el.matches('a') ? 'hidden' : 'disabled', !count)
    })

    const placeOrder = document.getElementById('placeOrder')
    if (placeOrder) placeOrder.textContent = `Place order · ${money(total)}`
    const promoLine = document.getElementById('promoLine')
    if (promoLine) promoLine.hidden = !discount
  }

  const save = () => {
    remember('commerce-cart', cart)
    render()
  }

  lists.forEach((list) => list.addEventListener('click', (e) => {
    const button = e.target.closest('button')
    if (!button) return
    const { step } = button.dataset
    const index = [...list.children].indexOf(button.closest('.mini-item'))
    if (step) cart[index].qty = Math.min(99, Math.max(1, cart[index].qty + Number(step)))
    else cart.splice(index, 1)
    save()
    // The lines are new now: go back to the same button, or to the one of the next line.
    const line = list.children[Math.min(index, cart.length - 1)]
    const next = line?.querySelector(step ? `[data-step="${step}"]` : '[data-line="remove"]')
    ;(next ?? list.closest('dialog')?.querySelector('.btn-close'))?.focus()
  }))

  // Product page: the button shows the price of the chosen amount and adds it.
  const add = document.getElementById('addToCart')
  if (add) {
    const amount = document.querySelector('#productQty output')
    document.getElementById('productQty').addEventListener('click', () => {
      add.textContent = `Add to cart · ${money(products[add.dataset.id].price * Number(amount.value))}`
    })
    add.addEventListener('click', () => {
      const note = [...document.querySelectorAll('.option-row input:checked')]
        .map((input) => input.parentElement.textContent.trim()).join(' · ')
      const line = cart.find((item) => item.id === add.dataset.id && item.note === note)
      if (line) line.qty = Math.min(99, line.qty + Number(amount.value))
      else cart.push({ id: add.dataset.id, note, qty: Number(amount.value) })
      save()
    })
  }

  promo?.addEventListener('add.bs.chips', (e) => {
    const known = e.value.toUpperCase() === promoCode
    document.getElementById('promoNote').hidden = known
    if (e.value === promoCode) return
    e.preventDefault()
    if (known) codes.add(promoCode)
  })
  promo?.addEventListener('change.bs.chips', render)

  // Changed in another tab, or on the page the visitor comes back from.
  const refresh = () => { cart = read(); render() }
  window.addEventListener('storage', refresh)
  window.addEventListener('pageshow', (e) => { if (e.persisted) refresh() })

  render()
}

/* Product gallery: a thumbnail puts its large picture (data-image) into the main frame */
const initGallery = () => {
  const main = document.querySelector('#galleryMain img')
  const thumbs = document.querySelectorAll('.gallery-thumb')
  if (!main || !thumbs.length) return

  thumbs.forEach((thumb) => {
    thumb.addEventListener('click', () => {
      thumbs.forEach((t) => {
        t.classList.toggle('is-active', t === thumb)
        t.setAttribute('aria-pressed', String(t === thumb))
      })
      main.src = thumb.dataset.image
      main.alt = thumb.dataset.alt
    })
  })

  // "214 reviews" beside the stars opens the tab with the reviews.
  document.querySelector('a[href="#reviews"]')?.addEventListener('click', () => {
    Tab.getOrCreateInstance(document.getElementById('rev-tab')).show()
  })
}

/* Quantity stepper */
const initQty = () => {
  document.querySelectorAll('.qty:not(.qty-sm)').forEach((qty) => {
    const out = qty.querySelector('output')
    if (!out) return

    qty.addEventListener('click', (e) => {
      const step = e.target.closest('[data-step]')
      if (!step) return
      const next = Math.max(1, Number(out.value) + Number(step.dataset.step))
      out.value = String(next)
    })
  })
}

/* Checkout — three steps driven by the Stepper component.
   Each .stepper-item gets .active up to the current step; panels toggle [hidden]. */
const initCheckout = () => {
  const steps = document.querySelectorAll('#checkoutStepper .stepper-item')
  const panels = document.querySelectorAll('.checkout-step')
  if (!steps.length || !panels.length) return

  let current = 0

  // Last step: repeat what was typed in the two steps before.
  const review = () => {
    const typed = (id) => document.getElementById(id).value.trim()
    const method = document.querySelector('[name="pay"]:checked')
    const digits = typed('ckCard').replace(/\D/g, '').slice(-4)
    document.getElementById('reviewAddress').textContent = `${typed('ckAddr')}, ${typed('ckCity')} ${typed('ckPost')}`
    document.getElementById('reviewCountry').textContent = document.querySelector('#deliveryForm .menu .selected')?.textContent ?? ''
    document.getElementById('reviewPayment').textContent = method.value === 'card' && digits
      ? `Card ending ${digits}`
      : method.parentElement.textContent.trim()
  }

  const render = () => {
    if (current === panels.length - 1) review()
    steps.forEach((s, i) => s.classList.toggle('active', i <= current))
    panels.forEach((p, i) => { p.hidden = i !== current })
    document.getElementById('main')?.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }

  document.querySelectorAll('[data-checkout-next]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const panel = panels[current]
      const form = panel.querySelector('form')

      // v6 relies on native :user-invalid for styling; don't call reportValidity()
      if (form && !form.checkValidity()) {
        const field = form.querySelector(':invalid')
        field?.focus()
        // The focus opens the calendar, and that would cover the message.
        if (field?.matches('[data-bs-toggle="datepicker"]')) Datepicker.getInstance(field)?.hide()
        return
      }

      if (current < panels.length - 1) { current += 1; render() }
    })
  })

  document.querySelectorAll('[data-checkout-back]').forEach((btn) => {
    btn.addEventListener('click', () => {
      current = Number(btn.dataset.checkoutBack || Math.max(0, current - 1))
      render()
    })
  })

  // Only a card payment needs the card fields.
  document.querySelectorAll('[name="pay"]').forEach((radio) => {
    radio.addEventListener('change', () => {
      document.querySelectorAll('[data-pay]').forEach((part) => {
        part.hidden = part.dataset.pay !== radio.value
        part.querySelectorAll('input').forEach((input) => { input.disabled = part.hidden })
      })
    })
  })

  render()
}

/* Delivery date: the calendar starts today (data-bs-date-min), but the field also takes
   typed text. Read it in the visitor's own order of day, month and year. */
const readDate = (text) => {
  const numbers = (text.match(/\d+/g) ?? []).map(Number)
  if (numbers.length !== 3) return new Date(text)
  const order = /^\d{4}/.test(text) ? ['year', 'month', 'day'] : new Intl.DateTimeFormat().formatToParts()
    .map((part) => part.type).filter((type) => ['year', 'month', 'day'].includes(type))
  const { year, month, day } = Object.fromEntries(order.map((type, i) => [type, numbers[i]]))
  const date = new Date(year < 100 ? 2000 + year : year, month - 1, day)
  return date.getMonth() === month - 1 && date.getDate() === day ? date : new Date(NaN)
}

const initDeliveryDate = () => {
  document.querySelectorAll('[data-bs-date-min="today"]').forEach((input) => {
    input.addEventListener('input', () => {
      const text = input.value.trim()
      const ok = !text || readDate(text) >= new Date().setHours(0, 0, 0, 0)
      input.setCustomValidity(ok ? '' : 'Please choose today or a later date.')
    })
    input.addEventListener('change.bs.datepicker', () => input.setCustomValidity(''))
  })
}

onReady(() => {
  initBase()
  initPriceFilter()
  initShop()
  initGallery()
  initQty()
  initCart()
  initDeliveryDate()
  initCheckout()
})
