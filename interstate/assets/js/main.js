/* Page features of the Interstate template. One function for each feature;
   every function stops at once when its markup is not on the page. */

import { initBase, onReady } from './base.js'
import { cities, equipment, rate, air, airRules, fees, crew, homes, signStops, terminals, jobs } from './data.js'

const $ = (sel, root = document) => root.querySelector(sel)
const $$ = (sel, root = document) => [...root.querySelectorAll(sel)]
const money = (n) => '$' + Math.round(n).toLocaleString('en-US')
const count = (n) => n.toLocaleString('en-US')
const to10 = (n) => Math.round(n / 10) * 10
const cityName = (key) => `${cities[key].name}, ${cities[key].st}`
const params = () => new URLSearchParams(location.search)
const escape = (s) => s.replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`)

/* ---------------------------------------------------- miles, price, days --- */

/* Straight line on the globe plus 17% for the bends in the road. */
const milesBetween = (a, b) => {
  const rad = (d) => d * Math.PI / 180
  const [p, q] = [cities[a], cities[b]]
  const h = Math.sin(rad(q.lat - p.lat) / 2) ** 2
    + Math.cos(rad(p.lat)) * Math.cos(rad(q.lat)) * Math.sin(rad(q.lon - p.lon) / 2) ** 2
  return to10(2 * 3958.8 * Math.asin(Math.sqrt(h)) * rate.roadFactor)
}

/* One driver: 11 hours of driving at most, then 10 hours off duty. */
const driverHours = (miles, mph) => {
  const out = []
  for (let left = miles / mph; left > 1e-6;) {
    const drive = Math.min(left, rate.driveHours)
    out.push(['drive', drive])
    left -= drive
    if (left > 1e-6) out.push(['rest', rate.restHours])
  }
  return out
}

/* Days after pickup. Wheels roll at noon; docks take freight until 4 pm. */
const arrivalDay = (miles, mph) => {
  const clock = driverHours(miles, mph).reduce((h, [kind, n]) =>
    h + n + (kind === 'drive' && n > rate.breakAfter ? rate.breakHours : 0), rate.pickupHour)
  return Math.floor(clock / 24) + (clock % 24 > rate.dockCloses ? 1 : 0)
}

const weekday = (day) => ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'][day] ?? 'the next Monday'
const range = (a, b, join) => (a === b ? a : `${a} ${join} ${b}`)
const daysText = (miles) => {
  const [a, b] = [arrivalDay(miles, rate.mphFast), arrivalDay(miles, rate.mphSlow)]
  return range(a, b, 'to') + (b > 1 ? ' days' : ' day')
}

/* ------------------------------------------------------ lane-rate estimate --- */

const initRateTool = () => {
  $$('[data-rate-tool]').forEach((form) => {
    const out = (name) => $(`[data-out="${name}"]`, form)
    const { from, to, weight } = form.elements
    const hint = out('msg').textContent
    const q = params()
    if (cities[q.get('from')]) from.value = q.get('from')
    if (cities[q.get('to')]) to.value = q.get('to')
    if (equipment[q.get('equip')]) form.elements.equip.value = q.get('equip')

    const stop = (text, field) => {
      form.classList.add('is-stopped')
      out('msg').textContent = text
      field.setAttribute('aria-invalid', 'true')
      out('price').textContent = '–'
      out('miles').textContent = '–'
      out('when').textContent = '–'
    }

    const show = () => {
      const kind = equipment[form.elements.equip.value]
      const lb = weight.valueAsNumber
      form.classList.remove('is-stopped');
      [from, to, weight].forEach((f) => f.removeAttribute('aria-invalid'))
      $$('[name="equip"]', form).forEach((r) => { r.closest('label').classList.toggle('is-on', r.checked) })
      if (from.value === to.value) return stop('Pick two different cities.', to)
      if (!(lb >= 1)) return stop('Enter the weight of the freight in pounds.', weight)
      if (lb > kind.max) {
        const fits = Object.values(equipment).find((e) => lb <= e.max && e !== kind)
        return stop(`${kind.name} trailers take ${count(kind.max)} pounds at most. ` +
          (fits ? `Choose ${fits.name.toLowerCase()}, or split the load.` : 'Split it over two trucks, or call us about a permit load.'), weight)
      }

      const miles = milesBetween(from.value, to.value)
      const perMile = kind.rate + (lb > rate.heavyFrom ? rate.heavyRate : 0)
      const middle = Math.max(rate.minimum, miles * perMile)
      out('price').textContent = `${money(to10(middle * (1 - rate.spread)))} to ${money(to10(middle * (1 + rate.spread)))}`
      out('miles').textContent = `${count(miles)} miles`
      out('when').textContent = range(weekday(arrivalDay(miles, rate.mphFast)), weekday(arrivalDay(miles, rate.mphSlow)), 'or')
      out('msg').textContent = miles * perMile < rate.minimum ? `Short lane: our minimum of ${money(rate.minimum)} applies.`
        : lb > rate.heavyFrom ? `$${perMile.toFixed(2)} a mile, because the load is over ${count(rate.heavyFrom)} pounds.`
          : lb < rate.partialUnder ? 'This is the price of a whole truck. A small load may share one: ask us.'
            : hint
      out('link').href = `contact.html?${new URLSearchParams({ topic: 'rate', from: from.value, to: to.value, equip: form.elements.equip.value, weight: lb })}#write`

      const log = out('log')
      if (!log) return
      const hours = driverHours(miles, (rate.mphFast + rate.mphSlow) / 2)
      const total = hours.reduce((s, [, n]) => s + n, 0)
      log.innerHTML = hours.map(([k, n]) => `<span class="log-${k}" style="flex-grow:${(n / total * 100).toFixed(1)}"><b>${Math.round(n)} h</b></span>`).join('')
    }

    form.addEventListener('input', show)
    form.addEventListener('submit', (e) => e.preventDefault())
    $('[data-swap]', form)?.addEventListener('click', () => {
      [from.value, to.value] = [to.value, from.value]
      show()
    })
    show()
  })
}

