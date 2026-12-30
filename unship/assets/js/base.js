/*!
 * Unship: basic behaviour of every page
 *
 * Bootstrap 6 is ESM-only: there is no `window.bootstrap`. Importing the bundle
 * switches on everything that works through data attributes
 * (data-bs-toggle="dialog" | "drawer" | "menu" | "tab", data-bs-slide …).
 */

import { Dialog, Drawer } from 'bootstrap'

/* The top bar scrolls away, the menu row stays. The row gets its grey ground
   and its shadow once the top bar is out of sight. */
const initStickyHeader = () => {
  const header = document.querySelector('.site-header')
  const topBar = header?.querySelector('.top-bar')
  if (!topBar) return

  new IntersectionObserver(
    ([entry]) => header.classList.toggle('is-stuck', !entry.isIntersecting),
    { rootMargin: '-1px 0px 0px' }
  ).observe(topBar)
}

/* Close the side panel after a click on a link to the same page.
   Go through Bootstrap's hide(). A bare drawer.close() skips its cleanup, leaves
   the scroll lock (html.dialog-open) behind and the page cannot be scrolled. */
const initDrawerAutoClose = () => {
  document.querySelectorAll('dialog.drawer').forEach((drawer) => {
    drawer.addEventListener('click', (e) => {
      const link = e.target.closest('a[href]')
      if (link?.hash && link.pathname === location.pathname) Drawer.getOrCreateInstance(drawer).hide()
    })
  })
}

const initYear = () => {
  document.querySelectorAll('[data-year]')
    .forEach((el) => { el.textContent = String(new Date().getFullYear()) })
}

/* Forms without a server. README.md tells how to connect them.
   The messages under the fields come from data-bs-validate and :user-invalid.
   Never call reportValidity(): `novalidate` is on the form to keep the bubbles
   of the browser away. */
const initDemoForms = () => {
  document.querySelectorAll('form[data-demo-form]').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault()

      if (!form.checkValidity()) {
        form.querySelector(':invalid')?.focus()
        return
      }

      const button = form.querySelector('[type="submit"]')
      const content = [...button.childNodes]
      button.disabled = true
      button.replaceChildren(button.dataset.doneText || 'Demo: nothing was sent')

      window.setTimeout(() => {
        button.disabled = false
        button.replaceChildren(...content)
        form.reset()

        const dialog = form.closest('dialog.dialog')
        if (dialog) Dialog.getOrCreateInstance(dialog).hide()
      }, 2500)
    })
  })
}

export const initBase = () => {
  initStickyHeader()
  initDrawerAutoClose()
  initDemoForms()
  initYear()
}

export const onReady = (fn) => {
  document.readyState === 'loading'
    ? document.addEventListener('DOMContentLoaded', fn)
    : fn()
}
