/*!
 * Ironworks — Bootstrap 6 gym template
 */

import { Datepicker } from 'bootstrap'
import { initBase, onReady } from './base.js'

/* The rail nav is desktop-only, so the mobile bar carries its own toggle.
   Both drive the same data-bs-theme attribute. */
const initMobileThemeToggle = () => {
  const btn = document.getElementById('themeToggleMobile')
  if (!btn) return

  btn.addEventListener('click', () => {
    const root = document.documentElement
    const next = root.getAttribute('data-bs-theme') === 'dark' ? 'light' : 'dark'
    try { localStorage.setItem('bs6-theme', next) } catch { /* storage blocked */ }
    root.setAttribute('data-bs-theme', next)
  })
}

/* Timetable filter: dims the slots of every other class rather than removing
   them, so the week keeps its shape and you can still see when the gym is busy. */
const initTimetableFilter = () => {
  const toggle = document.getElementById('timetableFilter')
  const table = document.getElementById('timetableGrid')
  const status = document.getElementById('timetableStatus')
  if (!toggle || !table) return

  toggle.addEventListener('change.bs.combobox', (event) => {
    const value = event.value ?? 'all'
    let shown = 0
    table.querySelectorAll('.slot[data-class]').forEach((slot) => {
      const match = value === 'all' || slot.dataset.class === value
      slot.classList.toggle('slot-dim', !match)
      if (match) shown += 1
    })
    if (status) {
      const label = event.item?.textContent.trim() ?? 'All classes'
      status.textContent = value === 'all' ? 'Showing all classes' : `Showing ${label}: ${shown} sessions this week`
    }
  })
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

/* First class of the trial. The calendar only offers days from today on, without
   Sundays (see the data attributes). A typed date needs the same check. */
const initTrialDate = () => {
  const field = document.getElementById('trStart')
  if (!field) return

  field.addEventListener('change.bs.datepicker', () => field.setCustomValidity(''))

  field.addEventListener('input', () => {
    const date = readTypedDate(field.value)
    const today = new Date().setHours(0, 0, 0, 0)
    const ok = !field.value.trim() || (date && date >= today && date.getDay() !== 0)
    field.setCustomValidity(ok ? '' : 'Choose another day')
  })

  // Sending moves the focus to the wrong field, and that opens the calendar on
  // top of the message. Close it so that the message can be read.
  field.form?.addEventListener('submit', () => {
    if (!field.validity.valid) Datepicker.getInstance(field)?.hide()
  })
}

onReady(() => {
  initBase()
  initMobileThemeToggle()
  initTimetableFilter()
  initTrialDate()
})