/* Buttons elsewhere on the page that put a trailer into the rate tool. */
const initPickTrailer = () => {
  const form = $('[data-rate-tool]')
  if (!form) return
  $$('[data-pick-trailer]').forEach((link) => link.addEventListener('click', () => {
    form.elements.equip.value = link.dataset.pickTrailer
    form.dispatchEvent(new Event('input'))
  }))
}

/* --------------------------------------------------- terminal mileage sign --- */

const initMileageSign = () => {
  const root = $('[data-mileage]')
  if (!root) return
  const title = $('[data-mileage-from]', root)
  const list = $('[data-mileage-list]', root)
  const map = $('[data-map]', root)

  const show = (key) => {
    title.textContent = cities[key].name
    list.innerHTML = signStops[key]
      .map((k) => [k, milesBetween(key, k)])
      .sort((a, b) => a[1] - b[1])
      .map(([k, miles]) => `<li><span>${cities[k].name}</span><b class="num">${count(miles)}</b><small>${daysText(miles)}</small></li>`)
      .join('')
    if (!map) return
    const { x, y } = cities[key]
    $('[data-lanes]', map).setAttribute('d', Object.keys(cities).filter((k) => k !== key).map((k) => `M${x} ${y}L${cities[k].x} ${cities[k].y}`).join(''))
    $$('[data-stop]', map).forEach((s) => s.classList.toggle('is-on', s.dataset.stop === key))
  }

  $$('input[name="terminal"]', root).forEach((r) => r.addEventListener('change', () => show(r.value)))
  const on = $('input[name="terminal"]:checked', root)
  if (on && on.value !== 'kc') show(on.value) // the browser kept a choice from before
  $$('[data-stop]', root).filter((s) => terminals[s.dataset.stop]).forEach((s) => s.addEventListener('click', () => {
    const r = $(`input[name="terminal"][value="${s.dataset.stop}"]`, root)
    r.checked = true
    show(r.value)
  }))
}

