/*!
 * Northstar — Bootstrap 6 SaaS analytics dashboard
 */

import { initBase, onReady } from './base.js'

const gbp = (n, dp = 0) => {
  const abs = Math.abs(n)
  if (abs >= 1_000_000) return `${n < 0 ? '−' : ''}£${(abs / 1_000_000).toFixed(2)}m`
  if (abs >= 10_000) return `${n < 0 ? '−' : ''}£${Math.round(abs / 1000)}k`
  return `${n < 0 ? '−' : ''}£${abs.toLocaleString('en-GB', { maximumFractionDigits: dp })}`
}

// Whole pounds, for the bridge: rounded thousands do not add up on screen.
const gbpFull = (n) => `${n < 0 ? '−' : ''}£${Math.round(Math.abs(n)).toLocaleString('en-GB')}`

const pct = (n, dp = 1) => `${n >= 0 ? '' : '−'}${Math.abs(n).toFixed(dp)}%`

/* The date range, doing what it says.
 *
 * Every dashboard template ships a "Last 30 days" control that is decorative —
 * the numbers beside it are typed into the markup, so changing it changes
 * nothing. Here the whole page is derived from one 90-day series that travels
 * on <body>, and the range picks the window. KPIs, deltas, the chart path, the
 * axis labels and the MRR waterfall are all recomputed together, so they cannot
 * describe different periods.
 */
const initRange = () => {
  let data
  try { data = JSON.parse(document.body.dataset.series) } catch { return }
  const days = data?.days
  if (!Array.isArray(days) || !days.length) return

  const buttons = [...document.querySelectorAll('[data-range]')]

  const sum = (rows, key) => rows.reduce((s, d) => s + d[key], 0)

  const render = (n) => {
    const window_ = days.slice(-n)
    // The comparison window is the equal-length period immediately before, so a
    // delta always compares like with like rather than against a fixed month.
    const prev = days.slice(-n * 2, -n)

    const opening = days[days.length - n - 1]?.m ?? data.opening
    const closing = window_[window_.length - 1].m
    const movements = ['n', 'e', 'r', 'c', 'k']
    const moved = Object.fromEntries(movements.map((k) => [k, sum(window_, k)]))
    const net = movements.reduce((s, k) => s + moved[k], 0)

    const signups = sum(window_, 's')
    const prevSignups = prev.length ? sum(prev, 's') : signups
    const grossChurn = opening ? (-moved.k / opening) * 100 : 0
    const growth = moved.n + moved.e + moved.r
    const losses = -(moved.c + moved.k)

    // `null` means "this figure has no meaningful delta"; `undefined` means
    // there is no earlier window to compare against at all. The 90-day range
    // hits the second case, and printing "▲ 0.0%" there would invent a
    // comparison that does not exist.
    const comparable = prev.length > 0
    const change = (a, b) => (comparable && b ? ((a - b) / b) * 100 : undefined)

    const figures = {
      mrr: [gbp(closing), change(closing, opening)],
      arr: [gbp(closing * 12), change(closing, opening)],
      net: [gbp(net), null],
      signups: [signups.toLocaleString('en-GB'), change(signups, prevSignups)],
      churn: [pct(grossChurn), null],
      quick: [losses ? (growth / losses).toFixed(1) : '—', null],
    }

    document.querySelectorAll('[data-kpi]').forEach((el) => {
      const f = figures[el.dataset.kpi]
      if (!f) return
      el.querySelector('[data-value]').textContent = f[0]
      const d = el.querySelector('[data-delta]')
      const [, delta] = f
      if (delta === undefined) { d.textContent = 'no earlier period to compare'; d.className = 'kpi-delta mb-0 is-flat'; return }
      if (delta === null) { d.textContent = `over ${n} days`; d.className = 'kpi-delta mb-0 is-flat'; return }
      d.textContent = `${delta >= 0 ? '▲' : '▼'} ${pct(delta)} vs previous ${n} days`
      d.className = `kpi-delta mb-0 ${delta >= 0 ? 'is-up' : 'is-down'}`
    })

    // Chart. Drawn from the window rather than a fixed path in the markup —
    // that is the whole point of the control.
    const vals = window_.map((d) => d.m)
    const lo = Math.min(...vals)
    const hi = Math.max(...vals)
    const span = (hi - lo) || 1
    const W = 640
    const H = 200
    const step = W / (vals.length - 1 || 1)
    const xy = vals.map((v, i) => [i * step, H - 8 - ((v - lo) / span) * (H - 30)])
    const line = xy.map(([x, y], i) => `${i ? 'L' : 'M'}${x.toFixed(1)},${y.toFixed(1)}`).join(' ')

    document.querySelectorAll('[data-chart-line]').forEach((p) => p.setAttribute('d', line))
    document.querySelectorAll('[data-chart-area]').forEach((p) =>
      p.setAttribute('d', `${line} L${W},${H} L0,${H} Z`))

    document.querySelectorAll('[data-axis-start]').forEach((e) => { e.textContent = `${n}d ago` })
    document.querySelectorAll('[data-axis-mid]').forEach((e) => { e.textContent = `${Math.round(n / 2)}d ago` })
    document.querySelectorAll('[data-range-label]').forEach((e) => { e.textContent = `Last ${n} days` })

    // Waterfall. Opening plus every movement must equal closing — if it ever
    // does not, the arithmetic is wrong and the page says so rather than
    // quietly printing a bridge that does not reconcile.
    const peak = Math.max(...movements.map((k) => Math.abs(moved[k])), 1)
    document.querySelectorAll('[data-waterfall]').forEach((wf) => {
      wf.querySelectorAll('[data-wf]').forEach((row) => {
        const key = row.dataset.wf
        const out = row.querySelector('[data-v]')
        const bar = row.querySelector('.wf-bar i')
        if (key === 'opening') { out.textContent = gbpFull(opening); return }
        if (key === 'closing') { out.textContent = gbpFull(closing); return }
        const v = moved[key]
        out.textContent = `${v >= 0 ? '+' : '−'}${gbpFull(Math.abs(v))}`
        if (bar) bar.style.setProperty('--w', `${(Math.abs(v) / peak) * 100}%`)
      })
    })

    const reconciles = Math.round(opening + net) === Math.round(closing)
    document.querySelectorAll('[data-wf-check]').forEach((e) => {
      e.textContent = reconciles
        ? `${gbpFull(opening)} + ${gbpFull(net)} net = ${gbpFull(closing)} — reconciles.`
        : 'These movements do not reconcile with the closing balance.'
      e.classList.toggle('is-bad', !reconciles)
    })
  }

  buttons.forEach((b) => {
    b.addEventListener('click', () => {
      buttons.forEach((o) => {
        const on = o === b
        o.classList.toggle('is-on', on)
        o.setAttribute('aria-pressed', String(on))
      })
      render(Number(b.dataset.range))
    })
  })

  const active = buttons.find((b) => b.classList.contains('is-on'))
  render(Number(active?.dataset.range ?? 30))
}

