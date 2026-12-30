/*!
 * Stratos — SaaS landing template
 * Bootstrap 6.0.0-alpha1
 *
 * Bootstrap 6 is ESM-only. There is no `window.bootstrap` global any more,
 * so anything we need must be imported explicitly. Importing the bundle for
 * its side effects is what registers the data-attribute API
 * (data-bs-toggle="dialog", "drawer", "menu", …).
 */

import { Combobox, Dialog, Drawer, Tooltip, Popover, Toast } from 'bootstrap'

/* ---------------------------------------------------------------
   Opt-in plugins
   Tooltip and Popover are never auto-initialised — they have to be
   constructed for each trigger, exactly as in v5.
   --------------------------------------------------------------- */

const initTooltips = () => {
  document.querySelectorAll('[data-bs-toggle="tooltip"]')
    .forEach((el) => Tooltip.getOrCreateInstance(el))
}

const initPopovers = () => {
  document.querySelectorAll('[data-bs-toggle="popover"]')
    .forEach((el) => Popover.getOrCreateInstance(el))
}

const initToastDemo = () => {
  const btn = document.getElementById('toastBtn')
  const el = document.getElementById('demoToast')
  if (!btn || !el) return

  const toast = Toast.getOrCreateInstance(el)
  btn.addEventListener('click', () => toast.show())
}

/* ---------------------------------------------------------------
   Color mode
   v6 has no $enable-dark-mode Sass flag — dark is always compiled
   and switched at runtime with data-bs-theme on <html>.
   --------------------------------------------------------------- */

const initColorMode = () => {
  const toggle = document.getElementById('themeToggle')
  if (!toggle) return

  const root = document.documentElement
  const stored = localStorage.getItem('stratos-theme')
  const prefersDark = window.matchMedia('(prefers-color-scheme: dark)')

  const apply = (mode) => {
    root.setAttribute('data-bs-theme', mode)
    toggle.setAttribute('aria-pressed', String(mode === 'dark'))
  }

  apply(stored ?? (prefersDark.matches ? 'dark' : 'light'))

  toggle.addEventListener('click', () => {
    const next = root.getAttribute('data-bs-theme') === 'dark' ? 'light' : 'dark'
    localStorage.setItem('stratos-theme', next)
    apply(next)
  })

  // Follow the OS only while the visitor hasn't made an explicit choice.
  prefersDark.addEventListener('change', (event) => {
    if (localStorage.getItem('stratos-theme')) return
    apply(event.matches ? 'dark' : 'light')
  })
}

/* ---------------------------------------------------------------
   Sticky header
   CSS position:sticky alone can't tell us when it has stuck, so we
   watch a zero-height sentinel at the top of the document.
   --------------------------------------------------------------- */

const initStickyHeader = () => {
  const header = document.getElementById('siteHeader')
  if (!header) return

  const sentinel = document.createElement('div')
  sentinel.setAttribute('aria-hidden', 'true')
  document.body.prepend(sentinel)

  new IntersectionObserver(
    ([entry]) => header.classList.toggle('is-stuck', !entry.isIntersecting),
    { threshold: 0 }
  ).observe(sentinel)
}

/* ---------------------------------------------------------------
   Pricing: monthly / yearly
   --------------------------------------------------------------- */

const initPricingToggle = () => {
  const toggle = document.getElementById('billingToggle')
  const grid = document.getElementById('pricingGrid')
  if (!toggle || !grid) return

  const monthly = document.getElementById('billMonthly')
  const yearly = document.getElementById('billYearly')

  const sync = () => {
    grid.classList.toggle('is-yearly', toggle.checked)
    monthly?.classList.toggle('is-active', !toggle.checked)
    yearly?.classList.toggle('is-active', toggle.checked)
  }

  toggle.addEventListener('change', sync)
  sync()
}

/* ---------------------------------------------------------------
   Comboboxes with a search field
   Bootstrap narrows the list to what is typed. Enter then takes the
   first match, instead of sending the form around the list.
   --------------------------------------------------------------- */

const initComboboxSearch = () => {
  document.querySelectorAll('.combobox-search-input').forEach((input) => {
    input.addEventListener('keydown', (event) => {
      if (event.key !== 'Enter') return
      event.preventDefault()
      const first = [...input.closest('.menu').querySelectorAll('.menu-item')]
        .find((item) => item.style.display !== 'none')
      if (input.value.trim()) first?.click()
    })
  })
}

/* ---------------------------------------------------------------
   Integrations: the list narrows the tiles below it to the chosen one
   --------------------------------------------------------------- */

const initIntegrations = () => {
  const pick = document.getElementById('integrationPick')
  const grid = document.getElementById('integrationGrid')
  const note = document.getElementById('integrationNote')
  if (!pick || !grid || !note) return

  const tiles = [...grid.children]

  pick.addEventListener('change.bs.combobox', (event) => {
    const name = event.item.textContent.trim()
    const all = event.value === 'all'
    let shown = 0

    tiles.forEach((tile) => {
      const hit = all || tile.querySelector('strong').textContent === name
      tile.hidden = !hit
      if (hit) shown += 1
    })

    grid.classList.toggle('justify-content-center', !all)
    note.hidden = all
    note.querySelector('[role="status"]').textContent = all ? '' : `Showing ${shown} of ${tiles.length}: ${name}.`
  })

  note.querySelector('button').addEventListener('click', () => {
    pick.parentElement.querySelector('[data-bs-value="all"]').click()
  })
}

