# Metallix

A website template for steel fabricators, metal workshops and other industrial firms. Eleven pages, Bootstrap 6, plain JavaScript, no build step.

## Look at it

The scripts are JavaScript modules, which browsers do not load from a double-clicked file. Start a small web server in this folder and open the address it shows:

```
python3 -m http.server 8000
```

Then open `http://localhost:8000/`. On a normal web host the files work as they are.

## Files

| File | What it is |
|---|---|
| `index.html` | Start page: slider, four product tiles, two strips, tabs, client quotes |
| `about.html` | Company, message from the chairman, board of directors |
| `service.html` | All services |
| `tanks.html`, `stacks.html`, `duct.html`, `pipe.html`, `angle.html`, `beam.html` | One page for each service |
| `single-service.html` | Moulding, floor plates, handrail, fittings, painting. Copy it to add a service |
| `contact.html` | Form, address, map |
| `404.html` | Page not found |
| `assets/css/base.css` | Main colour and corners for Bootstrap |
| `assets/css/style.css` | Everything else, in numbered parts |
| `assets/js/main.js` | Menu, search, tab links, back to top |
| `assets/js/base.js` | Year in the footer, form |
| `assets/js/search-index.js` | What the search field knows |
| `assets/vendor/bootstrap6/` | Bootstrap 6.0.0-alpha.2, unchanged |

Header, menu and footer are repeated in every HTML file. When you change a phone number or a menu item, use "replace in all files" in your editor.

## Change colours and font

- Yellow: `--brand` in `assets/css/base.css`. Text on it is `--bs-primary-contrast` there and `--on-yellow` in `style.css`. Keep it dark, white on yellow cannot be read.
- Grey ground, slate, text: the variables at the top of `assets/css/style.css`.
- Font: put your `.woff2` files into `assets/fonts/`, then change the two `@font-face` rules and `font-family` in `style.css`, and the `preload` line in the HTML files.
- Logo: `img/logo.svg` and `img/favicon.svg`.

## Search

The search field works without a server. It looks through the list in `assets/js/search-index.js`. Each line has a title, an address and some words. Add a line when you add a page, and change it when a page changes.

## Slider

The first slider moves every 7 seconds (`data-bs-interval="7000"` in `index.html`). It has a pause button, stops when a visitor uses it and does not start for people who ask for reduced motion. Set `data-bs-autoplay="false"` and remove the pause button to keep it still.

## Connect the form

The form in `contact.html` checks the fields but sends nothing. To connect it, open `assets/js/base.js`, find "Connect your server here" and send the data with `fetch`. Then change the text in `data-demo-form`, which appears after sending.

## Map

`img/map.svg` is a drawing, not a real map. Replace it with a picture of your area and change the address of the link below it.

## Browsers

Bootstrap 6 is an alpha version. It needs Chrome or Edge 130, Firefox 132, Safari 18 or newer.

## Licences

See `CREDITS.txt`. The company, people, clients and numbers in the texts are invented.
