# Primex

A 14 page website template for a software house, an IT service or another small
firm, built on Bootstrap 6 (6.0.0-alpha.2) without jQuery and without a build step.

Open the pages through a web server, for example `python3 -m http.server`. When
you open them as files from the disk, the browser blocks the scripts.

## Files

| File | What it holds |
| --- | --- |
| `index.html` | Start page: slider, services, tabs, projects, quotes, clients, plans |
| `about-us.html`, `about-me.html` | The firm with its team, and one profile per person |
| `blog.html`, `blog-single.html` | Eight posts with sidebar, one full article with comments |
| `portfolio-two.html`, `-three`, `-four`, `-single` | Three grids and a project page |
| `clients-page.html`, `faq.html`, `job-page.html` | Clients, questions, five jobs |
| `contact.html` | Contact details, map, form |
| `typography.html`, `404.html` | All text and form styles, error page |
| `assets/css/style.css` | The design. Colours and sizes stand at the top |
| `assets/css/base.css` | Brings your button colour into Bootstrap |
| `assets/js/main.js`, `base.js` | One function per feature |
| `img/`, `media/`, `downloads/` | Pictures (AVIF and JPG), film and sound, three sample PDFs |

A comment stands above each section. Menu and footer are repeated in every page.

## Colours and font

- Colours: the list at the top of `style.css`. `--brand` is the amber of buttons
  and active items, `--amber-dark` the same colour for text on white, `--slate`
  and `--olive` are the two coloured blocks.
- Service icons: each has its own colour in `--tile` in `index.html`.
- Font: replace the `@font-face` rules and the name "Roboto" in `style.css`, and
  the preload line in the head of each page.
- Logo: `img/logo.svg` and `img/favicon.svg`.

## Common changes

- Slides: copy a `.carousel-item`. Sliders with dots need one more button with
  the next `data-bs-slide-to` number. Nothing moves on its own.
- Portfolio: each `<li>` has a `data-group` that belongs to a `data-filter`
  button. `portfolio-two.html?filter=stock` opens a filtered page.
- Blog: a post in `blog.html` has `data-category`, `data-month` and `data-tags`.
  The page shows five posts at a time (`PER_PAGE` in `main.js`). The numbers
  beside categories and months are plain text, so change them with your posts.
- Jobs and profiles: one `<article>` with an id each, opened by `job-page.html#web-developer`.
- App screens in the slider: pictures `img/app-*.jpg` and `.avif`. Replace both.

## Forms

The forms check the fields but send nothing. In `initDemoForms()` in `base.js`
the lines after the check only show a demo text: put your own request
there. Or remove `data-demo-form` from a form and give it an `action` and
`method="post"`; the browser then sends it as usual.

## Browsers

Bootstrap 6 is an alpha version and needs Chrome or Edge 130, Firefox 132 or
Safari 18 and newer.

Firm, people, clients, figures and prices are invented. Licences: `CREDITS.txt`.
