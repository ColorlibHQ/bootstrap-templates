/*
 * Perennial: scripts of the template. One function for each part of a page.
 *   initProcess()       the plate that grows with the chosen stage
 *   initCalendar()      twelve months for a trade, and the .ics download
 *   initJournalFilter() topic and search on blog.html, kept in the address
 *   initCopyLink()      copy button on the reading page
 */
import { initBase, onReady } from './base.js'
import { TRADES } from './calendar-data.js'

/* ------------------------------------------------------------ process */

const initProcess = () => {
  const growth = document.querySelector('.growth')
  if (!growth) return

  const list = growth.querySelector('.stage-tabs')
  const tabs = [...growth.querySelectorAll('.stage-tab')]
  const panels = tabs.map((tab) => document.getElementById(tab.hash.slice(1)))

  const show = (stage, focus = false) => {
    growth.dataset.stage = stage
    tabs.forEach((tab, i) => {
      const on = i + 1 === stage
      tab.setAttribute('aria-selected', String(on))
      tab.tabIndex = on ? 0 : -1
      panels[i].hidden = !on
      if (on && focus) tab.focus()
    })
  }

  // Without this script the page shows the full plant and all four texts.
  list.setAttribute('role', 'tablist')
  list.setAttribute('aria-label', 'Stages of the work')
  panels[0].parentElement.classList.add('is-tabs')
  tabs.forEach((tab, i) => {
    tab.setAttribute('role', 'tab')
    tab.setAttribute('aria-controls', panels[i].id)
    panels[i].setAttribute('role', 'tabpanel')
    panels[i].tabIndex = 0
  })

  const wide = window.matchMedia('(width >= 1024px)')
  const orient = () => list.setAttribute('aria-orientation', wide.matches ? 'vertical' : 'horizontal')
  wide.addEventListener('change', orient)
  orient()

  list.addEventListener('click', (e) => {
    const tab = e.target.closest('.stage-tab')
    if (!tab) return
    e.preventDefault()
    show(Number(tab.dataset.stage))
  })

  list.addEventListener('keydown', (e) => {
    const now = Number(growth.dataset.stage)
    const to = {
      ArrowDown: now % 4 + 1,
      ArrowRight: now % 4 + 1,
      ArrowUp: (now + 2) % 4 + 1,
      ArrowLeft: (now + 2) % 4 + 1,
      Home: 1,
      End: 4,
      ' ': now
    }[e.key]
    if (!to) return
    e.preventDefault()
    show(to, true)
  })

  growth.querySelectorAll('.stage-next').forEach((button) => {
    button.hidden = false
    button.addEventListener('click', () => {
      show(Number(button.dataset.stage), true)
      // On a phone the drawing stands above the text: bring it back into view.
      if (!wide.matches) list.scrollIntoView({ block: 'start' })
    })
  })

  show(1)
}

/* ----------------------------------------------------------- calendar */

const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
const DAY = 864e5
const utc = (y, m, d) => new Date(Date.UTC(y, m, d))
const addDays = (date, n) => new Date(date.getTime() + n * DAY)
const short = (date) => `${date.getUTCDate()} ${MONTHS[date.getUTCMonth()].slice(0, 3)}`

/* Easter Sunday, Gregorian calendar */
const easter = (y) => {
  const a = y % 19, b = Math.floor(y / 100), c = y % 100
  const h = (19 * a + b - Math.floor(b / 4) - Math.floor((b - Math.floor((b + 8) / 25) + 1) / 3) + 15) % 30
  const l = (32 + 2 * (b % 4) + 2 * Math.floor(c / 4) - h - (c % 4)) % 7
  const m = Math.floor((a + 11 * h + 22 * l) / 451)
  const n = h + l - 7 * m + 114
  return utc(y, Math.floor(n / 31) - 1, (n % 31) + 1)
}

const HOLIDAYS = {
  mothers: (y) => addDays(easter(y), -21),
  fathers: (y) => utc(y, 5, 15 + (7 - utc(y, 5, 1).getUTCDay()) % 7)
}

/* "Goes out on": a day of the month, or for example 'mothers-10' */
const outDate = (rule, year, month) => {
  if (typeof rule === 'number') return utc(year, month, rule)
  const [name, days] = rule.split('-')
  return addDays(HOLIDAYS[name](year), -Number(days))
}

const today = () => {
  const now = new Date()
  return utc(now.getFullYear(), now.getMonth(), now.getDate())
}

/* The next twelve months for a trade, beginning with next month */
const planYear = (trade) => {
  const now = today()
  return Array.from({ length: 12 }, (_, i) => {
    const first = utc(now.getUTCFullYear(), now.getUTCMonth() + 1 + i, 1)
    const month = first.getUTCMonth(), year = first.getUTCFullYear()
    const [topic, note, rule, weeks] = TRADES[trade].months[month]
    const out = outDate(rule, year, month)
    return { month, year, topic, note, weeks, out, start: addDays(out, -7 * weeks) }
  })
}

