/*!
 * Helm — Bootstrap 6 admin dashboard
 */

import { Dialog } from 'bootstrap'
import { initBase, onReady } from './base.js'

/* Collapse the sidebar to an icon rail. The choice is remembered, because an
   admin tool is somewhere people live all day and re-collapsing it on every
   page load gets old fast. */
const initRail = () => {
  const app = document.getElementById('app')
  const btn = document.getElementById('railToggle')
  if (!app || !btn) return

  const KEY = 'helm-rail'
  const apply = (railed) => {
    app.classList.toggle('is-railed', railed)
    btn.setAttribute('aria-pressed', String(railed))
    btn.setAttribute('aria-label', railed ? 'Expand sidebar' : 'Collapse sidebar')
  }

  let stored = null
  try { stored = localStorage.getItem(KEY) } catch { /* storage blocked */ }
  apply(stored === '1')

  btn.addEventListener('click', () => {
    const railed = !app.classList.contains('is-railed')
    apply(railed)
    try { localStorage.setItem(KEY, railed ? '1' : '0') } catch { /* private mode */ }
  })
}

/* Order search: filter the rows already in the DOM, so the table still reads
   correctly without JS. The box in the header does the same on the orders page;
   on every other page Enter opens the orders with that search (?q=…).
   Every word has to occur in the row, in any order. */

/* No capitals, accents or thousands commas: "4820" finds "£4,820.00". */
const plain = (text) => text.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase()
  .replace(/(\d),(?=\d{3})/g, '$1').replace(/&/g, ' and ')

/* Runs the search and the filters again after an order was changed. */
let filterOrders = () => {}
let clearOrderFilters = () => {}

const initFilter = () => {
  const form = document.querySelector('[data-site-search]')
  const input = document.querySelector('[data-filter-text]')
  const table = input?.closest('.panel')?.querySelector('table')
  if (!form || !input || !table?.tBodies[0]) return

  const fields = [form.elements.q, input]
  const count = document.querySelector('[data-filter-count]')
  const empty = document.querySelector('[data-filter-empty]')
  const clear = document.querySelector('[data-filter-clear]')
  const filters = document.getElementById('orderFilters')
  const toggle = document.querySelector('[data-filters-toggle]')
  const exporter = document.querySelector('[data-export]')

  const search = (typed) => {
    fields.forEach((f) => { if (f.value !== typed) f.value = typed })
    const words = plain(typed).split(/\s+/).filter(Boolean)
    // No status ticked means every status.
    const wanted = new FormData(filters).getAll('status')
    const least = Number(filters.elements.least.value)
    const active = (wanted.length ? 1 : 0) + (least ? 1 : 0)
    const rows = [...table.tBodies[0].rows]
    let shown = 0
    for (const row of rows) {
      const text = plain(row.textContent)
      const hit = words.every((w) => text.includes(w))
        && (!wanted.length || wanted.includes(cell(row, 'Status')))
        && amount(cell(row, 'Total')) >= least
      row.hidden = !hit
      if (hit) shown += 1
      // A row nobody sees must not be marked paid or refunded.
      else row.querySelector('[data-row-check]').checked = false
    }
    if (count) count.textContent = `${shown} of ${rows.length}`
    if (empty) {
      empty.hidden = shown !== 0
      empty.textContent = !active ? 'No order matches that search.'
        : `No order matches ${words.length ? 'that search and ' : ''}these filters.`
    }
    if (clear) clear.hidden = !words.length
    if (exporter) exporter.disabled = !shown
    toggle.textContent = active ? `Filters (${active})` : 'Filters'
    syncSelection()
    if (!words.length && location.search) history.replaceState(null, '', location.pathname)
  }

  fields.forEach((f) => f.addEventListener('input', () => search(f.value)))
  form.addEventListener('submit', (e) => e.preventDefault())
  clear?.addEventListener('click', () => {
    search('')
    input.focus()
  })

  const openFilters = (open) => {
    filters.hidden = !open
    toggle.setAttribute('aria-expanded', String(open))
  }
  toggle.addEventListener('click', () => openFilters(filters.hidden))
  filters.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return
    openFilters(false)
    toggle.focus()
  })
  filters.addEventListener('change', () => search(input.value))
  filters.addEventListener('submit', (e) => e.preventDefault())
  // The event comes before the fields are emptied, so wait for that.
  filters.addEventListener('reset', () => setTimeout(() => search(input.value)))

  filterOrders = () => search(input.value)
  clearOrderFilters = () => {
    filters.reset()
    search('')
  }

  search(new URLSearchParams(location.search).get('q') ?? '')
  // After "Back" or a reload some browsers fill in the old words and ticks again. The
  // list follows the filters, but a tick can now stand beside another order: clear it.
  window.addEventListener('pageshow', (e) => {
    if (!e.persisted) table.querySelectorAll('[data-row-check]').forEach((box) => { box.checked = false })
    search(input.value)
  })
}

