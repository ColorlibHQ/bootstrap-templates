# Redline

A website for a small web design agency, built on Bootstrap 6 (6.0.0-alpha.2)
without jQuery. Plain HTML, CSS and JavaScript, nothing to compile. Open
`index.html` through a web server, for example `python3 -m http.server`. Opened
as a file from the disk, the browser blocks the scripts.

## Files

| File | What it holds |
| --- | --- |
| `index.html` | The main page, a comment before each section |
| `portfolio1.html` to `portfolio3.html` | Cases, also shown in a dialog |
| `blog-single1.html` to `blog-single3.html` | Articles, also shown in a dialog |
| `typography.html` | Colors, type, buttons, form and table to copy from |
| `404.html` | Page for addresses that lead nowhere |
| `assets/css/style.css` | The design. Tokens stand at the top |
| `assets/css/sites.css` | The drawn client sites, old and new |
| `assets/css/base.css` | Brings your brand color into Bootstrap |
| `assets/js/main.js` | Prices at the top, then slider, load-time check, builder, dialog, form |

## Change the prices

The package builder calculates with `PRICES` and `weeksFor` at the top of
`main.js`. The same prices stand as text in `index.html`. Change them together:

| In `main.js` | As text in `index.html` |
| --- | --- |
| `base`, `page`, `spread`, `weeksFor` | First screen: "8 pages, costs $4,000 to $4,600 and takes 5 to 6 weeks" |
| `texts.edit` | What comes in, Words: "From $45 a page" |
| `shop` | What comes in, Shop: "$2,600" |
| `care` | What comes in, Care: "$45 or $120 a month", and the care plan in `portfolio1.html` and `portfolio2.html` |

The summary beside the builder (`sumLo` to `sumLines`) is filled in by the
script. Its text in the HTML only shows until the script runs. "Six weeks of
ours" describes a site of 8 pages, so check it when you change `weeksFor`.

## Change the load times

Seconds = 4 x delay + megabytes x 8 / megabits a second.

- `NETS` in `main.js` holds the four connections. Their labels ("9 Mbps, 170 ms")
  stand in the load-time check in `index.html`, and the table in
  `blog-single1.html` and `typography.html` uses the same four.
- `LIGHT_PAGE` in `main.js` is the size you promise. "Every page under 500 KB. It
  opens in about 1.1 s" in `index.html` says the same.
- The size and time of a client stand on the slider, in the facts and in the
  client list of `index.html`, and on the case page. In the client list, a line
  runs from `left` (after) for `width` (before minus after). 100% is 12 seconds.

## Change names and contact details

Phone number, email, street and hours stand in the header, menu and footer of
every page and in the contact section of `index.html`; search and replace in all
HTML files, including the `tel:` links. The team stands in `index.html` and as
authors in the articles. `main.js` names Marcus in the answer of the form.

## Show your own before and after

A slider has two layers, `.wipe-new` and `.wipe-old`, each with a window. Put a
picture into both `.win-body` elements, with the same width and height, and
change the hidden description for screen readers after them. On the first screen
the same goes for `.hero-new` and `.hero-old`. A case is shown twice: in
`index.html` and on its own page.

## Change colors and fonts

Colors are pairs in the first block of `style.css`: `light-dark(light, dark)`.
`--red` colors the line and the buttons, `--old` the ground of everything old.
For other fonts replace the `@font-face` rules, `--text` and `--mono`.

## Connect the form

The form sends nothing. In `initContact()` in `main.js` send
`new FormData(form)` to your own address and show the text when the server has
answered. The chosen package is in the field `package`. Remove `data-demo-form`
from the form and change the text "Demo: nothing was sent".

## Before you go live

Clients, people, prices, quotes and load times are invented. Replace them.

## Browsers

Bootstrap 6 is an alpha version and needs Chrome or Edge 130, Firefox 132 or
Safari 18 and newer.

Licences of pictures, fonts and Bootstrap: `CREDITS.txt`.
