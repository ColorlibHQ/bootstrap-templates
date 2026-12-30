# Unship

An 8 page website template for a freight, shipping or moving company, built on
Bootstrap 6 (6.0.0-alpha.2) without jQuery and without a build step.

Open the pages through a web server, for example `python3 -m http.server`. When
you open them as files from the disk, the browser blocks the scripts.

## Files

| File | What it holds |
| --- | --- |
| `index.html` | Start page: slider, services, capabilities, fleet, client quotes, prices |
| `about.html` | The firm, its advantages and the crew |
| `service.html`, `service-single.html` | All services, and one page that holds six services |
| `blog.html`, `blog-single.html` | Eight posts with sidebar, the full texts with comments |
| `contact.html` | Map, eight offices, form |
| `typography.html` | All text, list, button, tab and form styles with their code |
| `legal.html`, `404.html` | Privacy, terms and accessibility; error page |
| `assets/css/style.css` | The design. Colours and sizes stand at the top |
| `assets/css/base.css` | Brings your blue into Bootstrap |
| `assets/js/main.js`, `base.js` | One function per feature |
| `assets/js/languages.js` | The words of the language menu |
| `assets/js/search-index.js` | What the search in the menu bar finds |
| `img/`, `media/`, `downloads/` | Pictures (AVIF and JPG), film, three sample PDFs |

A comment stands above each section. Menu, side panel, search and footer are
repeated in every page.

## Colours and fonts

- Colours: the list at the top of `style.css`. `--brand` is the blue of buttons,
  title band and panels, `--link` the same blue for text on white and grey.
- Fonts: replace the `@font-face` rules and the names "Montserrat" and "Roboto"
  in `style.css`, and the two preload lines in the head of each page.
- Logo: `img/logo.svg`, `img/logo-light.svg` and `img/favicon.svg`.

## Common changes

- Sliders: copy a `.carousel-item`. The slider at the top needs one more dot
  with the next `data-bs-slide-to` number. Nothing moves on its own.
- Services: each is one `<article>` in `service-single.html`, opened by its id,
  for example `service-single.html#trucking`. Full posts in `blog-single.html`
  work the same way.
- Blog: a post in `blog.html` has `data-category`, `data-month` and `data-tags`.
  The page shows five posts at a time (`PER_PAGE` in `main.js`). The numbers
  beside the months are plain text, so change them with your posts.
- Search: add a line to `search-index.js` for each new page or post.
- Languages: the menu shows French, Spanish and Bengali words for titles, menus,
  buttons and forms. Text that is not in `languages.js` stays English. When you
  change a title, change it there too. To drop the feature, delete the `.language`
  and `.drawer-languages` blocks.
- Pictures: replace the `.jpg` and the `.avif` file of the same name together.

## Forms

The forms check the fields but send nothing. In `initDemoForms()` in `base.js`
the lines after the check only show a demo text: put your own request there. Or
remove `data-demo-form` from a form and give it an `action` and `method="post"`;
the browser then sends it as usual.

## Browsers

Bootstrap 6 is an alpha version and needs Chrome or Edge 130, Firefox 132 or
Safari 18 and newer.

Firm, people, clients, figures and prices are invented. Licences: `CREDITS.txt`.
