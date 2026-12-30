/*!
 * Openhands — Bootstrap 6 charity template
 */

import { initBase, onReady } from './base.js'

/* "£1,250.50" → 1250.5. Zero and anything that is not an amount → null. */
const readAmount = (text) => {
  const plain = text.replace(/[£\s]/g, '')
  if (!/^(\d+|\d{1,3}(,\d{3})+)(\.\d{1,2})?$/.test(plain)) return null
  return Number(plain.replaceAll(',', '')) || null
}

/* Donation amount → what it buys.
 *
 * "£50" means nothing on its own; "£50 pays for a week of hot meals" is the
 * entire fundraising argument. So the outcome updates the moment the amount
 * changes, right where the decision is being made.
 *
 * The tiers carry their own copy in data-buys, so adding a tier is an HTML edit
 * and the script needs no corresponding change. */
const initDonate = () => {
  const box = document.getElementById('buysBox')
  const amtOut = document.getElementById('buysAmt')
  const whatOut = document.getElementById('buysWhat')
  const custom = document.getElementById('custom')
  if (!box || !amtOut || !whatOut) return

  const radios = [...document.querySelectorAll('#amounts input[type="radio"]')]
  let tier = radios.find((r) => r.checked)

  const showTier = (radio) => {
    amtOut.textContent = `£${radio.value}`
    whatOut.textContent = radio.dataset.buys
    box.hidden = false
  }

  radios.forEach((r) => r.addEventListener('change', () => {
    if (custom) {
      custom.value = ''
      custom.setCustomValidity('')
    }
    tier = r
    showTier(r)
  }))

  // A custom amount has no pre-written outcome, so rather than inventing one we
  // say what it does fund proportionally and stop claiming a specific thing.
  // Typing replaces the tier, emptying the field brings it back, so there is
  // always one amount. Text that is not an amount cannot be sent.
  custom?.addEventListener('input', () => {
    const typed = custom.value.trim() !== ''
    const n = readAmount(custom.value)
    custom.setCustomValidity(typed && !n ? 'Not an amount' : '')
    radios.forEach((r) => { r.checked = !typed && r === tier })
    if (!typed) {
      if (tier) showTier(tier)
      return
    }
    box.hidden = !n
    if (!n) return
    amtOut.textContent = `£${n.toLocaleString('en-GB', { minimumFractionDigits: n % 1 ? 2 : 0 })}`
    whatOut.textContent = n >= 250
      ? 'a caseworker’s time, meals and a bed — wherever the need is greatest that week'
      : 'meals, casework and emergency beds — wherever the need is greatest that week'
  })

  // The event comes before the form is back at its first tier, so wait for that.
  custom?.form?.addEventListener('reset', () => setTimeout(() => {
    tier = radios.find((r) => r.checked)
    if (tier) showTier(tier)
  }))
}

onReady(() => {
  initBase()
  initDonate()
})
