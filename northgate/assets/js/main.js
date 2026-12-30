/*!
 * Northgate — Bootstrap 6 school template
 */

import { initBase, onReady } from './base.js'

/* Stage filter: with one card per stage, hiding cards would leave a single
   card floating in the grid, so the chosen stage is highlighted instead. */
const initStageFilter = () => {
  const toggle = document.getElementById('stageFilter')
  const grid = document.getElementById('programmeGrid')
  const status = document.getElementById('stageStatus')
  if (!toggle || !grid) return

  toggle.addEventListener('change.bs.combobox', (event) => {
    const value = event.value ?? 'all'
    grid.querySelectorAll('[data-stage]').forEach((card) => {
      const match = value === 'all' || card.dataset.stage === value
      card.classList.toggle('is-dimmed', !match)
      card.classList.toggle('is-picked', match && value !== 'all')
    })
    if (status) status.textContent = value === 'all' ? 'Showing all stages' : `Highlighted: ${event.item?.textContent.trim()}`
  })
}

/* Visit dates: the calendar starts today (data-bs-date-min) and leaves out weekends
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
      input.setCustomValidity(ok ? '' : 'Please choose a weekday, today or later.')
    })
    input.addEventListener('change.bs.datepicker', () => input.setCustomValidity(''))
  })
}

onReady(() => {
  initBase()
  initStageFilter()
  initVisitDates()
})
