/*!
 * Bootstrap 6 template kit — shared base JS
 * Bootstrap 6.0.0-alpha1 (pinned 59cee6c)
 *
 * Bootstrap 6 is ESM-only: there is no `window.bootstrap`, and importing the
 * bundle for its side effects is what registers the data-attribute API
 * (data-bs-toggle="dialog" | "drawer" | "menu" | "combobox" | "datepicker" …).
 * Tooltip, Popover and Toast stay opt-in and must be constructed.
 */

import { Chips, Combobox, Datepicker, Dialog, Drawer, Tooltip, Popover, Toast } from 'bootstrap'

/* A browser can block localStorage (strict privacy settings). Reading and writing
   then throw an error that would stop every script on the page. */
const readStored = (key) => {
  try { return localStorage.getItem(key) } catch { return null }
}
const writeStored = (key, value) => {
  try { localStorage.setItem(key, value) } catch { /* lasts for this page only */ }
}

/* Color mode — v6 has no $enable-dark-mode Sass flag; dark is always compiled
   and switched at runtime with data-bs-theme on <html>. */
export const initColorMode = (storageKey = 'bs6-theme') => {
  const toggle = document.getElementById('themeToggle')
  if (!toggle) return

  const root = document.documentElement
  const stored = readStored(storageKey)
  const prefersDark = window.matchMedia('(prefers-color-scheme: dark)')

  const apply = (mode) => {
    root.setAttribute('data-bs-theme', mode)
    toggle.setAttribute('aria-pressed', String(mode === 'dark'))
  }

  apply(stored ?? (prefersDark.matches ? 'dark' : 'light'))

  toggle.addEventListener('click', () => {
    const next = root.getAttribute('data-bs-theme') === 'dark' ? 'light' : 'dark'
    writeStored(storageKey, next)
    apply(next)
  })

  prefersDark.addEventListener('change', (e) => {
    if (!readStored(storageKey)) apply(e.matches ? 'dark' : 'light')
  })
}

/* Sticky header — CSS position:sticky can't report when it stuck, so watch a
   zero-height sentinel at the top of the document. */
export const initStickyHeader = () => {
  const header = document.querySelector('.site-header')
  if (!header) return

  const sentinel = document.createElement('div')
  sentinel.setAttribute('aria-hidden', 'true')
  document.body.prepend(sentinel)

  new IntersectionObserver(
    ([entry]) => header.classList.toggle('is-stuck', !entry.isIntersecting),
    { threshold: 0 }
  ).observe(sentinel)
}

/* Close the mobile drawer after tapping an in-page link.
   Go through Bootstrap's hide(). A bare drawer.close() skips its cleanup, leaves
   the scroll lock (html.dialog-open) behind and the page cannot be scrolled. */
export const initDrawerAutoClose = () => {
  document.querySelectorAll('dialog.drawer').forEach((drawer) => {
    drawer.addEventListener('click', (e) => {
      if (e.target.closest('a[href^="#"]')) Drawer.getOrCreateInstance(drawer).hide()
    })
  })
}

/* Comboboxes and date pickers inside a dialog or drawer.

   Calendar: Bootstrap adds it to <body>. That is behind an open modal <dialog>
   and inert, so it can be neither seen nor used. Move it into the dialog and
   open it as a popover, which puts it above the dialog at the same place.

   Escape: closes the open list or calendar first, not the whole dialog. */
