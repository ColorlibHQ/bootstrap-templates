# Unlock

A landing page template for an app or a small product, built on Bootstrap 6
(6.0.0-alpha.2) without jQuery and without a build step. The sample product is a
private photo album app. The sections fit any product: change the words, the four
photos and the app screen.

Open the pages through a web server, for example `python3 -m http.server`. When
you open them as files from the disk, the browser blocks the scripts.

## Files

| File | What it holds |
| --- | --- |
| `index.html` | Cover, texts with photo grid, phone section, three icons |
| `about.html`, `services.html`, `contact.html` | The other pages of the menu |
| `signup.html`, `login.html` | Account forms |
| `legal.html`, `404.html` | Sample legal texts, error page |
| `assets/css/style.css` | The design. Colours and sizes stand at the top |
| `assets/css/base.css` | Brings your button colour into Bootstrap |
| `assets/js/main.js`, `base.js` | Large picture view, password button, forms |
| `img/` | Gradient (SVG) and photos (JPG and AVIF) |

A comment stands above each section. Menu and footer are repeated in every page.

## Colours and font

- Buttons and icons: `--brand` and `--on-brand` at the top of `style.css`.
- Gradient: the two colours in `img/cover-bg.svg`. If you use lighter colours,
  check that the white text is still easy to read. The top bar of the app screen
  has its own short gradient in `.app-top`.
- Font: replace the `@font-face` rule and the name "Raleway" in `style.css`, and
  the preload line in the head of each page.

## App screen

The phone and its screen are plain HTML inside `.device`. All sizes are in `em`,
so the drawing scales with the phone. You can change the words and pictures, or
put one screenshot into `.app`:
`<div class="app"><img src="img/screen.png" width="390" height="844" alt=""></div>`.
Describe the screen in the `aria-label` of `.device`.

## Photo grid

Each photo is a link to the large picture. `data-lightbox` holds its title and
`data-avif` the smaller AVIF file. Without JavaScript the link opens the JPG.

## Forms

The forms check the fields but send nothing. In `initDemoForms()` in `base.js`
you find the line where you connect your server. The text after sending stands in
`data-demo-form` of each form. Footer links such as `contact.html?about=press`
start the message; the sentences are in `initTopic()` in `main.js`.

## Browsers

Bootstrap 6 is an alpha version and needs Chrome or Edge 130, Firefox 132 or
Safari 18 and newer.

Company, people and prices are invented. Licences: `CREDITS.txt`.