/* --------------------------------------------------------- shipment lookup ---
   Sample data. Days count from today, so the dates never look old. Connect your
   own system by replacing findLoad() with a request to it. */

const loads = {
  'TR-481207': {
    status: 'On the road', tone: 'go', from: 'kc', to: 'atl', what: 'Dry van, 31,400 lb of packaged cereal',
    line: 'On time. The driver sleeps near the receiver tonight and is at the dock tomorrow morning.', done: 0.46,
    stops: [[-2, '16:05', 'Booked', 'Rate confirmed by email'], [-1, '12:10', 'Picked up in Kansas City', 'Seal 20481, 22 pallets'], [-1, '19:05', 'Stopped for 10 hours', 'Mount Vernon, Illinois'], [1, '08:00', 'Delivery appointment', 'Atlanta, dock 14']]
  },
  'TR-481155': {
    status: 'Held up', tone: 'slow', from: 'slc', to: 'sea', what: 'Flatbed, 44,600 lb of steel joists',
    line: 'I-84 is closed for high wind in eastern Oregon. The new appointment is agreed with the site; the crane is booked for it.', done: 0.52,
    stops: [[-3, '09:40', 'Booked', 'Tarps and corner protectors'], [-1, '12:00', 'Picked up in Salt Lake City', '14 straps, 2 chains'], [-1, '19:40', 'Stopped, road closed', 'Baker City, Oregon'], [2, '07:00', 'New delivery appointment', 'Seattle, was a day earlier']]
  },
  'TR-479830': {
    status: 'At the port', tone: 'wait', from: 'ewr', to: 'col', what: '40-foot high cube, 36,200 lb of floor tiles',
    line: 'Off the ship and through customs. A truck has a pickup slot tomorrow, two days before storage charges would start.', done: 0.04,
    stops: [[-13, '06:30', 'Sailed from Santos', 'Brazil'], [-2, '14:20', 'Unloaded in Newark', 'Container on the terminal'], [-1, '11:45', 'Released by customs', 'No inspection'], [1, '09:30', 'Truck pickup slot', 'Newark, gate 3'], [2, '10:00', 'Delivery', 'Columbus cross-dock']]
  },
  'TR-480966': {
    status: 'Delivered', tone: 'done', from: 'dal', to: 'chi', what: 'Reefer at 34 °F, 38,200 lb of yogurt',
    line: 'Signed for with no damage noted. The paper and the temperature record went out by email the same hour.', done: 1,
    stops: [[-5, '10:15', 'Booked', 'Box set to 34 °F'], [-4, '12:00', 'Picked up in Dallas', 'Freight at 35 °F'], [-3, '00:20', 'Stopped for 10 hours', 'Rolla, Missouri'], [-2, '06:45', 'Delivered in Chicago', 'Signed by receiving, 26 pallets']]
  }
}

const findLoad = (text) => {
  const digits = text.replace(/\D/g, '')
  const key = `TR-${digits}`
  return { key, digits, load: loads[key] }
}

const stopDate = (offset, time) => {
  const d = new Date()
  d.setDate(d.getDate() + offset)
  const day = offset === 1 ? 'Tomorrow' : offset === -1 ? 'Yesterday' : d.toLocaleDateString('en-US', { weekday: 'long' })
  const [h, m] = time.split(':').map(Number)
  const clock = `${h % 12 || 12}:${String(m).padStart(2, '0')} ${h < 12 ? 'am' : 'pm'}`
  return `${day}, ${d.toLocaleDateString('en-US', { month: 'short', day: 'numeric' })}<br><span class="num">${clock}</span>`
}

