# Orchid

A website template for a design studio, an agency or another small firm: one long
start page, a blog, an article page, a login page and an error page. Built on
Bootstrap 6 (6.0.0-alpha.2) without jQuery and without a build step.

Open the pages through a web server, for example `python3 -m http.server`. When
you open them as files from the disk, the browser blocks the scripts.

## Files

| File | What it holds |
| --- | --- |
| `index.html` | Slider, services, process, work, team, counters, quotes, clients, blog cards |
| `blog.html` | Eight articles and four link posts, with search, categories, archive and tags |
| `blog-single.html` | One article with gallery, author, comments and comment form |
| `login.html`, `404.html` | Login form without a function, error page |
| `feed.xml`, `comments.xml` | Samples of the two news feeds in the sidebar |
| `assets/css/style.css` | The design. Colors and sizes stand at the top |
| `assets/css/base.css` | Brings your main color into Bootstrap |
| `assets/js/main.js`, `base.js` | One function per feature |
| `img/` | Pictures as AVIF and JPG, logos as SVG |

A comment stands above each section. Menu, footer, map and message form are
repeated in every page. `build.py` wrote the pages. You can edit the HTML by hand
and delete it, or change the texts in it and run `python3 build.py` (needs Pillow).

## Colors and font

- Colors: the list at the top of `style.css`. `--brand` is the violet of icons,
  stars and active items, `--gradient` the blue to violet of buttons.
- Slider photos: `hero-1` and `hero-2` are tinted by the CSS, so you can use
  normal color photos.
- The icons of the working process take their colors from `#lineColor` in `index.html`.
- Font: replace the `@font-face` rules and the name "Roboto" in `style.css`, and
  the preload line in the head of each page.
- Logo: `img/logo.svg` (dark), `img/logo-white.svg` (footer), `img/favicon.svg`.

## Common changes

- Slides and quotes: copy a `.carousel-item` and add a button with the next
  `data-bs-slide-to` number. Nothing moves on its own.
- Work: each `<li>` has a `data-group` with the names of its filters. Items with
  `data-extra` appear after "More Works". Each tile opens the dialog with the
  same number, `portfolioModal1` to `portfolioModal9`.
- Counters: write the final number into the HTML.
- Blog: a post has `data-category`, `data-month` and `data-tags`. The page shows
  three posts at a time (`PER_PAGE` in `main.js`).
- Map: a drawing, `img/map.svg`, with a link to Google Maps.

## Forms

The forms check the fields but send nothing. In `initDemoForms()` in `base.js`
the lines after the check only show a demo text: put your own request there. Or
remove `data-demo-form` from a form and give it an `action` and `method="post"`;
the browser then sends it as usual.

## Browsers

Bootstrap 6 is an alpha version and needs Chrome or Edge 130, Firefox 132 or
Safari 18 and newer.

Firm, people, clients, figures and prices are invented. Licenses: `CREDITS.txt`.
