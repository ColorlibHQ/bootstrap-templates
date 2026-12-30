/*!
 * Metallix: small helpers for every page (Bootstrap 6.0.0-alpha.2)
 */

export const onReady = (fn) => {
  document.readyState === 'loading'
    ? document.addEventListener('DOMContentLoaded', fn)
    : fn()
}

/* Writes the current year into every element with data-year. */
export const initYear = () => {
  document.querySelectorAll('[data-year]')
    .forEach((el) => { el.textContent = String(new Date().getFullYear()) })
}

/* Forms with data-demo-form check their fields but send nothing.
   To connect a server: replace the marked line with
   fetch('/your-address', { method: 'POST', body: new FormData(form) })
   and show the note once the server has answered. */
export const initDemoForms = () => {
  document.querySelectorAll('form[data-demo-form]').forEach((form) => {
    const note = form.querySelector('[data-form-note]')

    form.addEventListener('submit', (e) => {
      e.preventDefault()
      if (note) note.textContent = ''

      if (!form.checkValidity()) {
        form.querySelector(':invalid')?.focus()
        return
      }

      // Connect your server here.
      form.reset()
      if (note) note.textContent = form.dataset.demoForm
    })
  })
}

export const initBase = () => {
  initYear()
  initDemoForms()
}
