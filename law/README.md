# Law

A one-page template for a law firm, built on Bootstrap 6 (6.0.0-alpha.2)
without jQuery and without a build step.

Open the page through a web server, for example `python3 -m http.server`. When
you open it as a file from the disk, the browser blocks the scripts.

## Files

| File | What it holds |
| --- | --- |
| `index.html` | The whole page. A comment stands above each section |
| `assets/css/style.css` | The design. Colours and sizes stand at the top |
| `assets/css/base.css` | Brings your main colour into Bootstrap |
| `assets/js/main.js`, `base.js` | Header, links to the practice areas, form |
| `img/` | Photos, each as AVIF and JPG |

## Colours and font

- Blue lines and icons: `--brand` at the top of `style.css`. Blue text and links
  use `--link`, a darker shade that is easy to read on white.
- The veil over the flag behind the attorneys: `--slate`.
- Font: replace the two `@font-face` rules and the name "Montserrat" in
  `style.css`, and the preload line in the head of the page.

## Practice areas

The slider `#areas` has eight slides. Each picture in the strip above it links to
a slide by its id, for example `#area-family`; such a link also works from
another website. When you add or remove a slide, add or remove its dot in
`.carousel-indicators`, count `data-bs-slide-to` from 0, and check the links in
the strip. The strip shows three, two or one picture at a time. If you change the
number of pictures, adjust the rules under "Dots only for positions the strip can
stop at" in `style.css`.

## Attorneys

"Read Full Bio" opens a window. The three windows (`#bio-…`) stand at the end of
`index.html`.

## Contact form

The form checks the fields but sends nothing. In `initDemoForms()` in `base.js`
you find the line where you connect your server. The sentence shown after sending
stands in `data-demo-form` of the form.

## Browsers

Bootstrap 6 is an alpha version and needs Chrome or Edge 130, Firefox 132 or
Safari 18 and newer.

Firm, people and quotes are invented, and the texts are not legal advice.
Licences: `CREDITS.txt`.
