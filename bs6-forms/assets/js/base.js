/*!
 * Bootstrap 6 template kit — shared base JS
 * Bootstrap 6.0.0-alpha.2
 *
 * Bootstrap 6 is ESM-only: there is no `window.bootstrap`, and importing the
 * bundle for its side effects is what registers the data-attribute API
 * (data-bs-toggle="dialog" | "drawer" | "menu" | "combobox" | "datepicker" …).
 * Tooltip, Popover and Toast stay opt-in and must be constructed.
 */

import { Tooltip, Popover, Toast } from '../vendor/bootstrap6/js/bootstrap.bundle.min.js'

/* Color mode — v6 has no $enable-dark-mode Sass flag; dark is always compiled
   and switched at runtime with data-bs-theme on <html>. */
export const initColorMode = (storageKey = 'bs6-theme') => {
  const toggle = document.getElementById('themeToggle')
  if (!toggle) return

  const root = document.documentElement
  const stored = localStorage.getItem(storageKey)
  const prefersDark = window.matchMedia('(prefers-color-scheme: dark)')

  const apply = (mode) => {
    root.setAttribute('data-bs-theme', mode)
    toggle.setAttribute('aria-pressed', String(mode === 'dark'))
  }

  apply(stored ?? (prefersDark.matches ? 'dark' : 'light'))

  toggle.addEventListener('click', () => {
    const next = root.getAttribute('data-bs-theme') === 'dark' ? 'light' : 'dark'
    localStorage.setItem(storageKey, next)
    apply(next)
  })

  prefersDark.addEventListener('change', (e) => {
    if (!localStorage.getItem(storageKey)) apply(e.matches ? 'dark' : 'light')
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

/* Close the mobile drawer after tapping an in-page link */
export const initDrawerAutoClose = () => {
  document.querySelectorAll('dialog.drawer').forEach((drawer) => {
    drawer.addEventListener('click', (e) => {
      if (e.target.closest('a[href^="#"]')) drawer.close()
    })
  })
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

/* Demo-only submit. The pages have no server behind them, so a valid form shows
   its done text for a moment and resets. Mark a wrapper (or a form) with
   data-demo-form, and optionally data-done-text="Sent ✓". Validation itself is
   part of each example's own script: an invalid submit arrives here already
   prevented, and is left alone. */
export const initDemoForms = () => {
  document.querySelectorAll('form[data-demo-form], [data-demo-form] form').forEach((form) => {
    form.addEventListener('submit', (e) => {
      if (e.defaultPrevented) return
      e.preventDefault()

      const btn = e.submitter || form.querySelector('[type="submit"]')
      if (!btn) return

      const original = btn.textContent
      btn.disabled = true
      btn.textContent = form.closest('[data-demo-form]').dataset.doneText || 'Sent ✓'

      window.setTimeout(() => {
        btn.disabled = false
        btn.textContent = original
        form.reset()
        form.closest('dialog.dialog')?.close()
      }, 1400)
    })
  })
}

/* Run the whole standard set. Templates call this, then add their own. */
export const initBase = () => {
  initColorMode()
  initStickyHeader()
  initDrawerAutoClose()
  initTooltips()
  initPopovers()
  initDemoForms()
  initYear()
}

export const onReady = (fn) => {
  document.readyState === 'loading'
    ? document.addEventListener('DOMContentLoaded', fn)
    : fn()
}

export { Toast }