export const initDialogPickers = () => {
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

/* Calendar with a first or last allowed day: Bootstrap hides the arrow that leads
   out of the range, but still sends Tab and the arrow keys to it. The focus then
   never leaves the field. Take hidden arrows out of the tab order first, and put
   them back once they show again. */
export const initDatepickerKeys = () => {
  if (!document.querySelector('[data-bs-toggle="datepicker"]')) return

  document.addEventListener('keydown', (e) => {
    if (!e.target.closest?.('[data-bs-toggle="datepicker"], [data-vc="calendar"]')) return
    document.querySelectorAll('[data-vc-arrow]').forEach((arrow) => {
      arrow.tabIndex = arrow.style.visibility === 'hidden' ? -1 : 0
    })
  }, true)
}

export const initTooltips = () => {
  document.querySelectorAll('[data-bs-toggle="tooltip"]')
    .forEach((el) => Tooltip.getOrCreateInstance(el))
}

export const initPopovers = () => {
  document.querySelectorAll('[data-bs-toggle="popover"]')
    .forEach((el) => Popover.getOrCreateInstance(el))
}

export const initYear = () => {
  document.querySelectorAll('[data-year]')
    .forEach((el) => { el.textContent = String(new Date().getFullYear()) })
}

/* Frontend-only form handling.
   v6 replaces .needs-validation / .was-validated with the data-bs-validate
   attribute plus native :user-invalid. Never call reportValidity() — novalidate
   is on the form precisely to suppress the browser bubbles so .invalid-feedback
   can show instead. */
export const initDemoForms = () => {
  document.querySelectorAll('form[data-demo-form]').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault()

      if (!form.checkValidity()) {
        const field = form.querySelector(':invalid')
        field?.focus()
        // The focus opens the calendar, and that would cover the message.
        if (field?.matches('[data-bs-toggle="datepicker"]')) Datepicker.getInstance(field)?.hide()
        return
      }

      const btn = form.querySelector('[type="submit"]')
        || document.querySelector(`[form="${form.id}"]`)
      if (!btn) return

      const original = btn.textContent
      btn.disabled = true
      btn.textContent = btn.dataset.doneText || 'Demo: nothing was sent'

      window.setTimeout(() => {
        btn.disabled = false
        btn.textContent = original
        if (form.dataset.demoForm !== 'keep') form.reset()

        const dialog = form.closest('dialog.dialog')
        if (dialog) Dialog.getOrCreateInstance(dialog).hide()
      }, 2000)
    })
  })
}

/* form.reset() only empties native fields. Put the rest back too: comboboxes,
   chips, the day marked in a calendar, rows the visitor added, and what follows
   a field: the text beside a slider, a password meter, the boxes of a code. */
export const initFormReset = () => {
  document.querySelectorAll('form').forEach((form) => {
    const chips = [...form.querySelectorAll('[data-bs-chips]')]
      .map((el) => Chips.getOrCreateInstance(el))
      .map((instance) => [instance, instance.getValues()])

    // A combobox can start with an entry already chosen.
    const chosen = new Set(form.querySelectorAll('.menu-item.selected'))

    // The event comes before the native fields are emptied, so wait for that.
    form.addEventListener('reset', () => setTimeout(() => {
      form.querySelectorAll('[data-remove]:not([hidden])').forEach((button) => button.click())

      form.querySelectorAll('[data-bs-toggle="combobox"]').forEach((toggle) => {
        const items = [...toggle.nextElementSibling.querySelectorAll('.menu-item')]
        items.forEach((item) => {
          item.classList.toggle('selected', chosen.has(item))
          item.setAttribute('aria-selected', String(chosen.has(item)))
        })
        const start = items.filter((item) => chosen.has(item))

        const hidden = toggle.previousElementSibling
        if (hidden?.matches('input[type="hidden"]')) hidden.value = start.map((item) => item.dataset.bsValue).join(',')

        const text = toggle.querySelector('.combobox-value')
        const label = start.length > 1
          ? `${start.length} selected`
          : start[0]?.textContent.trim() ?? toggle.dataset.bsPlaceholder
        if (!text || !label) return
        text.textContent = label
        text.classList.toggle('combobox-placeholder', !start.length)
      })

      chips.forEach(([instance, values]) => {
        instance.clear()
        values.forEach((value) => instance.add(value))
      })

      form.querySelectorAll('[data-bs-toggle="datepicker"]')
        .forEach((el) => Datepicker.getInstance(el)?.setSelectedDates([]))

      form.querySelectorAll('input[type="range"], input[type="password"], .otp-input')
        .forEach((el) => el.dispatchEvent(new Event('input', { bubbles: true })))
    }))
  })
}

/* Run the whole standard set. Templates call this, then add their own. */
export const initBase = () => {
  initColorMode()
  initStickyHeader()
  initDrawerAutoClose()
  initDialogPickers()
  initDatepickerKeys()
  initTooltips()
  initPopovers()
  initDemoForms()
  initFormReset()
  initYear()
}

export const onReady = (fn) => {
  document.readyState === 'loading'
    ? document.addEventListener('DOMContentLoaded', fn)
    : fn()
}

export { Toast }
