/*!
 * Cadence — Bootstrap 6 CRM dashboard
 */

import { Dialog } from 'bootstrap'
import { initBase, onReady } from './base.js'

const gbp = (n) => n.toLocaleString('en-GB', {
  style: 'currency', currency: 'GBP', maximumFractionDigits: 0,
})

const short = (n) => (n >= 1_000_000 ? `£${(n / 1_000_000).toFixed(2)}m` : `£${Math.round(n / 1000)}k`)

/* A copy of a <template> with the given texts in its [data-f] places. */
const fromTemplate = (id, texts) => {
  const el = document.getElementById(id).content.firstElementChild.cloneNode(true)
  el.querySelectorAll('[data-f]').forEach((n) => { n.textContent = texts[n.dataset.f] })
  return el
}

/* Bootstrap ignores hide() while a dialog is still opening: then close it right after. */
const closeDialog = (dialog) => {
  const instance = Dialog.getOrCreateInstance(dialog)
  instance.hide()
  if (dialog.open && !dialog.classList.contains('hiding')) {
    dialog.addEventListener('shown.bs.dialog', () => instance.hide(), { once: true })
  }
}

/* The "New deal", "Task" and "Contact" dialogs. The form checks itself, hands its
   values to the page and closes; `add` returns the element that gets the focus.
   Nothing is stored: send the values to your server here. */
const initAddForm = (id, add) => {
  const dialog = document.getElementById(id)
  const form = dialog?.querySelector('form')
  if (!form) return

  // The dialog takes a moment to close: a double click must not add the entry twice.
  let sent = false

  form.addEventListener('submit', (e) => {
    e.preventDefault()
    if (sent) return
    if (!form.checkValidity()) {
      form.querySelector(':invalid')?.focus()
      return
    }
    sent = true
    const texts = [...new FormData(form)].map(([k, v]) => [k, v.trim()])
    const added = add(Object.fromEntries(texts))
    dialog.addEventListener('hidden.bs.dialog', () => added.focus(), { once: true })
    closeDialog(dialog)
  })

  // Sent or cancelled, the next one starts empty.
  dialog.addEventListener('hidden.bs.dialog', () => {
    form.reset()
    sent = false
  })

  // The overview links to pipeline.html#newDeal.
  if (location.hash === `#${id}`) {
    history.replaceState(null, '', location.pathname + location.search)
    // Closing the dialog gives the focus back to what had it before.
    document.querySelector(`[data-bs-target="#${id}"]`)?.focus()
    Dialog.getOrCreateInstance(dialog).show()
  }
}

/* Sidebar rail. Remembered, because a collapsed sidebar that springs back open
   on every navigation is worse than one that never collapsed. */
const initRail = () => {
  const btn = document.getElementById('railToggle')
  const side = document.getElementById('side')
  if (!btn || !side) return

  const apply = (on) => {
    document.body.classList.toggle('is-rail', on)
    btn.setAttribute('aria-pressed', String(on))
    btn.setAttribute('aria-label', on ? 'Expand sidebar' : 'Collapse sidebar')
  }
  let railed = false
  try { railed = localStorage.getItem('cadence-rail') === '1' } catch { /* storage blocked */ }
  apply(railed)

  btn.addEventListener('click', () => {
    const on = !document.body.classList.contains('is-rail')
    try { localStorage.setItem('cadence-rail', on ? '1' : '0') } catch { /* storage blocked */ }
    apply(on)
  })
}

/* Weighted pipeline board.
 *
 * Every CRM template ships a kanban board with a pipeline total printed above
 * it that never changes, because the number is typed into the HTML. This one
 * derives it: each stage carries a win probability, each deal a value, and the
 * forecast is the sum of value × probability across every open deal. Move a
 * deal and all four figures follow.
 *
 * The data lives on the elements, so there is no parallel copy in the script to
 * fall out of sync with the DOM after a drag.
 *
 * Deals move by drag OR by keyboard — the arrow buttons on each card, and the
 * left/right arrow keys when a card has focus. Kanban demos almost universally
 * ship drag-only, which makes the central feature unusable without a mouse.
 */
