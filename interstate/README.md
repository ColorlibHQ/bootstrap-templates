# Interstate

A website template for a trucking and freight company, built with Bootstrap 6 (alpha 2). 19 pages and a 404 page, no jQuery, no build tools needed. Open `index.html` through a web server: JavaScript modules do not run from a `file://` address. For a quick look, run `python3 -m http.server` in this folder.

## Files

| Path | What it is |
|---|---|
| `*.html` | The finished pages. `index.html` starts with the rate tool, `index2.html` with a quote form. |
| `assets/css/style.css` | The design. Colors and sizes are at the top. |
| `assets/css/base.css` | Brand color and button themes for Bootstrap. |
| `assets/js/main.js` | One function for each feature. |
| `assets/js/data.js` | Cities, rates, terminals and jobs for the scripts. |
| `img/`, `assets/fonts/` | Photos (JPG and AVIF) and the two fonts. |

## Change the text

All text is in the `.html` files. Each section starts with a comment that says what it is, for example `<!-- How far, how soon -->`. The page title and description are in the first lines of each file.

The header, the menu for phones and the footer are the same in all 20 files. When you change one, copy it to the others.

## Change the facts

The tools on the pages (rate, map, air price, moving price, monthly fee, job page) calculate with the numbers in `assets/js/data.js`. The pages also show many of these numbers as text, so that search engines and visitors without JavaScript see them. Change both:

| Fact | In `data.js` | As text in |
|---|---|---|
| Rate a mile, weight limit | `equipment` | Dry van rate: the Services menu of every page, `index.html`, `service.html`. All rates and limits: `index2.html`, `trucking.html`, `faq.html`, `marine.html`, `typography.html`. After a change to a rate, also the ready prices in the tables of `index.html` and `trucking.html` |
| Rules of the rate tool | `rate` | `faq.html`, `trucking.html`, `blog-single.html` |
| Air price, smallest charge | `air`, `airRules` | the Services menu of every page, `index.html`, `service.html`, `air.html` |
| Moving crew, hours for a home | `crew`, `homes` | the Services menu of every page, `index.html`, `service.html`, `moving.html` |
| Monthly fee for freight management | `fees` | the Services menu of every page, `index.html`, `service.html`, `freight-management.html` |
| Terminal phone numbers | `terminals` | header, phone menu and footer of every page, `contact.html`, `shipping.html`. The dispatch number is also in `main.js` |
| Jobs | `jobs` | the list in `career.html`, and "nine open jobs" in `index.html` and `career.html` |

Only in the `.html` files: addresses and opening hours (footer, `contact.html`, `shipping.html`), waiting charges (`index.html`, `shipping.html`, `faq.html`), people (`our-people.html`, `about-member.html`), number of trucks (`index.html`, `index2.html`, `about.html`, `trucking.html`).

The quickest way: search all files for the old number, for example `$2.30`, and replace it.

- **A job:** `job-post.html?job=diesel-kc` shows the job with the `id` `diesel-kc` from `data.js`. The link in `career.html` must use the same `id`.
- **A city:** add it to `cities` in `data.js` and to both `<select>` lists in `index.html` and `trucking.html`. `lat` and `lon` give the miles. `x` and `y` are its place on the map, which is 1000 wide and 640 high. Then copy a `<g class="stop">` in the map of `index.html` and `service.html`, and give it the same `x` and `y`.
- **Wide tables** show one block for each row on a phone. The labels come from `data-label` on each `<td>`.

## Colors and fonts

- Colors: `--green`, `--signal`, `--asphalt`, `--concrete` and `--chalk` at the top of `style.css`. Set the same green in `base.css` for buttons and form fields.
- Dark mode follows the visitor's system and the button in the header. Each color that changes uses `light-dark()`.
- Fonts: replace the files in `assets/fonts/` and the `@font-face` rules in `style.css`.
- `typography.html` shows every part with its class name.

## Connect the forms

The forms check the fields but send nothing. Give the form an `action` and `method="post"` and remove `data-demo-form` and `novalidate`, so that the browser stops a form with missing fields:

```html
<form action="https://your-form-service" method="post" data-bs-validate>
```

Forms are in `contact.html`, `index2.html` and `job-post.html`.

The load lookup shows four sample loads, which are in `loads` in `main.js`. To use your own system, change `findLoad()` in the same file.

The rate tool gives an estimate: distance in a straight line times 1.17, times the rate a mile, plus and minus 8%. The rules are in `rate` and `equipment` in `data.js`. Check the driving-hour rules before you rely on them.

## Browsers

Bootstrap 6 is an alpha version. It needs Chrome or Edge 130, Firefox 132, Safari 18, or newer. Older browsers show the text without part of the layout.

Photo and font sources are in `CREDITS.txt`.
