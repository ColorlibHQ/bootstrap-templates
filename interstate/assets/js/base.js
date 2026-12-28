/*!
 * Shared behavior: color mode, drawer, demo forms, year
 * Bootstrap 6.0.0-alpha.2
 *
 * Bootstrap 6 is ESM-only: there is no `window.bootstrap`, and importing the
 * bundle for its side effects is what registers the data-attribute API
 * (data-bs-toggle="menu" and "drawer" here).
 */

import { Drawer } from 'bootstrap'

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

/* Close the mobile drawer after tapping an in-page link.
   Go through Bootstrap's hide(). A bare drawer.close() skips its cleanup, leaves
   the scroll lock (html.dialog-open) behind and the page cannot be scrolled. */
export const initDrawerAutoClose = () => {
  document.querySelectorAll('dialog.drawer').forEach((drawer) => {
    drawer.addEventListener('click', (e) => {
      const link = e.target.closest('a[href*="#"]')
      if (link?.pathname === location.pathname) Drawer.getOrCreateInstance(drawer).hide()
    })
  })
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
        form.querySelector(':invalid')?.focus()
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
      }, 2000)
    })
  })
}

/* Run the whole standard set. Templates call this, then add their own. */
export const initBase = () => {
  initColorMode()
  initDrawerAutoClose()
  initDemoForms()
  initYear()
}

export const onReady = (fn) => {
  document.readyState === 'loading'
    ? document.addEventListener('DOMContentLoaded', fn)
    : fn()
}