const loadResult = (key, load) => `
  <div class="load tone-${load.tone}">
    <p class="load-status"><b>${load.status}</b><span class="num">${key}</span></p>
    <h3 class="load-lane">${cities[load.from].name} <span>to</span> ${cities[load.to].name}</h3>
    <p class="load-line">${load.line}</p>
    <div class="route" style="--done:${load.done}" role="img" aria-label="${Math.round(load.done * 100)} percent of ${count(milesBetween(load.from, load.to))} miles driven"><i></i></div>
    <p class="load-what">${load.what}<span class="num">${count(milesBetween(load.from, load.to))} mi</span></p>
    <ol class="stops">${load.stops.map(([o, t, what, where]) => `
      <li class="${o < 0 ? 'was' : 'next'}"><span class="stop-when">${stopDate(o, t)}</span><span class="stop-what"><b>${what}</b>${where}</span></li>`).join('')}
    </ol>
  </div>`

const initLookup = () => {
  $$('[data-lookup]').forEach((root) => {
    const form = $('[data-lookup-form]', root)
    const input = form.elements.load
    const out = $('[data-lookup-out]', root)
    const empty = out.innerHTML

    const show = (text, push = true) => {
      const { key, digits, load } = findLoad(text)
      const clean = escape(text.trim())
      if (load) {
        input.value = key
        out.innerHTML = loadResult(key, load)
      } else {
        const why = !clean ? 'Type a load number first. It starts with TR and has six digits.'
          : digits.length !== 6 ? `“${clean}” is not a full load number. We look for TR and six digits, such as TR-481207.`
            : `We have no load with the number ${key}. New loads show up about ten minutes after booking.`
        out.innerHTML = `<div class="load-none"><p><b>${why}</b></p><p>It is at the top right of your bill of lading and in the subject of our booking email. The dispatch desk can also find a load by pickup city and day: <a class="num" href="tel:+18165550140">(816) 555-0140</a>, at any hour.</p></div>`
      }
      load ? input.removeAttribute('aria-invalid') : input.setAttribute('aria-invalid', 'true')
      $$('[data-load]', root).forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.load === key && !!load)))
      if (push) {
        const url = new URL(location)
        load ? url.searchParams.set('load', key) : url.searchParams.delete('load')
        if (url.href !== location.href) history.pushState({}, '', url)
      }
    }

    const fromAddress = () => {
      const asked = params().get('load') || root.dataset.start
      if (asked) return show(asked, false)
      input.value = ''
      input.removeAttribute('aria-invalid')
      out.innerHTML = empty
      $$('[data-load]', root).forEach((b) => b.setAttribute('aria-pressed', 'false'))
    }

    form.addEventListener('submit', (e) => { e.preventDefault(); show(input.value) })
    $$('[data-load]', root).forEach((b) => b.addEventListener('click', () => {
      show(b.dataset.load)
      if (out.getBoundingClientRect().top > innerHeight * 0.7) out.scrollIntoView({ block: 'center' })
    }))
    window.addEventListener('popstate', fromAddress)
    fromAddress()
  })
}

/* ----------------------------------------------------------- questions page --- */

