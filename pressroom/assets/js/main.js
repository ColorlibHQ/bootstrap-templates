/*!
 * Pressroom — Bootstrap 6 magazine template
 */

import { Tooltip } from 'bootstrap'
import { initBase, onReady } from './base.js'

/* Cities sort: reorders the story columns in place. Each column carries its
   rank for every sort as data-*, so the order lives in the markup with the
   stories rather than in a list here that could drift from them. */
const initCitiesSort = () => {
  const toggle = document.getElementById('citiesSort')
  const row = document.getElementById('citiesStories')
  if (!toggle || !row) return

  const keys = {
    new: (el) => Number(el.dataset.new),
    read: (el) => Number(el.dataset.read),
    long: (el) => -Number(el.dataset.minutes),
  }

  toggle.addEventListener('change.bs.combobox', (event) => {
    const key = keys[event.value] ?? keys.new
    const cols = [...row.querySelectorAll(':scope > [data-new]')]
    cols.sort((a, b) => key(a) - key(b)).forEach((col) => row.append(col))
  })
}

/* Search: filters the list of stories in the search drawer while you type.
   The list stands in the markup of each page; add your own stories there. */
const initSearch = () => {
  const input = document.getElementById('storySearch')
  const list = document.getElementById('storyList')
  const hints = document.getElementById('searchHints')
  const count = document.getElementById('searchCount')
  if (!input || !list) return

  const plain = (text) => text.toLowerCase().normalize('NFD').replace(/\p{M}/gu, '')

  const filter = () => {
    const words = plain(input.value).split(/\s+/).filter(Boolean)
    let found = 0

    for (const item of list.children) {
      const text = plain(item.textContent)
      item.hidden = !words.length || !words.every((word) => text.includes(word))
      if (!item.hidden) found += 1
    }

    hints.hidden = found > 0
    count.textContent = !words.length ? '' : found === 1 ? '1 story' : found ? `${found} stories` : 'No story matches these words.'
  }

  input.addEventListener('input', filter)

  hints.addEventListener('click', (event) => {
    const chip = event.target.closest('.chip')
    if (!chip) return
    input.value = chip.textContent
    filter()
    input.focus()
  })
}

/* Article: copy the address, share it on X. */
const initShare = () => {
  const share = document.getElementById('shareX')
  const copy = document.getElementById('copyLink')
  const address = window.location.href.split('#')[0]

  if (share) {
    const query = new URLSearchParams({ url: address, text: document.querySelector('h1')?.textContent ?? document.title })
    share.href = `https://x.com/intent/post?${query}`
  }

  copy?.addEventListener('click', async () => {
    let text = 'Link copied'
    try {
      await navigator.clipboard.writeText(address)
    } catch {
      text = 'Not copied. Please copy the address bar.'
    }

    const tooltip = Tooltip.getOrCreateInstance(copy)
    tooltip.setContent({ '.tooltip-inner': text })
    tooltip.show()
    copy.setAttribute('aria-label', text)

    window.setTimeout(() => {
      tooltip.setContent({ '.tooltip-inner': 'Copy link' })
      tooltip.hide()
      copy.setAttribute('aria-label', 'Copy link')
    }, 2500)
  })
}

onReady(() => {
  initBase()
  initCitiesSort()
  initSearch()
  initShare()
})
