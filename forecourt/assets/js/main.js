/*!
 * Forecourt — Bootstrap 6 car dealership template
 */

import { initBase, onReady } from './base.js'

/* Live finance calculator.
 *
 * Deliberately a flat-rate illustration, and the page says so in three places.
 * A real agreement is an APR calculation on a reducing balance and depends on
 * the customer's credit profile — approximating that here would produce numbers
 * that look authoritative and are wrong, which is worse than obviously simple
 * ones labelled as estimates.
 *
 * The same formula runs in build.py, so the figures baked into the markup match
 * what this computes on load and nothing jumps on first paint. */
const monthlyFor = (cash, { apr, term, depositPct }) => {
  const financed = cash * (1 - depositPct / 100)
  const total = financed * (1 + (apr / 100) * (term / 12))
  return Math.round(total / term)
}

const money = (n) => `£${Math.round(n).toLocaleString('en-GB')}`

const initFinance = () => {
  const dep = document.getElementById('cDep')
  const term = document.getElementById('cTerm')
  const apr = document.getElementById('cApr')

  // Every element carrying data-cash is a quoted monthly figure — the hero
  // calculator and every card in the grid. They all move together.
  const quotes = [...document.querySelectorAll('[data-cash]')]
  if (!quotes.length) return

  const out = {
    dep: document.getElementById('cDepOut'),
    term: document.getElementById('cTermOut'),
    apr: document.getElementById('cAprOut'),
    depAmt: document.getElementById('cDepAmt'),
    fin: document.getElementById('cFin'),
    total: document.getElementById('cTotal'),
  }

  const read = () => ({
    depositPct: dep ? Number(dep.value) : 10,
    term: term ? Number(term.value) : 48,
    apr: apr ? Number(apr.value) : 9.9,
  })

  const apply = () => {
    const cfg = read()

    for (const el of quotes) {
      const cash = Number(el.dataset.cash)
      if (!Number.isFinite(cash)) continue
      const pm = monthlyFor(cash, cfg)
      // Keep whatever "/mo" suffix markup the element already had.
      const suffix = el.querySelector('span')?.outerHTML ?? ''
      el.innerHTML = `£${pm.toLocaleString('en-GB')}${suffix}`
    }

    if (out.dep) out.dep.textContent = `${cfg.depositPct}%`
    if (out.term) out.term.textContent = `${cfg.term} months`
    if (out.apr) out.apr.textContent = `${cfg.apr.toFixed(1)}%`

    // Breakdown always refers to the calculator's own example car.
    const example = document.getElementById('cMonthly')
    if (example) {
      const cash = Number(example.dataset.cash)
      const depAmt = cash * (cfg.depositPct / 100)
      const financed = cash - depAmt
      const total = financed * (1 + (cfg.apr / 100) * (cfg.term / 12))
      if (out.depAmt) out.depAmt.textContent = money(depAmt)
      if (out.fin) out.fin.textContent = money(financed)
      if (out.total) out.total.textContent = money(total + depAmt)
    }
  }

  ;[dep, term, apr].forEach((r) => r?.addEventListener('input', apply))
  apply()
}

/* "Search stock" filters the cards on this page by what they say: name, trim,
   fuel, and the monthly figure as it stands after the finance sliders. */
const initStockSearch = () => {
  const form = document.getElementById('stockSearch')
  const found = document.getElementById('stockFound')
  const cars = [...document.querySelectorAll('#stockCars > *')]
  if (!form || !found || !cars.length) return

  const plain = (text) => text.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '')
  const text = (car, selector) => plain(car.querySelector(selector).textContent)
  const fuels = { ev: 'electric' }

  const showAll = () => {
    cars.forEach((car) => { car.hidden = false })
    found.replaceChildren()
  }

  form.addEventListener('submit', (event) => {
    event.preventDefault()
    const data = new FormData(form)
    const words = plain(String(data.get('model') ?? '')).split(/\s+/).filter(Boolean)
    const budget = Number(data.get('budget')) || Infinity
    const fuel = String(data.get('fuel') ?? '')

    let count = 0
    for (const car of cars) {
      const name = `${text(car, '.car-name')} ${text(car, '.car-trim')}`
      const monthly = Number(text(car, '.car-pm').replace(/\D/g, ''))
      const match = words.every((word) => name.includes(word))
        && monthly <= budget
        && text(car, '.car-cash').includes(fuels[fuel] ?? fuel)
      car.hidden = !match
      if (match) count += 1
    }

    if (count === cars.length) showAll()
    else {
      const all = Object.assign(document.createElement('button'), { type: 'button', className: 'btn-link', textContent: 'Show all' })
      all.addEventListener('click', showAll)
      found.replaceChildren(count ? `Showing ${count} of ${cars.length} cars on this page. ` : 'No car on this page matches. ', all)
    }

    document.getElementById('stock').scrollIntoView()
  })
}

/* A typed date is read in the order the visitor's browser writes dates, which is
   also what the calendar puts into the field: 30/12/2026 or 12/30/2026. */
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

/* "Preferred day" for a viewing. The calendar offers no day before today, this
   refuses one that was typed. An empty field is left to its required attribute. */
const initViewingDay = () => {
  const field = document.getElementById('bkDate')
  const message = document.getElementById('bkDateMessage')
  if (!field || !message) return
  const pickDay = message.textContent

  const check = (date) => {
    let reason = ''
    if (field.value.trim()) {
      if (!date) reason = `Pick a day in the calendar, or write it like ${new Date().toLocaleDateString()}.`
      else if (date < new Date().setHours(0, 0, 0, 0)) reason = 'This day has passed. Pick today or later.'
    }
    message.textContent = reason || pickDay
    field.setCustomValidity(reason)
    field.classList.toggle('is-invalid', Boolean(reason))
  }

  // Picking a day fires change.bs.datepicker with the date in it, typing a native change.
  field.addEventListener('change.bs.datepicker', (e) => check(e.dates[0] && new Date(`${e.dates[0]}T00:00`)))
  field.addEventListener('change', () => check(readTypedDate(field.value)))
  field.form?.addEventListener('reset', () => setTimeout(check))
}

onReady(() => {
  initBase()
  initStockSearch()
  initFinance()
  initViewingDay()
})
