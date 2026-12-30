# Transportation

A 20 page website template for a trucking, freight or moving company, built on
Bootstrap 6 (6.0.0-alpha.2) without jQuery and without a build step.

Open the pages through a web server, for example `python3 -m http.server`. When
you open them as files from the disk, the browser blocks the scripts.

## Files

| File | What it holds |
| --- | --- |
| `index.html`, `index2.html` | Two start pages: round service photos and pills, or wide photos and square corners |
| `about.html`, `our-people.html`, `about-member.html` | History, values, reports, team, one profile per person |
| `service.html` | All services on one page |
| `air`, `marine`, `trucking`, `moving`, `shipping`, `transportation` `.html` | One page per service with sidebar |
| `career.html`, `job-post.html` | How to apply, four jobs |
| `blog.html`, `blog-single.html` | Nine posts with sidebar, one full article with comments |
| `contact.html`, `faq.html` | Form, map, offices, eight questions |
| `typography.html`, `legal.html`, `404.html` | All styles, sample legal notes, error page |
| `assets/css/style.css` | The design. Colours and sizes stand at the top |
| `assets/css/base.css` | Brings your button colour into Bootstrap |
| `assets/js/main.js`, `base.js` | One function per feature |
| `img/`, `media/`, `downloads/` | Pictures (AVIF and JPG), film and sound, five sample PDFs |

A comment stands above each section. Menu, footer, side panel and the form for a
rate are repeated in every page.

## Colours and font

- Colours: the list at the top of `style.css`. `--brand` is the teal of buttons
  and active items, `--teal-dark` the same colour for text on white, `--gradient`
  the purple to blue of the page headers.
- Font: replace the `@font-face` rules and the name "Source Sans 3" in
  `style.css`, and the preload line in the head of each page.
- Logo: `img/logo.svg` and `img/favicon.svg`.
- Square corners: the class `home2` on `<body>` in `index2.html`.

## Common changes

- Slides: copy a `.carousel-item`, and add one button with the next
  `data-bs-slide-to` number. Nothing moves on its own.
- Counters: write the number into `data-count` and into the text.
- Blog: a post has `data-category`, `data-month` and `data-tags`. The page shows
  seven posts at a time (`PER_PAGE` in `main.js`). The numbers beside categories
  and months are plain text, so change them with your posts.
- Team and jobs: one `<article>` with an id each, opened by
  `about-member.html#bryan-soto` or `job-post.html#planner`. The button of a job
  opens `contact.html?job=planner`; the titles stand in `initContactWish()`.
- Language: the menu links to `contact.html?language=Spanish` and fills in the
  first line of the message. Point the links to your translated pages if you have some.
- `index.html#trackable` opens a tab, `#quote` on any page opens the form for a rate.
- The search in the header reads the pages in the menu. It needs no server program.
- `legal.html` is sample text. Replace it before you publish.

## Forms

The forms check the fields but send nothing. In `initDemoForms()` in `base.js`
the lines after the check only show a demo text: put your own request there. Or
remove `data-demo-form` from a form and give it an `action` and `method="post"`;
the browser then sends it as usual.

## Browsers

Bootstrap 6 is an alpha version and needs Chrome or Edge 130, Firefox 132 or
Safari 18 and newer.

Company, people, clients, figures and prices are invented. Licences: `CREDITS.txt`.
