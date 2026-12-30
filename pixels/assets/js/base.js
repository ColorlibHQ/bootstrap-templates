/*
 * Small shared helpers. Bootstrap 6 comes as ES modules only: importing it is
 * what switches on data-bs-toggle="drawer" and data-bs-toggle="dialog".
 */

import 'bootstrap'

export const onReady = (fn) => {
  document.readyState === 'loading'
    ? document.addEventListener('DOMContentLoaded', fn)
    : fn()
}

/* The current year in the footer */
export const initYear = () => {
  document.querySelectorAll('[data-year]')
    .forEach((el) => { el.textContent = String(new Date().getFullYear()) })
}

/* Forms without a server. The browser checks the fields, Bootstrap shows the
   messages, and a line below the button says that nothing was sent.
   To connect a server, replace the marked line with your own request. */
export const initDemoForms = () => {
  document.querySelectorAll('form[data-demo-form]').forEach((form) => {
    const done = form.querySelector('[data-form-done]')

    form.addEventListener('input', () => { if (done) done.textContent = '' })

    form.addEventListener('submit', (e) => {
      e.preventDefault()
      if (!form.checkValidity()) {
        form.querySelector(':invalid')?.focus()
        return
      }
      // Connect your server here: fetch('/your-address', { method: 'POST', body: new FormData(form) })
      form.reset()
      if (done) done.textContent = form.dataset.demoForm
    })
  })
}

export const initBase = () => {
  initYear()
  initDemoForms()
}
