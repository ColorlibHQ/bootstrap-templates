/*!
 * Meridian — Bootstrap 6 medical template
 */

import { Combobox } from 'bootstrap'
import { initBase, onReady } from './base.js'

/* Bootstrap checks native fields only and a combobox is a button, so a combobox
   marked data-required is checked here. Runs before the submit handler of base.js. */
const initRequiredComboboxes = () => {
  document.querySelectorAll('[data-bs-toggle="combobox"][data-required]').forEach((toggle) => {
    const form = toggle.closest('form')
    const message = toggle.parentElement.querySelector('.invalid-feedback')
    const setInvalid = (state) => {
      toggle.classList.toggle('is-invalid', state)
      toggle.setAttribute('aria-invalid', String(state))
      // Only while the message shows, or a screen reader reads it out too early.
      if (state) toggle.setAttribute('aria-describedby', message.id)
      else toggle.removeAttribute('aria-describedby')
    }

    form.addEventListener('submit', (e) => {
      const missing = !toggle.parentElement.querySelector('.menu-item.selected')
      setInvalid(missing)
      if (!missing) return
      e.preventDefault()
      // A wrong field further up comes first, and base.js takes the visitor there.
      if (form.querySelector('.is-invalid, :invalid') !== toggle) return
      e.stopImmediatePropagation()
      toggle.focus()
    }, true)

    toggle.addEventListener('change.bs.combobox', () => setInvalid(false))
  })
}

/* Visit dates: the calendar starts today (data-bs-date-min) and leaves out closed days
   (disableWeekdays), but the field also takes typed text. Read it in the visitor's own
   order of day, month and year. */
const readDate = (text) => {
  const numbers = (text.match(/\d+/g) ?? []).map(Number)
  if (numbers.length !== 3) return new Date(text)
  const order = /^\d{4}/.test(text) ? ['year', 'month', 'day'] : new Intl.DateTimeFormat().formatToParts()
    .map((part) => part.type).filter((type) => ['year', 'month', 'day'].includes(type))
  let { year, month, day } = Object.fromEntries(order.map((type, i) => [type, numbers[i]]))
  if (month > 12) [month, day] = [day, month] // 30/12 typed where 12/30 is usual
  const date = new Date(year < 100 ? 2000 + year : year, month - 1, day)
  return date.getMonth() === month - 1 && date.getDate() === day ? date : new Date(NaN)
}

const initVisitDates = () => {
  document.querySelectorAll('[data-bs-date-min="today"]').forEach((input) => {
    const { disableWeekdays: closed = [] } = JSON.parse(input.dataset.bsVcpOptions ?? '{}')
    input.addEventListener('input', () => {
      const text = input.value.trim()
      const date = readDate(text)
      const ok = !text || (date >= new Date().setHours(0, 0, 0, 0) && !closed.includes(date.getDay()))
      input.setCustomValidity(ok ? '' : 'Please pick an open day from today on.')
    })
    input.addEventListener('change.bs.datepicker', () => input.setCustomValidity(''))
  })
}

/* Saturdays are short: times after data-saturday-until cannot be chosen then. */
const initSaturdaySlots = () => {
  const slots = document.querySelector('[data-saturday-until]')
  if (!slots) return
  const form = slots.closest('form')
  const date = form.querySelector('[data-bs-toggle="datepicker"]')
  const note = form.querySelector('[data-saturday-note]')

  const sync = () => {
    const saturday = readDate(date.value.trim()).getDay() === 6
    slots.querySelectorAll('input').forEach((slot) => {
      slot.disabled = saturday && slot.parentElement.textContent.trim() > slots.dataset.saturdayUntil
      if (slot.disabled) slot.checked = false
    })
    note.textContent = saturday ? note.dataset.saturdayNote : ''
  }
  date.addEventListener('input', sync)
  date.addEventListener('change.bs.datepicker', sync)
  form.addEventListener('reset', () => setTimeout(sync))
}

/* A link with data-appointment, or ?appointment=… in the address when the link is on
   another page, opens the booking form with that appointment type already chosen. */
const initAppointmentLinks = () => {
  const toggle = document.querySelector('[data-bs-name="apptype"]')
  if (!toggle) return
  const choose = (type) => {
    Combobox.getOrCreateInstance(toggle)
    toggle.parentElement.querySelector(`.menu-item[data-bs-value="${CSS.escape(type)}"]`)?.click()
  }

  document.querySelectorAll('[data-appointment]').forEach((link) => {
    link.addEventListener('click', () => choose(link.dataset.appointment))
  })
  const asked = new URLSearchParams(location.search).get('appointment')
  if (asked) choose(asked)
}

/* Opening hours: Monday comes first in the list, Sunday is day 0 in JavaScript. */
const initOpeningHours = () => {
  const today = document.querySelectorAll('.hours-row')[(new Date().getDay() + 6) % 7]
  if (!today) return
  today.classList.add('is-today')
  today.setAttribute('aria-current', 'date')
}

onReady(() => {
  initBase()
  initRequiredComboboxes()
  initVisitDates()
  initSaturdaySlots()
  initAppointmentLinks()
  initOpeningHours()
})