const initFaqSearch = () => {
  const form = $('[data-faq-search]')
  if (!form) return
  const input = $('input', form)
  const items = $$('.faq details')
  const groups = $$('.faq')
  const note = $('[data-faq-count]')
  const none = $('[data-faq-none]')
  const plain = new Map(items.map((d) => [d, $$('summary > span, .faq-a', d).map((el) => [el, el.innerHTML])]))

  const mark = (el, words) => {
    const walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT)
    const nodes = []
    while (walk.nextNode()) nodes.push(walk.currentNode)
    const re = new RegExp(`(${words.map((w) => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|')})`, 'gi')
    nodes.forEach((n) => {
      if (!re.test(n.data)) return
      const span = document.createElement('span')
      span.innerHTML = escape(n.data).replace(re, '<mark>$1</mark>')
      n.replaceWith(...span.childNodes)
    })
  }

  const run = () => {
    const words = input.value.toLowerCase().split(/\s+/).filter((w) => w.length > 1)
    let hits = 0
    items.forEach((d) => {
      plain.get(d).forEach(([el, html]) => { el.innerHTML = html })
      const ok = words.every((w) => d.textContent.toLowerCase().includes(w))
      d.hidden = !ok
      if (ok) hits += 1
      if (words.length && ok) plain.get(d).forEach(([el]) => mark(el, words))
      d.open = words.length > 0 && ok && hits <= 3
    })
    groups.forEach((g) => { g.hidden = !$$('details', g).some((d) => !d.hidden) })
    note.textContent = words.length ? `${hits} of ${items.length} answers` : `${items.length} answers`
    none.hidden = hits > 0
    $('[data-faq-word]', none).textContent = input.value.trim()
    const url = new URL(location)
    words.length ? url.searchParams.set('q', input.value.trim()) : url.searchParams.delete('q')
    history.replaceState(null, '', url)
  }

  input.addEventListener('input', run)
  form.addEventListener('submit', (e) => { e.preventDefault(); run() })
  $$('[data-faq-try]').forEach((b) => b.addEventListener('click', () => { input.value = b.dataset.faqTry; run(); input.focus() }))
  if (params().get('q')) { input.value = params().get('q'); run() }
  const linked = document.getElementById(location.hash.slice(1))
  if (linked?.matches('details')) linked.open = true
}

/* ---------------------------------------------------------------- job list --- */

const initJobFilter = () => {
  const form = $('[data-job-filter]')
  if (!form) return
  const rows = $$('.job')
  const note = $('[data-job-count]')
  const none = $('[data-job-none]')
  const { at, role } = form.elements

  const run = () => {
    const shown = rows.filter((row) => {
      const ok = (!at.value || row.dataset.at === at.value) && (!role.value || row.dataset.role === role.value)
      row.hidden = !ok
      return ok
    }).length
    note.textContent = shown === 1 ? '1 open job' : `${shown} open jobs`
    none.hidden = shown > 0
    const url = new URL(location)
    Object.entries({ at, role }).forEach(([name, field]) => {
      field.value ? url.searchParams.set(name, field.value) : url.searchParams.delete(name)
    })
    history.replaceState(null, '', url)
  }

  const q = params()
  if (terminals[q.get('at')]) at.value = q.get('at')
  if (rows.some((r) => r.dataset.role === q.get('role'))) role.value = q.get('role')
  form.addEventListener('input', run)
  form.addEventListener('submit', (e) => e.preventDefault())
  $$('[data-job-reset]').forEach((b) => b.addEventListener('click', () => { at.value = ''; role.value = ''; run() }))
  run()
}

/* One page serves every job: job-post.html?job=diesel-kc */
const initJobPost = () => {
  const root = $('[data-job]')
  if (!root) return
  const job = jobs.find((j) => j.id === params().get('job'))
  if (!job) return
  const t = terminals[job.at]
  const set = (name, text) => $$(`[data-j="${name}"]`).forEach((el) => { el.textContent = text })
  const list = (name, items) => { $(`[data-j="${name}"]`, root).replaceChildren(...items.map((i) => Object.assign(document.createElement('li'), { textContent: i }))) };
  ['title', 'pay', 'home', 'intro', 'role'].forEach((k) => set(k, job[k]))
  set('place', `${t.city}, ${t.st}`)
  list('does', job.does)
  list('needs', job.needs)
  document.title = `${job.title}, ${t.city} — Interstate`
  const cdl = $('[data-cdl]', root)
  cdl.hidden = job.role !== 'Driver'
  $$('select', cdl).forEach((s) => { s.required = job.role === 'Driver' })
}

/* ------------------------------------------------------- small calculators --- */