/* Customer search. The box in the header works on every page: on the customers
 * page it filters the table as you type, everywhere else Enter opens that page
 * with the same search (?q=…). The filter box above the table is the same
 * search, so the two always show the same words.
 *
 * It matches the whole row. Every word has to occur, in any order.
 */

/* No capitals, accents or thousands commas: "1450" finds "£1,450". */
const plain = (text) => text.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase()
  .replace(/(\d),(?=\d{3})/g, '$1').replace(/&/g, ' and ')

const initSearch = () => {
  const form = document.querySelector('[data-site-search]')
  const filter = document.querySelector('[data-filter]')
  const table = filter && document.querySelector(filter.dataset.filter)
  const note = document.querySelector('[data-find-note]')
  if (!form || !table || !note) return

  const fields = [form.elements.q, filter]
  const rows = [...table.querySelectorAll('tbody tr')]
  const count = document.querySelector('[data-filter-count]')
  const exporter = document.querySelector('[data-export]')

  const search = (typed) => {
    fields.forEach((f) => { if (f.value !== typed) f.value = typed })
    const words = plain(typed).split(/\s+/).filter(Boolean)
    let shown = 0
    rows.forEach((r) => {
      const text = plain(r.textContent)
      const hit = words.every((w) => text.includes(w))
      r.hidden = !hit
      if (hit) shown += 1
    })
    if (count) count.textContent = shown
    if (exporter) exporter.disabled = !shown

    note.hidden = !words.length
    note.querySelector('[data-find-text]').textContent = !words.length ? '' : shown
      ? `Found ${shown} of ${rows.length} customers for “${typed.trim()}”.`
      : `No customer found for “${typed.trim()}”.`
    if (!words.length && location.search) history.replaceState(null, '', location.pathname)
  }

  fields.forEach((f) => f.addEventListener('input', () => search(f.value)))
  form.addEventListener('submit', (e) => e.preventDefault())
  note.querySelector('[data-find-clear]').addEventListener('click', () => {
    search('')
    filter.focus()
  })

  search(new URLSearchParams(location.search).get('q') ?? '')
  // After "Back" or a reload some browsers put the old words into the boxes again.
  window.addEventListener('pageshow', () => search(filter.value))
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
  // sv-SE writes a date as 2026-12-31.
  link.download = `${name}-${new Date().toLocaleDateString('sv-SE')}.csv`
  link.click()
  setTimeout(() => URL.revokeObjectURL(link.href), 10_000)
}

/* "Export CSV" on the customers page: the rows on show, so a search narrows the
   file too. The money comes without £ and commas, ready for a sum. */
const initExport = () => {
  const table = document.getElementById('custTable')
  const button = document.querySelector('[data-export]')
  if (!table || !button) return

  button.addEventListener('click', () => {
    const rows = [...table.tBodies[0].rows].filter((r) => !r.hidden)
      .map((r) => [...r.cells].map((c) => (c.dataset.cell === 'MRR' ? c.textContent.replace(/[£,]/g, '') : c.textContent)))
    saveCsv('customers', [['Customer', 'Plan', 'MRR (GBP)', 'Months', 'Health', 'Status'], ...rows])
  })
}

onReady(() => {
  initBase()
  initRange()
  initSearch()
  initExport()
})
