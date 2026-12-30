# Pixels

A website template for a small creative agency, built on Bootstrap 6
(6.0.0-alpha.2) without jQuery and without a build step.

Open the pages through a web server, for example `python3 -m http.server`. When
you open them as files from the disk, the browser blocks the scripts.

## Files

| File | What it holds |
| --- | --- |
| `index.html` | Two title slides, featured work, team, services, client quotes |
| `about.html` | Four people, four services and the full list of services |
| `portfolio.html` | Three projects, each with a case study that opens in place |
| `contact.html` | Form, address, email and phone |
| `404.html` | Error page |
| `assets/css/style.css` | The design. Colours and sizes stand at the top |
| `assets/css/base.css` | Brings your button colour into Bootstrap |
| `assets/js/main.js`, `base.js` | Slides, case studies, footer; form and year |
| `img/` | Photos (AVIF with JPG) |

A comment stands above each section. Menu and footer are repeated in every page,
so change them in all five files.

## Colours and font

- `--yellow` and `--navy` at the top of `style.css` colour the buttons, the text
  halves and the footer. The yellow of the title area is in the photos
  `img/hero-1.*` and `img/hero-2.*`; replace them when you change the colour.
- White on yellow is hard to read. That is why only the large headline is white,
  with a dark shadow (`--paper-shadow`), and everything else on yellow is navy.
- Font: replace the `@font-face` rule and the name "Rubik" in `style.css`, and the
  preload line in the head of each page.

## Pictures

- Each title photo has a wide file and a tall one (`-tall`) for windows below
  900 px. Leave the middle of the wide one and the upper half of the tall one
  empty for the text.
- `object-position` in the `style` of a picture says which part stays visible.

## Projects and services

To add a project, copy a `<section class="half">` in `portfolio.html`, give it a
new `id` and change text and picture. Add `half-reverse` to every second one, so
that photo and text change sides. A link such as `portfolio.html#creative-ads`
jumps to the project and opens its case study.

## Form

The form checks the fields but sends nothing. In `initDemoForms()` in `base.js`
you find the line where you connect your server. The text after sending stands in
`data-demo-form` of the form.

The links to social networks in the footer and in the phone menu lead to the start
pages of the networks. Put the addresses of your profiles there.

## Browsers

Bootstrap 6 is an alpha version and needs Chrome or Edge 130, Firefox 132 or
Safari 18 and newer.

Agency, people, clients and projects are invented. Licences: `CREDITS.txt`.
