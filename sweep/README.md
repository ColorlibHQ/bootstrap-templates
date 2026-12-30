# Sweep

A website template for a design or web studio: one long start page made of
folded paper sheets, three project pages and three blog articles. Built on
Bootstrap 6 (6.0.0-alpha.2) without jQuery and without a build step.

Open the pages through a web server, for example `python3 -m http.server`. When
you open them as files from the disk, the browser blocks the scripts.

## Files

| File | What it holds |
| --- | --- |
| `index.html` | Slider, services, portfolio, about, team, clients, blog, contact |
| `portfolio1.html` to `portfolio3.html` | One project each |
| `blog-single1.html` to `blog-single3.html` | One article each, with comments |
| `404.html` | Error page |
| `assets/css/style.css` | The design. Colors and sizes stand at the top |
| `assets/css/base.css` | Brings your button color into Bootstrap |
| `assets/js/main.js`, `base.js` | One function per feature |
| `img/` | Pictures, each as AVIF and as JPG |

A comment stands above each section.

## Colors and font

- Colors: the list at the top of `style.css`. `--brand` is the red of buttons,
  `--logo-red` the logo block. Each section has its own color and a lighter one
  for the back of its folded corner, for example `--team` and `--team-fold`.
- The menu blocks take the same colors, see "Logo and menu" in `style.css`.
- Font: replace the `@font-face` rules and the name "Lato" in `style.css`, and the
  preload lines in the head of each page.
- Logo: the drawing and the word stand in the HTML of every page. The icon of the
  browser tab is `img/favicon.svg`.

## Common changes

- Slides: copy a `.carousel-item`. Nothing moves on its own.
- Sections: `fold-right` folds the right corner of a sheet, `fold-left` the left
  one. When you remove a section, swap the classes of those below it so that the
  sides still take turns.
- Projects and articles are whole pages. On the start page they open in a window,
  which shows the part with the id `single-content`. The arrows in it are normal
  links to the page before and after.
- Blog: a title in `#blog-list` belongs to a `.tab-pane` in `#blog-posts`. The list
  shows five at a time (`PER_PAGE` in `main.js`). `data-tags` holds the tags, and
  `index.html?tag=Phones#blog-wrapper` shows the posts with one tag.
- Skills: the first number in `stroke-dasharray` is the percentage of the ring.
- Map: a drawing in the HTML. Put a picture or the embed code of a map service in
  its place.

## Forms

The forms check the fields but send nothing. In `initDemoForms()` in `base.js`
the lines after the check only show a demo text: put your own request there. Or
remove `data-form-note` from a form and give it an `action` and `method="post"`;
the browser then sends it as usual.

## Browsers

Bootstrap 6 is an alpha version and needs Chrome or Edge 130, Firefox 132 or
Safari 18 and newer.

Studio, people, clients and figures are invented. Licences: `CREDITS.txt`.
