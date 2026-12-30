# Initial

A website template for a small studio or agency, built on Bootstrap 6
(6.0.0-alpha.2) without jQuery and without a build step. The sample business is a
web studio of five people. Change the words and photos for any other service.

Open the pages through a web server, for example `python3 -m http.server`. When
you open them as files from the disk, the browser blocks the scripts.

## Files

| File | What it holds |
| --- | --- |
| `index.html` | Photo cover, portraits, six cards, photo band, four steps, clients |
| `about.html` | Team cards, services, photo band |
| `services.html` | Pictures of the work, prices, photo band |
| `contact.html` | Form and contact details |
| `legal.html`, `404.html` | Sample legal texts, error page |
| `assets/css/style.css` | The design. Colours and sizes stand at the top |
| `assets/css/base.css` | Brings your button colour into Bootstrap |
| `assets/js/main.js`, `base.js` | Sideways rows, form |
| `img/` | Photos as JPG and AVIF |

A comment stands above each section. Menu and footer are repeated in every page.

## Colours and font

- Buttons and icons: `--brand`, `--brand-light` and `--on-brand` at the top of
  `style.css`. `--brand-text` is the darker green for words on white.
- Dark layer over the photos: `--shade`. Keep it dark enough for white text.
- Font: replace the `@font-face` rule and the name "Work Sans" in `style.css`, and
  the preload line in the head of each page.

## Photos

- `hero` and `band` have three sizes: wide (2400 px), `-1440`, and `-tall` for
  phones. Replace the JPG and the AVIF file of each size.
- The other photos are 900 by 600 px, as JPG and AVIF. If you have no AVIF files,
  delete the `<source>` lines with `image/avif`.

## Sideways rows

Add or remove an `<li>` inside `.slides-row`. `main.js` counts the cards and adds
the dots and arrows. Nothing moves by itself.

## Form

The form checks its fields but sends nothing. In `initDemoForms()` in `base.js`
you find the line where you connect your server. The text after sending stands in
`data-demo-form` of the form. Links such as `contact.html?about=press` start the
message; the sentences are in `initTopic()` in `main.js`.

## Browsers

Bootstrap 6 is an alpha version and needs Chrome or Edge 130, Firefox 132 or
Safari 18 and newer.

Studio, people, clients and prices are invented. Licences: `CREDITS.txt`.
