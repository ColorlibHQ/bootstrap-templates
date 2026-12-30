/*!
 * Sweep: small helpers shared by all pages
 *
 * Bootstrap 6 has no `window.bootstrap`. Its parts are imported by name, and the
 * import map in the head of each page says where the file is.
 */

import { Drawer } from 'bootstrap'

/* Close the phone menu after a tap on a link to a section of the page. */
export const initDrawerAutoClose = () => {
  document.querySelectorAll('dialog.drawer').forEach((drawer) => {
    drawer.addEventListener('click', (e) => {
      if (e.target.closest('a[href^="#"]')) Drawer.getOrCreateInstance(drawer).hide()
    })
  })
}

/* The year beside the copyright sign */
export const initYear = () => {
  document.querySelectorAll('[data-year]')
    .forEach((el) => { el.textContent = String(new Date().getFullYear()) })
}

/* Forms without a server behind them. The check runs in the browser, then a line
   under the button says that nothing was sent. The listener sits on the document,
   so it also serves the comment form inside the window of the start page. */
export const initDemoForms = () => {
  document.addEventListener('submit', (e) => {
    const form = e.target.closest('form[data-form-note]')
    if (!form) return
    e.preventDefault()

    const note = form.querySelector('.form-note')
    if (!form.checkValidity()) {
      if (note) note.textContent = ''
      form.querySelector(':invalid')?.focus()
      return
    }

    form.reset()
    if (note) note.textContent = form.dataset.formNote
  })
}

export const onReady = (fn) => {
  document.readyState === 'loading'
    ? document.addEventListener('DOMContentLoaded', fn)
    : fn()
}
