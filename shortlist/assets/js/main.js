/*!
 * Shortlist — Bootstrap 6 job board template
 */

import { initBase, onReady } from "./base.js"

/* Salary-floor slider readout. The value is money, so it is formatted as money
   rather than shown as a raw number — 45000 in a filter reads as a typo. */
const initRanges = () => {
  document.querySelectorAll("[data-range-out]").forEach((r) => {
    const out = document.getElementById(r.dataset.rangeOut)
    if (!out) return
    const sync = () => {
      out.textContent = "\u00a3" + Number(r.value).toLocaleString("en-GB")
    }
    r.addEventListener("input", sync)
    sync()
  })
}

/* Save for later. The list stays in this browser (localStorage); connect it to
   user accounts when you have them. A job is known by the address of its page. */
const savedKey = "shortlist-saved"

const readSaved = () => {
  try {
    const jobs = JSON.parse(localStorage.getItem(savedKey))
    return Array.isArray(jobs) ? jobs.filter((job) => job && job.href && job.title) : []
  } catch {
    return []
  }
}

const writeSaved = (jobs) => {
  try {
    localStorage.setItem(savedKey, JSON.stringify(jobs))
    return true
  } catch {
    return false
  }
}

const textOf = (selector) => document.querySelector(selector)?.textContent.trim() ?? ""

/* Job page: the button keeps the job or takes it off the list. */
const initSaveJob = () => {
  const button = document.getElementById("saveJob")
  const note = document.getElementById("saveNote")
  if (!button || !note) return

  const href = window.location.pathname.split("/").pop()
  const isSaved = () => readSaved().some((job) => job.href === href)

  const show = () => {
    const saved = isSaved()
    button.textContent = saved ? "Remove from saved jobs" : "Save for later"
    button.classList.toggle("mb-5", note.hidden && !saved)
    button.classList.toggle("mb-3", !note.hidden || saved)
    if (saved) {
      note.hidden = false
      note.innerHTML = 'Saved in this browser. <a href="index.html#savedJobs">See your saved jobs</a>'
    }
  }

  button.addEventListener("click", () => {
    const others = readSaved().filter((job) => job.href !== href)
    const remove = isSaved()
    const job = { href, title: textOf("h1"), company: textOf(".sub-head h1 + p"), pay: textOf(".apply-rail .job-pay") }
    const kept = writeSaved(remove ? others : [job, ...others])

    note.hidden = false
    if (!kept) note.textContent = "This browser does not let the page keep anything, so the job was not saved."
    else if (remove) note.textContent = "Removed from your saved jobs."
    show()
  })

  window.addEventListener("pageshow", show)
  show()
}

/* Board: the saved jobs stand above the list. */
const initSavedJobs = () => {
  const box = document.getElementById("savedJobs")
  if (!box) return
  const list = box.querySelector("ul")
  const label = box.querySelector(".rail-label")

  const show = () => {
    const jobs = readSaved()
    box.hidden = !jobs.length
    label.textContent = jobs.length === 1 ? "1 saved job" : `${jobs.length} saved jobs`
    list.replaceChildren(...jobs.map((job) => {
      const item = document.createElement("li")
      const text = document.createElement("div")
      const link = document.createElement("a")
      const company = document.createElement("p")
      const pay = document.createElement("span")
      const remove = document.createElement("button")

      link.className = "fw-semibold"
      link.href = job.href
      link.textContent = job.title
      company.className = "job-co mb-0"
      company.textContent = job.company
      pay.className = "job-pay fs-sm"
      pay.textContent = job.pay
      remove.className = "btn-text btn-sm"
      remove.type = "button"
      remove.textContent = "Remove"
      remove.setAttribute("aria-label", `Remove ${job.title} from saved jobs`)
      remove.addEventListener("click", () => {
        writeSaved(readSaved().filter((other) => other.href !== job.href))
        show()
        if (box.hidden) {
          // Nothing left: say so once, the box is gone on the next visit
          box.hidden = false
          label.textContent = "No saved jobs left"
        }
        label.focus()
      })

      text.append(link, company)
      item.append(text, pay, remove)
      return item
    }))
  }

  window.addEventListener("pageshow", show)
  show()
  // The box was still hidden when the browser looked for #savedJobs
  if (window.location.hash === "#savedJobs" && !box.hidden) box.scrollIntoView()
}

onReady(() => {
  initBase()
  initRanges()
  initSaveJob()
  initSavedJobs()
})