/* The text of one cell of a table row, by the name in its data-cell. */
const cell = (row, name) => row.querySelector(`[data-cell="${name}"]`).textContent.trim()

const amount = (text) => Number(text.replace(/[^\d.]/g, ''))
const money = (n) => n.toLocaleString('en-GB', { style: 'currency', currency: 'GBP' })
const sumOf = (rows) => money(rows.reduce((sum, r) => sum + amount(cell(r, 'Total')), 0))

/* Local date, as the tables write it: sv-SE gives 2026-12-31. */
const today = () => new Date().toLocaleDateString('sv-SE')

/* Week, quarter and year on the revenue chart. Sample figures in pounds, oldest
   first, with the same days a year before next to them; `floor` and `top` are
   the values at the bottom and the top of the drawing. */
const REVENUE = {
  week: {
    span: 'last seven days',
    step: 'Day',
    against: 'the same days last year',
    floor: 0,
    top: 3300,
    now: [1536, 1994, 2209, 2101, 2694, 1428, 862],
    before: [1303, 1692, 1875, 1783, 2286, 1212, 732],
  },
  quarter: {
    span: 'last twelve weeks',
    step: 'Week',
    against: 'the same weeks last year',
    floor: 7218,
    top: 14405,
    now: [9230, 9662, 9374, 10236, 10021, 10883, 10596, 11386, 11099, 11961, 12320, 12824],
    before: [8943, 9158, 9087, 9446, 9374, 9805, 9662, 10093, 9949, 10452, 10596, 10883],
  },
  year: {
    span: 'last twelve months',
    step: 'Month',
    against: 'the twelve months before',
    floor: 25000,
    top: 52000,
    now: [39600, 36900, 35200, 34100, 34800, 35900, 35300, 36700, 37600, 38502, 42886, 48204],
    before: [36200, 34300, 33100, 32400, 32900, 33800, 33500, 34600, 35500, 36634, 38934, 41880],
  },
}

const initPeriod = () => {
  const chart = document.querySelector('[data-revenue-chart]')
  const note = document.querySelector('[data-revenue-note]')
  const buttons = [...document.querySelectorAll('[data-period]')]
  if (!chart || !note || !buttons.length) return

  const W = 560
  const H = 170

  const draw = ({ span, against, floor, top, now, before }) => {
    const points = (values) => values.map((v, i) => [
      ((i * W) / (values.length - 1)).toFixed(1),
      (H - ((v - floor) / (top - floor)) * H).toFixed(1),
    ])
    const path = (values) => `M${points(values).map((p) => p.join(',')).join(' L')}`

    chart.querySelector('.area').setAttribute('d', `${path(now)} L${W},${H} L0,${H} Z`)
    chart.querySelector('.series:not(.series-2)').setAttribute('d', path(now))
    chart.querySelector('.series-2').setAttribute('d', path(before))
    chart.querySelectorAll('.dot').forEach((dot, i) => {
      const at = points(now)[i * 3]
      dot.style.display = at ? '' : 'none'
      if (at) {
        dot.setAttribute('cx', at[0])
        dot.setAttribute('cy', at[1])
      }
    })
    chart.setAttribute('aria-label', `Revenue over the ${span}`)

    const sum = (values) => values.reduce((a, b) => a + b, 0)
    const change = (sum(now) / sum(before) - 1) * 100
    note.textContent = `£${sum(now).toLocaleString('en-GB')} in the ${span}, `
      + `${change < 0 ? 'down' : 'up'} ${Math.abs(change).toFixed(1)}% on ${against}.`
  }

  buttons.forEach((button) => {
    button.addEventListener('click', () => {
      buttons.forEach((b) => {
        const on = b === button
        b.setAttribute('aria-pressed', String(on))
        b.classList.toggle('btn-solid', on)
        b.classList.toggle('theme-primary', on)
        b.classList.toggle('btn-outline', !on)
        b.classList.toggle('theme-secondary', !on)
      })
      draw(REVENUE[button.dataset.period])
    })
  })
}

