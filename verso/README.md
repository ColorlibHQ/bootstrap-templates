# Verso

A website for a consultancy, laid out like a printed annual report. Built on
Bootstrap 6 (6.0.0-alpha.2) without jQuery. It is plain HTML, CSS and JavaScript:
edit the files and upload the folder to your web space. To look at it on your own
computer, use the preview of your editor (for example Live Server in VS Code).
Opened with a double click, the browser blocks the scripts.

## Files

| File | What it holds |
| --- | --- |
| `index.html` | Home: client story with chart, pricing check, results, two packages |
| `projects.html`, `-three`, `-four` | The same twelve projects to read, to look at and to compare |
| `project.html` | One full case |
| `clients.html` | Client list and letters |
| `firm.html`, `partner.html` | The firm, one partner |
| `notes.html`, `note.html` | Notes |
| `faq.html`, `jobs.html`, `contact.html`, `404.html` | Questions, jobs, contact, not found |
| `style.html` | Colours, type, buttons, form, table and figure to copy from |
| `assets/css/style.css` | The design. Tokens stand at the top |
| `assets/css/base.css` | Brings your brand colour into Bootstrap |
| `assets/js/main.js` | One function per feature |

Header, contents and footer are repeated in each page. Change them with search
and replace. A comment before each section says what follows.

The GitHub repository also holds `build.py`, a script that writes these pages; it
is not part of the ZIP, and you do not need it.

## Change colours and fonts

Colours are pairs in `style.css`: `light-dark(light, dark)`. `--brand` colours the
buttons, `--mark` the one point of a chart that matters, `--ctx` the rest of it.
`.on-green` and `.on-amber` are papers: put the class on a section or on one page
of a spread, and everything inside follows. For other fonts, replace the
`@font-face` rules and the tokens `--serif` and `--sans`.

## Spreads and page numbers

Each section is a `.spread` with a left page `.pg-l` and a right page `.pg-r`, or
a `.wide` that runs over both. The page numbers at the foot are plain text. If you
add or remove a section, correct them there and in the contents, or delete the
`.folio` lines.

## Projects and filters

A project in one of the three lists carries `data-project`, `data-sector` and
`data-topic`. The filter buttons use the same words in `data-value`, with the count
beside the label. Add a new project to all three pages. In the table, the numbers
for sorting are in `data-people`, `data-finished` and `data-weeks`. On narrow
windows each row becomes a block, and `data-label` is the word above a figure.

## Questions

Each question is a `<details class="faq-item">`. The search reads the page itself,
so a new question is found without further work.

## Charts

The figures are SVG or HTML in the pages. Under each larger chart is a table with
the same numbers: change both. The pricing check starts with the values of its four
input fields. The limits are in `LIMITS` in `main.js`.

## Connect the forms

The forms send nothing. For contact and application, find `fetch(` in
`initSendForms()` in `main.js`, send `new FormData(form)` to your own address and
show the text once the server has answered. Change the line "Demo: nothing was
sent" in `contact.html` and `jobs.html`. The letter form in `notes.html` carries
`data-demo-form`: replace that with `data-send` and add a `.sent` line as in
`contact.html`.

## Before you go live

The firm, people, clients, figures and quotations are invented. Replace them, and
take out the sentence in the footer that says so.

Empty `<span class="old-id">` elements catch links to the previous version of this
template. On a new site you can delete them.

## Browsers

Bootstrap 6 is an alpha version and needs Chrome or Edge 130, Firefox 132 or
Safari 18 and newer.

Licences of pictures, fonts and Bootstrap: `CREDITS.txt`.
