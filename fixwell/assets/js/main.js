/*!
 * Fixwell — Bootstrap 6 home services template
 */

import { initBase, onReady } from './base.js'

const initHoursRange = () => {
  const r = document.getElementById('qHours')
  const o = document.getElementById('qHoursOut')
  if (!r || !o) return
  const sync = () => { o.textContent = `${r.value} hour${r.value === '1' ? '' : 's'}` }
  r.addEventListener('input', sync)
  sync()
}

/* Postcode coverage check — swap COVERED for a real lookup in production. */
const initCoverage = () => {
  const input = document.getElementById('coverPost')
  const btn = document.getElementById('coverCheck')
  const out = document.getElementById('coverResult')
  if (!input || !btn || !out) return

  const COVERED = ['M20', 'M21', 'M32', 'M33', 'M41', 'M19', 'SK4', 'SK8', 'WA14', 'WA15', 'M22']

  btn.addEventListener('click', () => {
    const value = input.value.trim().toUpperCase().replace(/\s+/g, '')
    if (!value) {
      out.className = 'fs-sm fg-3 mb-0'
      out.textContent = 'Enter a postcode to check.'
      return
    }
    const hit = COVERED.some((area) => value.startsWith(area))
    out.className = hit ? 'fs-sm fg-success fw-semibold mb-0' : 'fs-sm fg-danger fw-semibold mb-0'
    out.textContent = hit
      ? `Yes — we cover ${value}. Same-day slots are usually available.`
      : `${value} is outside our patch, but ring us and we'll suggest someone.`
  })
}

/* Visit dates: the calendar starts today (data-bs-date-min), but the field also takes
   typed text. Read it in the visitor's own order of day, month and year. */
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
  initHoursRange()
  initCoverage()
  initVisitDates()
})