/* iCalendar text: CRLF line ends, escaped text, lines of at most 75 bytes */
const icsText = (s) => s.replace(/\\/g, '\\\\').replace(/;/g, '\\;').replace(/,/g, '\\,').replace(/\n/g, '\\n')
const icsDate = (d) => d.toISOString().slice(0, 10).replace(/-/g, '')
const icsFold = (line) => {
  const size = (s) => new TextEncoder().encode(s).length
  const out = []
  let part = ''
  for (const char of line) {
    if (size(part + char) > 74) { out.push(part); part = ' ' }
    part += char
  }
  return [...out, part].join('\r\n')
}

const buildIcs = (trade, plan) => {
  const stamp = new Date().toISOString().replace(/[-:]|\.\d+/g, '')
  const entry = (kind, item, date, title, text) => [
    'BEGIN:VEVENT',
    `UID:${trade}-${item.year}-${String(item.month + 1).padStart(2, '0')}-${kind}@perennial.example.com`,
    `DTSTAMP:${stamp}`,
    `DTSTART;VALUE=DATE:${icsDate(date)}`,
    `DTEND;VALUE=DATE:${icsDate(addDays(date, 1))}`,
    `SUMMARY:${icsText(title)}`,
    `DESCRIPTION:${icsText(text)}`,
    'TRANSP:TRANSPARENT',
    'BEGIN:VALARM',
    'ACTION:DISPLAY',
    `DESCRIPTION:${icsText(title)}`,
    'TRIGGER:PT9H',
    'END:VALARM',
    'END:VEVENT'
  ]
  const lines = [
    'BEGIN:VCALENDAR',
    'VERSION:2.0',
    'PRODID:-//Perennial//Trade calendar//EN',
    'CALSCALE:GREGORIAN',
    'METHOD:PUBLISH',
    `X-WR-CALNAME:${icsText(`${TRADES[trade].name}: campaigns`)}`,
    ...plan.flatMap((item) => [
      ...entry('start', item, item.start, `Start: ${item.topic}`, `${item.note}\nGoes out on ${short(item.out)}, in ${item.weeks} weeks.`),
      ...entry('out', item, item.out, `Goes out: ${item.topic}`, item.note)
    ]),
    'END:VCALENDAR'
  ]
  return lines.map(icsFold).join('\r\n') + '\r\n'
}

const saveFile = (name, text, type) => {
  const link = document.createElement('a')
  link.href = URL.createObjectURL(new Blob([text], { type }))
  link.download = name
  document.body.append(link)
  link.click()
  link.remove()
  window.setTimeout(() => URL.revokeObjectURL(link.href), 1000)
}

const initCalendar = () => {
  const form = document.getElementById('calendarForm')
  const year = document.getElementById('year')
  if (!form || !year) return

  const status = document.getElementById('calendarStatus')
  const save = document.getElementById('calendarSave')
  const ask = document.getElementById('calendarAsk')
  const params = new URLSearchParams(location.search)
  const BUD = '<svg viewBox="0 0 30 30" aria-hidden="true"><path d="M15 1c4 3 5 7 4 10 3-3 7-3 10 0 0 5-4 8-9 7 3 3 3 7 1 10-3 0-5-3-6-7-1 4-3 7-6 7-2-3-2-7 1-10-5 1-9-2-9-7 3-3 7-3 10 0-1-3 0-7 4-10Z"/><circle class="bud-tip" cx="15" cy="15" r="3.2"/></svg>'
  let trade = TRADES[params.get('trade')] ? params.get('trade') : form.elements.trade.value
  let plan = []

  const chosen = () => plan.filter((_, i) => form.querySelector(`#month-${i}`)?.checked)

  const count = () => {
    const n = chosen().length
    const late = chosen().filter((item) => item.start < today()).length
    status.textContent = n
      ? `${TRADES[trade].name}: ${n} ${n === 1 ? 'campaign' : 'campaigns'} chosen.${late ? ` ${late} should have started already, so make ${late === 1 ? 'it' : 'them'} smaller.` : ''}`
      : 'No month is chosen. Tick at least one to download the file.'
    save.disabled = !n
  }

  const draw = () => {
    plan = planYear(trade)
    // The scale runs for fifteen months: three before the first entry.
    const from = utc(plan[0].year, plan[0].month - 3, 1)
    const to = utc(plan[0].year, plan[0].month + 12, 1)
    const at = (d) => `${(Math.min(1, Math.max(0, (d - from) / (to - from))) * 100).toFixed(2)}%`
    const ticks = Array.from({ length: 15 }, (_, i) => utc(from.getUTCFullYear(), from.getUTCMonth() + i, 1))
      .map((d) => `<span style="left: ${at(d)}">${MONTHS[d.getUTCMonth()].slice(0, 3)}</span>`).join('')
    const now = today()

    year.innerHTML = `
      <div class="year-axis" aria-hidden="true"><div class="year-ticks">${ticks}</div></div>
      <ol class="year-list" style="--now: ${at(now)}">${plan.map((p, i) => `
        <li class="month" style="--from: ${at(p.start)}; --to: ${at(p.out)}">
          <label class="month-pick"><input class="check" type="checkbox" id="month-${i}" checked aria-label="Include ${MONTHS[p.month]}: ${p.topic}"></label>
          <p class="month-name">${MONTHS[p.month]} <small>${p.year}</small></p>
          <div class="month-topic"><h3>${p.topic}</h3><p>${p.note}</p></div>
          <div class="month-lead">
            <div class="month-bar" aria-hidden="true"><i></i>${BUD}</div>
            <p class="month-dates${i > 5 ? ' at-end' : ''}">${p.start < now ? `<span class="late">Start now</span> (${short(p.start)})` : `<b>Start ${short(p.start)}</b>`}, out ${short(p.out)}, ${p.weeks} weeks</p>
          </div>
        </li>`).join('')}
      </ol>`

    if (ask) ask.dataset.trade = trade
    count()
  }

  form.elements.trade.value = trade
  draw()

  form.addEventListener('change', (e) => {
    if (e.target.name === 'trade') {
      trade = e.target.value
      const url = new URL(location.href)
      url.searchParams.set('trade', trade)
      history.replaceState(history.state, '', url)
      draw()
      return
    }
    e.target.closest('.month')?.classList.toggle('is-off', !e.target.checked)
    count()
  })

  form.addEventListener('submit', (e) => {
    e.preventDefault()
    const items = chosen()
    if (!items.length) return
    const first = plan[0]
    saveFile(`perennial-${trade}-${first.year}-${String(first.month + 1).padStart(2, '0')}.ics`, buildIcs(trade, items), 'text/calendar;charset=utf-8')
    status.textContent = `Saved: ${items.length} ${items.length === 1 ? 'campaign' : 'campaigns'}, ${items.length * 2} entries. Open the file to add them to your calendar.`
  })

  // Carry the trade and the wish over into the contact form.
  ask?.addEventListener('click', () => {
    const contact = document.getElementById('contactForm')
    if (!contact) return
    contact.elements.trade.value = trade
    contact.elements.subject.value = 'One campaign a month'
  })
}

