/*!
 * Summit — Bootstrap 6 conference template
 */

import { initBase, onReady } from './base.js'

/* Countdown to the conference. Swap TARGET for your own date. */
const initCountdown = () => {
  const cells = {
    d: document.getElementById('cdD'),
    h: document.getElementById('cdH'),
    m: document.getElementById('cdM'),
    s: document.getElementById('cdS'),
  }
  if (!cells.d) return

  const TARGET = new Date('2027-10-13T08:00:00Z').getTime()
  const pad = (n) => String(Math.max(0, n)).padStart(2, '0')

  const tick = () => {
    const left = Math.max(0, TARGET - Date.now())
    const s = Math.floor(left / 1000)
    cells.d.textContent = String(Math.floor(s / 86400))
    cells.h.textContent = pad(Math.floor(s / 3600) % 24)
    cells.m.textContent = pad(Math.floor(s / 60) % 60)
    cells.s.textContent = pad(s % 60)
  }

  tick()
  window.setInterval(tick, 1000)
}

/* "Select" on a ticket opens the checkout with that ticket already chosen. */
const initTicketChoice = () => {
  document.querySelectorAll('[data-ticket]').forEach((button) => {
    button.addEventListener('click', () => {
      document.querySelector(`#checkoutDialog [data-bs-value="${button.dataset.ticket}"]`)?.click()
    })
  })
}

onReady(() => {
  initBase()
  initTicketChoice()
  initCountdown()
})
