/*!
 * Lantern — Bootstrap 6 hotel & resort template
 */

import { initBase, onReady } from './base.js'

/* Guest counter beside the date fields. A plain input-group rather than a
   number input, because iOS renders the spinner too small to hit and the
   readonly field keeps the value inside the range without validation. */
const initGuestStepper = () => {
  const field = document.getElementById('bkGuests')
  if (!field) return

  const MIN = 1
  const MAX = 8

  document.querySelectorAll('[data-guest-step]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const delta = Number(btn.dataset.guestStep)
      const next = Math.min(MAX, Math.max(MIN, Number(field.value || 1) + delta))
      field.value = String(next)
      field.setAttribute('aria-label', `${next} ${next === 1 ? 'guest' : 'guests'}`)
      updateSummary()
    })
  })
  field.form?.addEventListener('reset', () => field.removeAttribute('aria-label'))
}

/* A typed date is read in the order the visitor's browser writes dates, which is
   also what the calendar puts into the field: 12/30/2026 or 30/12/2026. */
const readTypedDate = (text) => {
  const numbers = (text.match(/\d+/g) ?? []).map(Number)
  if (numbers.length !== 3) return null

  const order = /^\s*\d{4}/.test(text)
    ? ['year', 'month', 'day']
    : new Intl.DateTimeFormat().formatToParts().map((part) => part.type)
      .filter((type) => ['year', 'month', 'day'].includes(type))
  const { year, month, day } = Object.fromEntries(order.map((type, i) => [type, numbers[i]]))

  const date = new Date(year < 100 ? 2000 + year : year, month - 1, day)
  return date.getMonth() === month - 1 && date.getDate() === day ? date : null
}

/* A refused day: the reason stands beside the field and the form cannot be sent.
   The text written in the page is the one for an empty field. */
const refuseDay = (el, reason) => {
  const message = el.parentElement.querySelector('.invalid-feedback')
  if (message) {
    message.dataset.text ??= message.textContent
    message.textContent = reason || message.dataset.text
    message.id ||= `${el.id}Message`
    el.setAttribute('aria-describedby', message.id)
  }
  el.setCustomValidity(reason)
  el.classList.toggle('is-invalid', Boolean(reason))
}

/* No day before today, and no text that is not a day. An empty field is left to
   its required attribute. initDates keeps each field's day in data-day. */
const checkDay = (el) => {
  const today = new Date().setHours(0, 0, 0, 0)
  const day = Number(el.dataset.day)
  if (!day && el.value.trim()) return `Pick a day in the calendar, or write it like ${new Date().toLocaleDateString()}.`
  return day && day < today ? 'This day has passed. Pick today or later.' : ''
}

/* Nights between the two date fields, or null while one of them is missing or refused. */
const readStay = () => {
  const inEl = document.getElementById('bkIn')
  const outEl = document.getElementById('bkOut')
  if (![inEl, outEl].every((el) => el?.dataset.day && el.validity.valid)) return null
  return Math.round((Number(outEl.dataset.day) - Number(inEl.dataset.day)) / 86400000)
}

const updateSummary = () => {
  const note = document.getElementById('bkNights')
  const dock = document.getElementById('dockSummary')
  const guests = document.getElementById('bkGuests')?.value ?? '2'
  const nights = readStay()

  if (nights === null) {
    if (dock) dock.textContent = 'Add dates for live rates'
    if (note) note.textContent = note.dataset.text
    return
  }

  const line = `${nights} ${nights === 1 ? 'night' : 'nights'} · ${guests} ${guests === '1' ? 'guest' : 'guests'}`
  if (dock) dock.textContent = line
  if (note) note.innerHTML = `<strong class="fg-1">${line}</strong> — best rate guaranteed when you book direct`
}

/* Every date field on the page. In a pair the second one has to be the later day. */
const initDates = () => {
  const stays = [['bkIn', 'bkOut'], ['rmIn', 'rmOut']]
    .map((ids) => ids.map((id) => document.getElementById(id)))
    .filter(([inEl, outEl]) => inEl && outEl)

  const note = document.getElementById('bkNights')
  if (note) note.dataset.text = note.textContent

  const setDay = (el, date) => {
    el.dataset.day = date ? String(date.getTime()) : ''
    refuseDay(el, checkDay(el))

    stays.filter((stay) => stay.includes(el)).forEach(([inEl, outEl]) => {
      const from = Number(inEl.dataset.day)
      const to = Number(outEl.dataset.day)
      const wrongOrder = from && to && to <= from
      refuseDay(outEl, checkDay(outEl) || (wrongOrder ? 'Check-out has to be after check-in.' : ''))
    })
    updateSummary()
  }

  // Picking a day fires change.bs.datepicker with the date in it, not a native
  // change event. That one only comes after typing.
  document.querySelectorAll('[data-bs-toggle="datepicker"]').forEach((el) => {
    el.addEventListener('change.bs.datepicker', (e) => setDay(el, e.dates[0] && new Date(`${e.dates[0]}T00:00`)))
    el.addEventListener('change', () => setDay(el, readTypedDate(el.value)))

    // The event comes before the fields are emptied, so wait for that.
    el.form?.addEventListener('reset', () => setTimeout(() => setDay(el, null)))
  })
}

/* The booking bar straddles the hero seam. Once it scrolls out of view a
   compact version docks to the top — IntersectionObserver rather than a scroll
   handler so it costs nothing while idle. */
const initBookDock = () => {
  const bar = document.getElementById('bookBar')
  const dock = document.getElementById('bookDock')
  if (!bar || !dock) return

  new IntersectionObserver(
    ([entry]) => dock.classList.toggle('is-docked', !entry.isIntersecting),
    { rootMargin: '-80px 0px 0px 0px', threshold: 0 },
  ).observe(bar)

  dock.querySelector('[data-scroll-top]')?.addEventListener('click', (e) => {
    e.preventDefault()
    bar.scrollIntoView({ behavior: 'smooth', block: 'center' })
    bar.querySelector('input')?.focus({ preventScroll: true })
  })
}

/* Gallery lightbox. One dialog, re-pointed at whichever thumbnail was clicked. */
const initLightbox = () => {
  const dialog = document.getElementById('lightbox')
  const img = document.getElementById('lightboxImg')
  const cap = document.getElementById('lightboxCap')
  if (!dialog || !img) return

  document.querySelectorAll('[data-bs-target="#lightbox"]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const source = btn.querySelector('img')
      if (source) {
        img.src = source.src
        img.alt = source.alt
      }
      if (cap) cap.textContent = btn.dataset.cap || 'Gallery'
    })
  })
}

onReady(() => {
  initBase()
  initGuestStepper()
  initDates()
  initBookDock()
  initLightbox()
})
