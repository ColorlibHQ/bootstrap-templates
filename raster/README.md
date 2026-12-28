# Raster

A website template for a graphic design studio. Built on Bootstrap 6.0.0-alpha.2, plain HTML, CSS and JavaScript modules. No jQuery and no build step.

## Look at it

JavaScript modules do not load from `file://`. Start any small web server in this folder, for example:

    python3 -m http.server

Then open http://localhost:8000.

## Files

| File | What it is |
| --- | --- |
| `index.html` | Home |
| `portfolio.html`, `portfolio-single.html` | All projects, one full case study |
| `products.html` | Shop with a basket |
| `about.html`, `contact.html` | Studio, offices and form |
| `typography.html` | Every part on one page, to copy from |
| `404.html` | Page not found |
| `assets/css/style.css` | The whole design |
| `assets/css/base.css` | Colour mapping and fixes for Bootstrap 6 |
| `assets/js/main.js` | One function per feature |
| `assets/js/data.js` | Projects, products, prices, postage, opening hours |
| `img/covers/` | The project covers, SVG and photographs |

## Change text, projects, prices and hours

All text you can read on a page is in that page's HTML. Each section starts with a comment that says what it is. The header, the footer and the basket are repeated in every page, so change them in all eight files.

`assets/js/data.js` holds what the scripts need: the text of the project dialog, the prices the basket adds up, postage and opening hours. Some facts stand in both places. Change them together:

| To change | In the pages | In `data.js` |
| --- | --- | --- |
| A project's name, year, discipline, size or cover | `portfolio.html`, and `index.html` if it is shown there | Its entry in `PROJECTS` |
| The text and client in a project dialog | Nothing | Its entry in `PROJECTS` |
| A poster's price | The A2 price in `products.html`, "from" prices at the top of that page, the three posters in `index.html` | `prices` in `PRODUCTS` |
| The price of a book or specimen | `products.html`, and the "from" prices at the top of it | `prices` in `PRODUCTS` |
| Postage | "Post and returns" in `products.html`, the basket in every page | `POSTAGE` and `POSTAGE_FREE` |
| Opening hours | `contact.html` (twice per office) and `index.html` | `OFFICES` |
| Address, phone, email | `contact.html`, `index.html`, the footer in every page | Nothing |

**Add a project:** copy one `<li class="work-item">` in `portfolio.html`, give it its own `data-slug`, and add an entry with the same `slug` to `PROJECTS`. For a new year or discipline, add a filter button too. Then correct the number of projects: "Show all 12 projects" and the description in `portfolio.html`, "All 12 projects" and the numbers beside the four services in `index.html`.

**Add a product:** copy one `<li>` in `products.html`, give it its own `id`, `data-product` and, for a poster, its own radio button names, ids and `for`. Add an entry with the same key to `PRODUCTS`.

**The case study title** is a drawing in tiles. For a title of your own, put plain text in the `<h1>` of `portfolio-single.html` and change its class from `case-title` to `mega`.

In the GitHub repository the pages are written by a small script, `build.py`, which is not part of this download and not needed.

## Change colours and the typeface

At the top of `assets/css/style.css`:

    --hot: oklch(64% 0.24 15);
    --ink: #111111;
    --paper: #f6f5f2;

Keep dark text on `--hot`; white is only readable there in very large letters. The covers have their own colours inside the SVG files.

The typeface is Archivo, one variable file in `assets/fonts/`. To change it, replace the `@font-face` rule and `--bs-body-font-family`. The large headings use its width as well as its weight, so look at them again afterwards.

Light and dark follow the visitor's system until they press the switch in the header.

## Connect the form and the basket

The contact form does not send anything yet. Put the address of your form service in `action`, set `method="post"` on the form in `contact.html`, and remove the attribute `data-demo-form`.

The basket is stored in the visitor's browser. The button "Check out" only shows a note. Connect it to your shop system in `initBasket()` in `assets/js/main.js`, and check prices again on the server.

## Browsers

Bootstrap 6 is an alpha version and needs a recent browser: Chrome or Edge 130, Firefox 132, Safari 18.

## Licences

See `CREDITS.txt`. The people in the photographs, the clients and the projects are placeholders. Replace them before you publish.
