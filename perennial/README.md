# Perennial

A website for a small marketing agency, built on Bootstrap 6 (6.0.0-alpha.2)
without jQuery and without a build step. Open `index.html` through any web
server, for example `python3 -m http.server`. Opened as a file from the disk,
the browser blocks the scripts and some of the drawings.

## Files

| File | What it holds |
| --- | --- |
| `index.html` | Front page: process, services, calendar, work, team, journal, contact |
| `blog.html` | List of all pieces with topics and search |
| `blog-single.html` | Long article with contents list, table and photo |
| `blog-*.html` | Seven shorter articles |
| `404.html` | Page for addresses that do not exist |
| `assets/css/style.css` | The design. Colours, fonts and sizes stand at the top |
| `assets/css/base.css` | Brings your brand colour into Bootstrap |
| `assets/js/main.js` | Growing plant, calendar, journal filter, copy button |
| `assets/js/calendar-data.js` | Topics and lead times for the five trades |
| `img/plate-*.svg` | The drawings, `img/flower-shape.svg` the outline of the large flower |
| `img/`, `assets/fonts/` | Photos and the two typefaces |

## Change the content

- **Stages and prices:** section "Process" in `index.html`. The prices of the
  stages stand again in "Services" and in the contact form, so change them there too.
- **Calendar:** `calendar-data.js`. Each line is topic, note, day it goes out,
  and weeks of work before that. Mother's Day follows the UK date; change
  the `mothers` line in `main.js` for another country. A new trade also needs a radio
  button in the "Calendar" section and an option in the contact form.
- **Journal:** copy an article, then add a row to the list in `blog.html`. Its
  `data-topic` must be one of the topics above the list.
- **Phone, email, address:** in the header, contact section and footer. Search
  all files for `960142`, `perennial.example.com` and `Quarry Yard`.
- **Photos:** each photo has three files: `name.avif`, `name-small.avif` for
  small places, and `name.jpg` for browsers without AVIF. Replace all three, or
  delete the `<source>` line and keep only the JPG.
- **Labels on the plant:** they stand twice in the "Process" section, as text in
  the drawing and as the list `growth-key`, which phones show instead.

## Change colours and fonts

Colours are pairs in the `:root` block of `style.css`: `light-dark(light, dark)`.
`--brand` colours the buttons, `--leaf` the accent, `--night` the dark sections.
The drawings take their colours from the `--pl-…` values there. For other fonts,
replace the `@font-face` rules, the tokens `--display` and `--text`, and the
preload line in the head of each page.

## Connect the form

The form sends nothing. In `index.html`, remove `data-demo-form` and `novalidate`
from `#contactForm`, add `method="post"` and `action="your address"`, and delete
`data-done-text` on the button. The browser then checks the fields and sends them.

## Pages and shared parts

Every page is complete HTML that you edit directly. Menu and footer are the same
on all pages, so change them in each file. The GitHub repository also holds
`build.py`, a script that writes these pages from one source; it is not part of
the ZIP and you do not need it.

## Before you go live

The agency, clients, people, figures and quotes are invented. Replace them.

## Browsers

Bootstrap 6 is an alpha version and needs Chrome or Edge 130, Firefox 132 or
Safari 18 and newer.

Licences of pictures, fonts and Bootstrap: `CREDITS.txt`.
