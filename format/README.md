# Format

A website template for a creative agency, built on Bootstrap 6 (6.0.0-alpha.2)
without jQuery and without a build step.

Open the pages through a web server, for example `python3 -m http.server`. When
you open them as files from the disk, the browser blocks the scripts.

## Files

| File | What it holds |
| --- | --- |
| `index.html` | Title with photo, six projects, services, products, benefits |
| `portfolio.html` | Twelve pictures that lead to the projects |
| `portfolio-single.html` | All six projects, one is shown |
| `products.html` | Six products with stars and votes |
| `about.html`, `contact.html` | History and team; form and three offices |
| `404.html` | Error page |
| `assets/css/style.css` | The design. Colours and sizes stand at the top |
| `assets/css/base.css` | Brings your button colour into Bootstrap |
| `assets/js/main.js`, `base.js` | Video, projects, picture view, votes, forms |
| `img/`, `video/` | Photos (AVIF with JPG), short film with its first picture |

A comment stands above each section. Menu and footer are repeated in every page.

## Colours and font

- Gradient: `--pink` and `--coral` at the top of `style.css`. White text on it is
  large on purpose. If you use lighter colours, check that it is easy to read.
- Buttons and icons: `--brand` and `--on-brand`. Text links: `--link`.
- Font: replace the `@font-face` rule and the name "Rubik" in `style.css`, and the
  preload line in the head of each page.
- Title photo: `img/hero.*`, `hero-1200.avif` and, for phones, `hero-tall.avif`.
  Bright photos work best, because the gradient lies over them.

## Projects

`portfolio-single.html?project=pink-lips` shows the project whose `data-project`
is `pink-lips`. The first project stands in the page, each of the others in its
own `<template>`. To add one, copy a `<template>` block, change `data-project`,
`data-title`, `data-lead`, the text and the pictures, and link to it. If you
prefer one page per project, copy the file and keep one `<article>` in each.

Each picture is a link to the large JPG. `data-avif` holds the smaller AVIF file.

## Video, votes, form

- Video: replace `video/format-reel.mp4` and `.jpg`. The title stands in the
  window `#videoBox` at the end of each page.
- Votes are kept only in the visitor's browser. To count them, send them to your
  server in `save()` in `initVotes()` in `main.js`.
- The form checks the fields but sends nothing. In `initDemoForms()` in `base.js`
  you find the line where you connect your server. The text after sending stands
  in `data-demo-form` of the form.
- Links such as `contact.html?product=bright-rooms` fill in the subject. The
  words are in `initSubject()` in `main.js`.

## Browsers

Bootstrap 6 is an alpha version and needs Chrome or Edge 130, Firefox 132 or
Safari 18 and newer.

Agency, people, clients, prices and votes are invented. Licences: `CREDITS.txt`.