/* Row selection with a bulk-action bar. */
let syncSelection = () => {}

const initSelect = () => {
  const scope = document.querySelector('[data-selectable]')
  if (!scope) return

  const all = scope.querySelector('#checkAll')
  const boxes = () => [...scope.querySelectorAll('[data-row-check]')]
  const bar = scope.querySelector('[data-bulk-bar]')
  const count = scope.querySelector('[data-bulk-count]')
  if (!boxes().length) return

  syncSelection = () => {
    const shown = boxes().filter((b) => !b.closest('tr').hidden)
    const n = shown.filter((b) => b.checked).length
    if (all) {
      all.checked = n === shown.length && n > 0
      all.indeterminate = n > 0 && n < shown.length
    }
    if (bar) bar.hidden = n === 0
    if (count) count.textContent = `${n} selected`
    boxes().forEach((b) => b.closest('tr').classList.toggle('table-active', b.checked))
  }

  // "Select all" means all that the search and the filters leave on show.
  all?.addEventListener('change', () => {
    boxes().forEach((b) => { b.checked = all.checked && !b.closest('tr').hidden })
    syncSelection()
  })
  scope.addEventListener('change', (e) => { if (e.target.matches('[data-row-check]')) syncSelection() })
  syncSelection()
}

/* Bootstrap ignores hide() while a dialog is still opening: then close it right after. */
const closeDialog = (dialog) => {
  const instance = Dialog.getOrCreateInstance(dialog)
  instance.hide()
  if (dialog.open && !dialog.classList.contains('hiding')) {
    dialog.addEventListener('shown.bs.dialog', () => instance.hide(), { once: true })
  }
}

/* A dialog with a form. The form checks itself, hands its values to `save` and
   closes. `save` may return the element that gets the focus. Nothing is stored:
   send the values to your server here. */
const initFormDialog = (id, save) => {
  const dialog = document.getElementById(id)
  const form = dialog?.querySelector('form')
  if (!form) return

  // The dialog takes a moment to close: a double click must not save twice.
  let sent = false

  form.addEventListener('submit', (e) => {
    e.preventDefault()
    if (sent) return
    if (!form.checkValidity()) {
      form.querySelector(':invalid')?.focus()
      return
    }
    sent = true
    const values = [...new FormData(form)].map(([k, v]) => [k, v.trim()])
    const next = save(Object.fromEntries(values), form)
    // Bootstrap gives the focus back to the button first; this comes after it.
    if (next) dialog.addEventListener('hidden.bs.dialog', () => next.focus(), { once: true })
    closeDialog(dialog)
  })

  dialog.addEventListener('hidden.bs.dialog', () => {
    form.reset()
    sent = false
  })

  // The overview links to orders.html#newOrder.
  if (location.hash === `#${id}`) {
    history.replaceState(null, '', location.pathname + location.search)
    // Closing the dialog gives the focus back to what had it before.
    document.querySelector(`[data-bs-target="#${id}"]`)?.focus()
    Dialog.getOrCreateInstance(dialog).show()
  }
}

/* New order, "Mark paid" and "Refund". The page keeps no second list: the rows
   of the table are the data. */
const STATUS = {
  Paid: ['theme-success', 'was paid'],
  Pending: ['theme-warning', 'is waiting for payment'],
  Draft: ['theme-secondary', 'is a draft'],
  Refunded: ['theme-danger', 'was refunded'],
}

const orderId = (row) => row.querySelector('th').textContent
const orders = (n) => `${n} order${n === 1 ? '' : 's'}`

const setStatus = (row, status) => {
  const [theme, said] = STATUS[status]
  const badge = row.querySelector('[data-cell="Status"] .badge')
  badge.className = `badge badge-subtle ${theme}`
  badge.textContent = status

  // The list under the bell can speak of the same order.
  const note = document.querySelector(`.notes a[href$="?q=${orderId(row).slice(1)}"] strong`)
  if (note) note.textContent = `Order ${orderId(row)} ${said}`
}