const initAirWeight = () => {
  const form = $('[data-air]')
  if (!form) return
  const out = (n) => $(`[data-out="${n}"]`, form)
  const show = () => {
    const [pieces, length, width, height, weight] = ['pieces', 'long', 'wide', 'high', 'weight'].map((n) => form.elements[n].valueAsNumber)
    const ok = [pieces, length, width, height, weight].every((n) => n > 0)
    if (!ok) {
      out('basis').textContent = 'Fill in all five fields with numbers above zero.'
      return ['chargeable', 'next', 'two', 'eco'].forEach((n) => { out(n).textContent = '–' })
    }
    const actual = Math.ceil(pieces * weight)
    const dim = Math.ceil(pieces * length * width * height / airRules.divisor)
    const lb = Math.max(actual, dim)
    out('chargeable').textContent = `${count(lb)} lb`
    out('basis').textContent = dim > actual
      ? `Charged by size: the boxes take the room of ${count(dim)} lb and weigh ${count(actual)} lb.`
      : `Charged by weight: ${count(actual)} lb on the scale, ${count(dim)} lb by size.`
    Object.entries(air).forEach(([k, s]) => { out(k).textContent = money(Math.max(airRules.minimum, lb * s.rate)) })
  }
  form.addEventListener('input', show)
  form.addEventListener('submit', (e) => e.preventDefault())
  show()
}

const initMoveSize = () => {
  const form = $('[data-move]')
  if (!form) return
  const out = (n) => $(`[data-out="${n}"]`, form)
  const show = () => {
    const h = homes[form.elements.home.value]
    const hourly = crew[h.crew]
    out('price').textContent = `${money(h.hours[0] * hourly)} to ${money(h.hours[1] * hourly)}`
    out('crew').textContent = `${h.crew} movers and a truck`
    out('hours').textContent = `${h.hours[0]} to ${h.hours[1]} hours`
    out('hourly').textContent = `${money(hourly)} an hour`
    out('weight').textContent = `about ${count(h.lb)} lb`
    out('fill').style.setProperty('--fill', h.lb / 12000)
  }
  form.addEventListener('input', show)
  form.addEventListener('submit', (e) => e.preventDefault())
  show()
}

const initFee = () => {
  const form = $('[data-fee]')
  if (!form) return
  const input = form.elements.loads
  const out = (n) => $(`[data-out="${n}"]`, form)
  const show = () => {
    const n = input.valueAsNumber
    let left = n
    let sum = 0
    for (const [size, price] of fees) {
      const part = size === null ? left : Math.min(left, size)
      sum += part * price
      left -= part
    }
    out('loads').textContent = `${count(n)} loads a month`
    out('fee').textContent = money(sum)
    out('each').textContent = `$${(sum / n).toFixed(2)} a load on average`
    input.style.setProperty('--at', (n - input.min) / (input.max - input.min))
  }
  input.addEventListener('input', show)
  show()
}

/* ------------------------------------------------------------ road notes --- */

const initNoteFilter = () => {
  const form = $('[data-note-filter]')
  if (!form) return
  form.addEventListener('input', () => {
    const topic = form.elements.topic.value
    $$('.note').forEach((n) => { n.hidden = Boolean(topic) && n.dataset.topic !== topic })
  })
}

/* ---------------------------------------------------------------- contact ---
   The rate tools link here with the lane in the address. */
const initContactLane = () => {
  const form = $('[data-contact]')
  if (!form) return
  const q = params()
  const { topic, message } = form.elements
  if ([...topic.options].some((o) => o.value === q.get('topic'))) topic.value = q.get('topic')
  if (cities[q.get('from')] && cities[q.get('to')] && equipment[q.get('equip')]) {
    message.value = `Please send a firm price for this lane:\n${cityName(q.get('from'))} to ${cityName(q.get('to'))}\n${equipment[q.get('equip')].name}, ${count(Number(q.get('weight')) || 0)} lb\nPickup date: `
  }
}

onReady(() => {
  initBase()
  initRateTool()
  initPickTrailer()
  initMileageSign()
  initLookup()
  initFaqSearch()
  initJobFilter()
  initJobPost()
  initAirWeight()
  initMoveSize()
  initFee()
  initNoteFilter()
  initContactLane()
})