const initBoard = () => {
  const board = document.querySelector('[data-board]')
  if (!board) return

  const columns = [...board.querySelectorAll('.col-stage')]
  const out = {
    total: document.querySelector('[data-board-total]'),
    weighted: document.querySelector('[data-board-weighted]'),
    count: document.querySelector('[data-board-count]'),
    stalled: document.querySelector('[data-board-stalled]'),
  }

  const recalc = () => {
    let total = 0
    let weighted = 0
    let count = 0
    let stalled = 0

    columns.forEach((col) => {
      const closed = col.hasAttribute('data-closed')
      const prob = Number(col.dataset.prob) / 100
      const expected = Number(col.dataset.expected)
      const deals = [...col.querySelectorAll('.deal')]
      const sum = deals.reduce((s, d) => s + Number(d.dataset.value), 0)

      col.querySelector('[data-stage-count]').textContent = deals.length
      col.querySelector('[data-stage-sum]').textContent = deals.length ? short(sum) : '—'

      deals.forEach((d) => {
        // Expected age is a property of the stage, so a deal that moves is
        // re-judged against its new column rather than the one it came from.
        const isStalled = expected > 0 && Number(d.dataset.days) > expected
        d.querySelector('.deal-age')?.classList.toggle('is-stalled', isStalled)
        if (!closed && isStalled) stalled += 1
      })

      if (closed) return
      total += sum
      weighted += sum * prob
      count += deals.length
    })

    if (out.total) out.total.textContent = short(total)
    if (out.weighted) out.weighted.textContent = short(weighted)
    if (out.count) out.count.textContent = String(count)
    if (out.stalled) out.stalled.textContent = String(stalled)
  }

  const move = (card, dir) => {
    const from = card.closest('.col-stage')
    const to = columns[columns.indexOf(from) + dir]
    if (!to) return
    to.querySelector('[data-drop]').append(card)
    recalc()
    card.focus()
  }

  board.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-move]')
    if (!btn) return
    move(btn.closest('.deal'), Number(btn.dataset.move))
  })

  board.addEventListener('keydown', (e) => {
    if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return
    const card = e.target.closest('.deal')
    // Only when the card itself has focus — never steal the arrow keys from a
    // button or a field inside it.
    if (!card || e.target !== card) return
    e.preventDefault()
    move(card, e.key === 'ArrowRight' ? 1 : -1)
  })

  let dragging = null

  board.addEventListener('dragstart', (e) => {
    const card = e.target.closest('.deal')
    if (!card) return
    dragging = card
    card.classList.add('is-dragging')
    e.dataTransfer.effectAllowed = 'move'
    // Firefox will not start a drag unless something is set.
    e.dataTransfer.setData('text/plain', card.dataset.deal)
  })

  board.addEventListener('dragend', () => {
    dragging?.classList.remove('is-dragging')
    board.querySelectorAll('.is-over').forEach((el) => el.classList.remove('is-over'))
    dragging = null
  })

  board.querySelectorAll('[data-drop]').forEach((zone) => {
    zone.addEventListener('dragover', (e) => {
      if (!dragging) return
      e.preventDefault()
      e.dataTransfer.dropEffect = 'move'
      zone.classList.add('is-over')
    })
    zone.addEventListener('dragleave', (e) => {
      // Moving between children fires dragleave on the zone; ignore unless the
      // pointer has genuinely left it.
      if (!zone.contains(e.relatedTarget)) zone.classList.remove('is-over')
    })
    zone.addEventListener('drop', (e) => {
      if (!dragging) return
      e.preventDefault()
      zone.classList.remove('is-over')
      zone.append(dragging)
      recalc()
    })
  })

  initAddForm('newDeal', ({ company, contact, value, stage }) => {
    const amount = gbp(Number(value))
    const card = fromTemplate('dealCard', { company, amount, contact: contact || 'No contact yet' })
    card.dataset.deal = `d${Date.now()}`
    card.dataset.value = value
    card.setAttribute('aria-label', `${company}, ${amount}`)
    const [back, forward] = card.querySelectorAll('[data-move]')
    back.setAttribute('aria-label', `Move ${company} back a stage`)
    forward.setAttribute('aria-label', `Move ${company} forward a stage`)

    board.querySelector(`[data-stage="${stage}"] [data-drop]`).prepend(card)
    recalc()
    clearSearch()
    return card
  })

  recalc()
}