/* ------------------------------------------------------------ journal */

const initJournalFilter = () => {
  const form = document.getElementById('blogFilter')
  const list = document.getElementById('postList')
  if (!form || !list) return

  const rows = [...list.children]
  const texts = rows.map((row) => row.textContent.toLowerCase().replace(/’/g, '\''))
  const counter = document.getElementById('blogCount')
  const empty = document.getElementById('blogEmpty')

  // Chrome and Safari ignore an empty value set on the group, so tick the radio itself.
  const setTopic = (value) => {
    const radios = [...form.elements.topic]
    const match = radios.find((radio) => radio.value === value) ?? radios[0]
    match.checked = true
  }

  const apply = () => {
    const topic = form.elements.topic.value
    const words = form.elements.q.value.toLowerCase().replace(/’/g, '\'').split(/\s+/).filter(Boolean)
    let n = 0
    rows.forEach((row, i) => {
      const on = (!topic || row.dataset.topic === topic) && words.every((word) => texts[i].includes(word))
      row.hidden = !on
      n += on
    })
    counter.textContent = n === rows.length ? `${n} pieces` : `${n} of ${rows.length} pieces`
    empty.hidden = n > 0
    list.hidden = n === 0
  }

  const read = () => {
    const params = new URLSearchParams(location.search)
    setTopic(params.get('topic') ?? '')
    form.elements.q.value = params.get('q') ?? ''
    apply()
  }

  // A new topic is a step the back button can undo; typing only changes the address.
  const write = (step) => {
    const url = new URL(location.href)
    for (const name of ['topic', 'q']) {
      const value = form.elements[name].value.trim()
      value ? url.searchParams.set(name, value) : url.searchParams.delete(name)
    }
    if (url.href !== location.href) history[step ? 'pushState' : 'replaceState'](null, '', url)
    apply()
  }

  form.addEventListener('change', (e) => { if (e.target.name === 'topic') write(true) })
  form.elements.q.addEventListener('input', () => write(false))
  form.addEventListener('submit', (e) => { e.preventDefault(); write(false) })
  document.getElementById('blogReset')?.addEventListener('click', () => {
    setTopic('')
    form.elements.q.value = ''
    write(true)
    form.elements.q.focus()
  })
  window.addEventListener('popstate', read)
  read()
}

const initCopyLink = () => {
  const button = document.querySelector('[data-copy-link]')
  const status = document.querySelector('[data-copy-status]')
  if (!button) return

  const label = button.textContent
  button.addEventListener('click', async () => {
    const link = location.href.split('#')[0]
    let text = 'Link copied'
    try { await navigator.clipboard.writeText(link) } catch { text = 'Copy it from the address bar' }
    button.textContent = text
    if (status) status.textContent = text
    window.setTimeout(() => { button.textContent = label }, 2500)
  })
}

onReady(() => {
  initBase()
  initProcess()
  initCalendar()
  initJournalFilter()
  initCopyLink()
})