const initOrders = () => {
  const scope = document.querySelector('[data-selectable]')
  const note = document.querySelector('[data-order-note]')
  const dialog = document.getElementById('refundDialog')
  if (!scope || !note || !dialog) return

  const body = scope.querySelector('tbody')
  const bar = scope.querySelector('[data-bulk-bar]')
  const undo = note.querySelector('[data-order-undo]')
  const close = note.querySelector('[data-order-note-close]')
  let before = [] // what "Undo" brings back: [row, status]
  let refunds = []

  const selected = () => [...body.rows].filter((r) => r.querySelector('[data-row-check]').checked)
  const select = (rows) => {
    [...body.rows].forEach((r) => { r.querySelector('[data-row-check]').checked = rows.includes(r) })
    filterOrders()
  }
  const say = (text, canUndo = false) => {
    note.hidden = false
    undo.hidden = !canUndo
    note.querySelector('[data-order-note-text]').textContent = text
  }

  // The focus goes to the bar, not to a button in it: with a second Enter
  // "Undo" would take back at once what the first one did.
  scope.querySelector('[data-mark-paid]').addEventListener('click', () => {
    const rows = selected()
    const open = rows.filter((r) => ['Pending', 'Draft'].includes(cell(r, 'Status')))
    if (!open.length) {
      say('Nothing changed: only pending orders and drafts can be marked as paid.')
      return
    }
    before = rows.map((r) => [r, cell(r, 'Status')])
    open.forEach((r) => setStatus(r, 'Paid'))
    select([])
    const rest = rows.length - open.length
    say(`${orders(open.length)} marked as paid${rest ? `, ${rest} left as ${rest === 1 ? 'it was' : 'they were'}` : ''}. Sample data: a reload resets it.`, true)
    note.focus()
  })

  undo.addEventListener('click', () => {
    before.forEach(([row, status]) => setStatus(row, status))
    select(before.map(([row]) => row))
    note.hidden = true
    // A search can hide the orders by now, and then there is no bar.
    if (bar.hidden) scope.querySelector('[data-filter-text]').focus()
    else bar.focus()
  })

  close.addEventListener('click', () => {
    note.hidden = true
    scope.querySelector('[data-filter-text]').focus()
  })

  scope.querySelector('[data-refund]').addEventListener('click', () => {
    const rows = selected()
    refunds = rows.filter((r) => cell(r, 'Status') === 'Paid')
    if (!refunds.length) {
      say('Nothing changed: only paid orders can be refunded.')
      return
    }
    dialog.querySelector('[data-refund-title]').textContent = `Refund ${orders(refunds.length)}?`
    dialog.querySelector('[data-refund-list]').replaceChildren(...refunds.map((r) => {
      const item = document.createElement('li')
      item.textContent = `${orderId(r)} ${cell(r, 'Customer')}, ${cell(r, 'Total')}`
      return item
    }))
    dialog.querySelector('[data-refund-rest]').hidden = refunds.length === rows.length
    dialog.querySelector('[data-refund-go]').textContent = `Refund ${sumOf(refunds)}`
    Dialog.getOrCreateInstance(dialog).show()
  })

  dialog.querySelector('[data-refund-go]').addEventListener('click', () => {
    refunds.forEach((r) => setStatus(r, 'Refunded'))
    select([])
    say(`${orders(refunds.length)} refunded, ${sumOf(refunds)}. Sample data: a reload resets it.`)
    dialog.addEventListener('hidden.bs.dialog', () => note.focus(), { once: true })
    closeDialog(dialog)
  })

  initFormDialog('newOrder', ({ customer, total, status }) => {
    const row = document.getElementById('orderRow').content.firstElementChild.cloneNode(true)
    const texts = {
      id: `#${Math.max(...[...body.rows].map((r) => amount(orderId(r)))) + 1}`,
      customer,
      total: money(Number(total)),
      date: today(),
    }
    row.querySelectorAll('[data-f]').forEach((el) => { el.textContent = texts[el.dataset.f] })
    setStatus(row, status)
    const box = row.querySelector('[data-row-check]')
    box.setAttribute('aria-label', `Select ${texts.id}`)

    body.prepend(row)
    clearOrderFilters()
    const all = document.querySelector('[data-orders-total]')
    all.textContent = (amount(all.textContent) + 1).toLocaleString('en-GB')
    return box
  })
}

/* "Edit profile": name, initials and email, wherever this page shows them. */
const initProfile = () => {
  initFormDialog('editProfile', (values, form) => {
    document.querySelectorAll('[data-profile]').forEach((el) => { el.textContent = values[el.dataset.profile] })
    const names = values.name.split(/\s+/)
    const initials = [names[0], ...names.slice(1).slice(-1)].map((n) => [...n][0]).join('').toUpperCase()
    document.querySelectorAll('.avatar-initials').forEach((el) => { el.textContent = initials })
    // The next "Cancel" goes back to these.
    Object.entries(values).forEach(([name, value]) => { form.elements[name].defaultValue = value })
  })
}