/* Search. The box in the header works on every page: on the board and in the
 * contacts table it filters what is there as you type, everywhere else Enter
 * opens the board with the same search (?q=…). The filter box above the contacts
 * is the same search, so the two always show the same words.
 *
 * It matches the whole card or row, not one column, because people search for
 * whatever they remember. Every word has to occur, in any order.
 */

/* No capitals, accents or thousands commas: "21000" finds "£21,000". */
const plain = (text) => text.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase()
  .replace(/(\d),(?=\d{3})/g, '$1').replace(/&/g, ' and ')

/* An owner is shown as initials; the full name is in the title. */
const searchText = (el) => plain([el, ...el.querySelectorAll('[title]')]
  .map((n) => n.title || n.textContent).join(' '))

let clearSearch = () => {}

const initSearch = () => {
  const form = document.querySelector('[data-site-search]')
  const note = document.querySelector('[data-find-note]')
  if (!form || !note) return

  const isBoard = Boolean(document.querySelector('[data-board]'))
  const kind = isBoard ? 'deal' : 'contact'
  const items = () => [...document.querySelectorAll(isBoard ? '[data-board] .deal' : '#contactTable tbody tr')]
  const fields = [form.elements.q, document.querySelector('[data-filter]')].filter(Boolean)
  const count = document.querySelector('[data-filter-count]')
  const total = document.querySelector('[data-filter-total]')
  const exporter = document.querySelector('[data-export]')
  const toBoard = note.querySelector('[data-find-board]')

  const run = (typed) => {
    const words = plain(typed).split(/\s+/).filter(Boolean)
    const all = items()
    const hits = all.filter((el) => {
      const text = words.length ? searchText(el) : ''
      const hit = words.every((w) => text.includes(w))
      el.hidden = !hit
      return hit
    })

    if (count) count.textContent = hits.length
    if (total) total.textContent = all.length
    if (exporter) exporter.disabled = !hits.length

    note.hidden = !words.length
    note.querySelector('[data-find-text]').textContent = !words.length ? '' : hits.length
      ? `Found ${hits.length} of ${all.length} ${kind}s for “${typed.trim()}”.${isBoard ? ' The figures still count every deal.' : ''}`
      : `No ${kind} found for “${typed.trim()}”.`

    if (toBoard) {
      toBoard.hidden = hits.length > 0
      toBoard.href = `pipeline.html?q=${encodeURIComponent(typed.trim())}`
    }

    // The board scrolls sideways, so the first hit can be outside of it.
    if (isBoard && words.length) hits[0]?.scrollIntoView({ block: 'nearest', inline: 'nearest' })
  }

  const search = (typed) => {
    fields.forEach((f) => { if (f.value !== typed) f.value = typed })
    run(typed)
  }

  clearSearch = () => {
    search('')
    if (location.search) history.replaceState(null, '', location.pathname)
  }

  fields.forEach((f) => f.addEventListener('input', () => (f.value.trim() ? search(f.value) : clearSearch())))
  form.addEventListener('submit', (e) => e.preventDefault())
  note.querySelector('[data-find-clear]').addEventListener('click', () => {
    clearSearch()
    // Phones have no search box on the board: go to the first deal there.
    const next = fields.findLast((f) => f.offsetParent) ?? items()[0]
    next.focus()
  })

  search(new URLSearchParams(location.search).get('q') ?? '')
  // After "Back" or a reload some browsers put the old words into the boxes again.
  window.addEventListener('pageshow', () => search(fields.at(-1).value))
}