/* ---------------------------------------------------------------
   Forms
   v6 replaces .needs-validation / .was-validated with the
   data-bs-validate attribute and native :user-invalid styling,
   so there is no class juggling left to do here.
   Every form is caught: with `novalidate` an unhandled submit reloads
   the page and the error texts are never seen.
   --------------------------------------------------------------- */

const initForms = () => {
  document.querySelectorAll('form[data-bs-validate]').forEach((form) => {
    form.addEventListener('submit', (event) => {
      event.preventDefault()

      if (!form.checkValidity()) {
        // Don't call reportValidity() — `novalidate` is on the form precisely to
        // suppress the browser's bubbles so Bootstrap's :user-invalid styling and
        // .invalid-feedback can show instead. Just move focus to the first problem.
        form.querySelector(':invalid')?.focus()
        return
      }

      // Frontend-only template: swap this for a real endpoint.
      const submit = form.querySelector('[type="submit"]')
        || document.querySelector(`[form="${form.id}"]`)
      if (!submit) return

      const original = submit.textContent
      submit.disabled = true
      submit.textContent = 'Demo: nothing was sent'

      window.setTimeout(() => {
        submit.disabled = false
        submit.textContent = original

        // Bootstrap's hide(), not a bare close(): close() leaves the scroll lock
        // (html.dialog-open) behind and the page cannot be scrolled afterwards.
        const dialog = form.closest('dialog.dialog')
        if (dialog) Dialog.getOrCreateInstance(dialog).hide()

        // The validation demo keeps its values, so the success styling stays visible.
        if (form.dataset.bsValidate !== 'valid') form.reset()
      }, 2000)
    })
  })
}

/* ---------------------------------------------------------------
   Close the mobile drawer after tapping an in-page link
   --------------------------------------------------------------- */

const initDrawerAutoClose = () => {
  const drawer = document.getElementById('navDrawer')
  if (!drawer) return

  drawer.addEventListener('click', (event) => {
    const link = event.target.closest('a[href^="#"]')
    // hide(), not close(), so that Bootstrap also releases the scroll lock
    if (link) Drawer.getOrCreateInstance(drawer).hide()
  })
}

/* ---------------------------------------------------------------
   Comboboxes and date pickers inside a dialog or drawer

   Calendar: Bootstrap adds it to <body>. That is behind an open modal
   <dialog> and inert, so it can be neither seen nor used. Move it into
   the dialog and open it as a popover, above the dialog.

   Escape: closes the open list or calendar first, not the whole dialog.
   --------------------------------------------------------------- */

const initDialogPickers = () => {
  document.querySelectorAll('dialog').forEach((dialog) => {
    dialog.addEventListener('shown.bs.datepicker', (e) => {
      const input = e.target
      if (!input.nextElementSibling?.matches('[data-vc="calendar"]')) {
        const calendar = [...document.querySelectorAll('body > [data-vc="calendar"]')].at(-1)
        if (!calendar) return
        calendar.popover = 'manual'
        input.after(calendar)
      }
      const calendar = input.nextElementSibling
      calendar.togglePopover(false)
      calendar.togglePopover(true)

      // No room below the field: open above it, or as low as the screen allows.
      // The wait lets the calendar script set its own place first.
      setTimeout(() => {
        const over = calendar.getBoundingClientRect().bottom - window.innerHeight
        if (over <= 0) return
        const flip = input.offsetHeight + calendar.offsetHeight
        const roomAbove = input.getBoundingClientRect().top > calendar.offsetHeight
        calendar.style.top = `${parseFloat(calendar.style.top) - (roomAbove ? flip : over)}px`
      }, 30)
    })

    dialog.addEventListener('keydown', (e) => {
      if (e.key !== 'Escape') return

      const combobox = [...dialog.querySelectorAll('[data-bs-toggle="combobox"]')]
        .find((el) => el.nextElementSibling?.classList.contains('show'))
      const calendar = dialog.querySelector('[data-vc="calendar"]:not([data-vc-calendar-hidden])')

      // The calendar closes itself on Escape; the dialog only has to stay open.
      if (combobox || calendar) e.preventDefault()
      if (combobox) Combobox.getOrCreateInstance(combobox).hide()
    })
  })
}

/* ---------------------------------------------------------------
   Footer year
   --------------------------------------------------------------- */

const initYear = () => {
  const el = document.getElementById('year')
  if (el) el.textContent = String(new Date().getFullYear())
}

/* --------------------------------------------------------------- */

const init = () => {
  initColorMode()
  initStickyHeader()
  initPricingToggle()
  initComboboxSearch()
  initIntegrations()
  initForms()
  initDrawerAutoClose()
  initDialogPickers()
  initTooltips()
  initPopovers()
  initToastDemo()
  initYear()
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', init)
} else {
  init()
}