/* "Change plan": the button in the dialog says what it is going to do. */
const initPlan = () => {
  const form = document.getElementById('changePlanForm')
  const name = document.querySelector('[data-plan-name]')
  if (!form || !name) return

  const label = () => {
    const plan = form.elements.plan.value
    document.querySelector('[data-plan-go]').textContent = `${plan === name.textContent ? 'Keep' : 'Change to'} ${plan}`
  }
  form.addEventListener('change', label)
  form.addEventListener('reset', () => setTimeout(label))

  initFormDialog('changePlan', ({ plan }) => {
    form.elements.plan.forEach((radio) => {
      radio.defaultChecked = radio.value === plan
      if (radio.value === plan) document.querySelector('[data-plan-price]').textContent = radio.dataset.price
    })
    name.textContent = plan
  })

  document.querySelector('[data-delete]')?.addEventListener('click', () => {
    document.querySelector('[data-deleted]').hidden = false
  })
}

/* CSV files, made in the browser. A cell that begins with = + - or @ gets an
   apostrophe in front, because a spreadsheet would run it as a formula. */
const csvCell = (text) => {
  const cell = text.trim()
  return `"${(/^[=+\-@]/.test(cell) ? `'${cell}` : cell).replaceAll('"', '""')}"`
}

const saveCsv = (name, rows) => {
  const csv = rows.map((row) => row.map(csvCell).join(',')).join('\r\n')
  const link = document.createElement('a')
  // The mark at the start tells Excel that the text is UTF-8.
  link.href = URL.createObjectURL(new Blob([`\uFEFF${csv}\r\n`], { type: 'text/csv;charset=utf-8' }))
  link.download = `${name}-${today()}.csv`
  link.click()
  setTimeout(() => URL.revokeObjectURL(link.href), 10_000)
}

/* What each "Export" button puts in its file: a name, the headings and the rows.
   Money comes without £ and commas, ready for a sum. */
const orderRows = (rows) => [
  ['Order', 'Customer', 'Status', 'Date', 'Total (GBP)'],
  ...[...rows].filter((r) => !r.hidden).map((r) => [
    orderId(r), cell(r, 'Customer'), cell(r, 'Status'), cell(r, 'Date'), amount(cell(r, 'Total')).toFixed(2),
  ]),
]

const EXPORTS = {
  orders: () => ['orders', orderRows(document.querySelectorAll('[data-selectable] tbody tr'))],
  recent: () => ['recent-orders', orderRows(document.querySelectorAll('#recentOrders tbody tr'))],
  figures: () => ['key-figures', [
    ['Figure', 'Value', 'Change vs last month'],
    ...[...document.querySelectorAll('.stat-label')].map((label) => {
      const delta = label.parentElement.querySelector('.stat-delta')
      return [
        label.textContent,
        label.parentElement.querySelector('.stat-figure').textContent,
        `${delta.classList.contains('down') ? 'down' : 'up'} ${delta.textContent.trim().split(' ')[0]}`,
      ]
    }),
  ]],
  // The period that is on show: week, quarter or year.
  revenue: () => {
    const { span, step, now, before } = REVENUE[document.querySelector('[data-period][aria-pressed="true"]').dataset.period]
    return [`revenue-${span.replaceAll(' ', '-')}`, [
      [`${step} (1 = oldest)`, 'This year (GBP)', 'Last year (GBP)'],
      ...now.map((value, i) => [String(i + 1), String(value), String(before[i])]),
    ]]
  },
  invoices: () => ['invoices', [
    ['Invoice', 'Date', 'Plan', 'Amount (GBP)'],
    ...[...document.querySelectorAll('#invoices tbody tr')].map((r) => [
      r.querySelector('th').textContent, r.querySelector('time').dateTime, cell(r, 'Plan'), amount(cell(r, 'Amount')).toFixed(2),
    ]),
  ]],
}

const initExport = () => {
  document.querySelectorAll('[data-export]').forEach((button) => {
    button.addEventListener('click', () => {
      saveCsv(...EXPORTS[button.dataset.export]())
      // In a menu the button is gone now, so the focus goes to what opened it.
      button.closest('.menu')?.previousElementSibling.focus()
    })
  })
}

onReady(() => {
  initBase()
  initRail()
  initFilter()
  initPeriod()
  initSelect()
  initOrders()
  initProfile()
  initPlan()
  initExport()
})