/* CSV files, made in the browser. A cell that begins with = + - or @ gets an
   apostrophe in front, because a spreadsheet would run it as a formula,
   and a phone number such as +44 as a sum. */
const csvCell = (text) => {
  const cell = text.trim()
  return `"${(/^[=+\-@]/.test(cell) ? `'${cell}` : cell).replaceAll('"', '""')}"`
}

const saveCsv = (name, rows) => {
  const csv = rows.map((row) => row.map(csvCell).join(',')).join('\r\n')
  const link = document.createElement('a')
  // The mark at the start tells Excel that the text is UTF-8.
  link.href = URL.createObjectURL(new Blob([`\uFEFF${csv}\r\n`], { type: 'text/csv;charset=utf-8' }))
  // sv-SE writes a date as 2026-12-31.
  link.download = `${name}-${new Date().toLocaleDateString('sv-SE')}.csv`
  link.click()
  setTimeout(() => URL.revokeObjectURL(link.href), 10_000)
}

/* Contacts: add one, and keep the line under the page title in step. */
const initContacts = () => {
  const body = document.querySelector('#contactTable tbody')
  if (!body) return

  initAddForm('newContact', (values) => {
    const names = values.name.split(/\s+/)
    const row = fromTemplate('contactRow', {
      ...values,
      phone: values.phone || '—',
      initials: [names[0], ...names.slice(1).slice(-1)].map((n) => [...n][0]).join('').toUpperCase(),
    })
    const mail = row.querySelector('a')
    mail.href = `mailto:${values.email}`
    row.querySelector('.chip').classList.add(`chip-${values.status.toLowerCase()}`)

    body.prepend(row)
    clearSearch()
    const companies = [...body.querySelectorAll('[data-cell="Company"]')].map((c) => plain(c.textContent))
    document.querySelector('[data-people]').textContent = body.rows.length
    document.querySelector('[data-companies]').textContent = new Set(companies).size
    return mail
  })

  // The rows on show, so a search narrows the file too.
  document.querySelector('[data-export]')?.addEventListener('click', () => {
    const rows = [...body.rows].filter((r) => !r.hidden).map((r) => {
      const cell = (name) => r.querySelector(`[data-cell="${name}"]`).textContent.trim()
      return [
        r.querySelector('strong').textContent,
        r.querySelector('small').textContent,
        cell('Company'),
        cell('Email'),
        cell('Phone').replace('—', ''),
        cell('Status'),
        r.querySelector('[data-cell="Owner"] [title]').title,
      ]
    })
    saveCsv('contacts', [['Name', 'Job title', 'Company', 'Email', 'Phone', 'Status', 'Owner'], ...rows])
  })
}

/* Open-task count on the overview card. */
const initTasks = () => {
  const list = document.querySelector('[data-tasks]')
  const out = document.querySelector('[data-task-open]')
  if (!list || !out) return

  const render = () => { out.textContent = list.querySelectorAll('input:not(:checked)').length }
  list.addEventListener('change', render)
  render()
  // After "Back" or a reload some browsers put the old ticks into the list again,
  // beside the wrong task if one was added before. Start afresh instead.
  window.addEventListener('pageshow', (e) => {
    if (!e.persisted) list.querySelectorAll('input').forEach((box) => { box.checked = box.defaultChecked })
    render()
  })

  initAddForm('newTask', (values) => {
    const task = fromTemplate('taskRow', values)
    const box = task.querySelector('input')
    box.id = `t${list.children.length}`
    task.querySelector('label').htmlFor = box.id

    // What is due today goes below the other tasks of today, the rest to the end.
    if (values.when === 'Today') {
      task.querySelector('.task-when').classList.add('is-due')
      const due = [...list.children].filter((t) => t.querySelector('.is-due')).at(-1)
      due ? due.after(task) : list.prepend(task)
    } else {
      list.append(task)
    }
    render()
    return box
  })
}

onReady(() => {
  initBase()
  initRail()
  initSearch()
  initBoard()
  initContacts()
  initTasks()
})
